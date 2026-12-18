#!/usr/bin/env python3
"""Offline SHA-256 verifier for czdtech/gta6-pc-port-checksums.

Zero dependencies (Python 3 stdlib only). Checks any local file path or 64-hex
SHA-256 digest against data/sha256-ledger.json completely offline.

Exit codes:
  0  Verified official build digest found in ledger
  1  Unverified / not found in ledger (or BLAKE3 reference notice)
  2  CONFIRMED MALWARE / IMPOSTOR BLOCKLIST MATCH — DO NOT EXTRACT OR RUN
  3  CLI usage or I/O error

Interactive browser-local WebCrypto verifier (0 bytes uploaded):
  https://gta6pcportstatus.com/scam-check/
"""

import argparse
import hashlib
import json
import pathlib
import re
import sys

DEFAULT_LEDGER = pathlib.Path(__file__).resolve().parent.parent / "data" / "sha256-ledger.json"
HEX64_RE = re.compile(r"^(?:sha256:)?([0-9a-fA-F]{64})$")


def sha256_file(path: pathlib.Path) -> tuple[str, int]:
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
            size += len(chunk)
    return h.hexdigest(), size


def load_ledger(ledger_path: pathlib.Path) -> dict:
    with ledger_path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def inspect_target(target: str, ledger: dict) -> tuple[int, dict]:
    cleaned = target.strip()
    m = HEX64_RE.match(cleaned)
    file_size = None
    source_kind = "sha256"

    if m:
        digest = m.group(1).lower()
    else:
        p = pathlib.Path(target)
        if not p.is_file():
            return 3, {
                "input": target,
                "verdict": "error",
                "message": f"Not a valid 64-hex SHA-256 string or existing local file: {target}",
            }
        digest, file_size = sha256_file(p)
        source_kind = "file"

    # 1. Always check confirmed malware / impostor blocklist FIRST
    for entry in ledger.get("malware_blocklist", []):
        if entry["sha256"].lower() == digest:
            return 2, {
                "input": target,
                "input_type": source_kind,
                "sha256": digest,
                "local_bytes": file_size,
                "verdict": "malware_blocklist",
                "match": entry,
            }

    # 2. Check official verified digests
    for entry in ledger.get("official", []):
        if entry["sha256"].lower() == digest:
            size_ok = (
                None
                if (file_size is None or entry.get("bytes") is None)
                else (file_size == entry["bytes"])
            )
            return 0, {
                "input": target,
                "input_type": source_kind,
                "sha256": digest,
                "local_bytes": file_size,
                "byte_size_match": size_ok,
                "verdict": "official",
                "match": entry,
            }

    # 3. Check if user pasted the Xbox 1.0.2.1 BLAKE3 reference hash
    if digest == (ledger.get("xbox_1021_blake3") or "").lower():
        return 1, {
            "input": target,
            "input_type": source_kind,
            "sha256": digest,
            "verdict": "xbox_1021_blake3_reference",
            "message": (
                "This 64-hex digest matches the Xbox Series 1.0.2.1 BLAKE3 reference "
                "hash (not a SHA-256 runner archive). Verify runner files at "
                "https://gta6pcportstatus.com/scam-check/"
            ),
        }

    # 4. Unverified
    return 1, {
        "input": target,
        "input_type": source_kind,
        "sha256": digest,
        "local_bytes": file_size,
        "verdict": "unverified",
        "message": (
            "Hash not found in verified official ledger or known blocklist. "
            "Do NOT run untrusted archives; check live updates at "
            "https://gta6pcportstatus.com/scam-check/"
        ),
    }


def format_human(result: dict) -> str:
    verdict = result["verdict"]
    if verdict == "error":
        return f"[ERROR] {result['message']}"

    lines = [f"Input:   {result['input']} ({result.get('input_type', 'unknown')})"]
    lines.append(f"SHA-256: {result['sha256']}")
    if result.get("local_bytes") is not None:
        lines.append(f"Size:    {result['local_bytes']:,} bytes")

    if verdict == "malware_blocklist":
        m = result["match"]
        lines.extend(
            [
                "Verdict: DANGER — CONFIRMED MALWARE / IMPOSTOR BLOCKLIST MATCH",
                f"Threat:  {m['project']} ({m['tag']})",
                f"File:    {m['filename']}",
                f"Repo:    {m['source_repo']}",
                f"Warning: {m['note']}",
                f"Details: {m['verify_url']}",
            ]
        )
    elif verdict == "official":
        m = result["match"]
        lines.extend(
            [
                f"Verdict: VERIFIED OFFICIAL ({m['channel'].upper()})",
                f"Project: {m['project']} {m['tag']}",
                f"File:    {m['filename']}",
                f"Repo:    {m['source_repo']}",
            ]
        )
        if m.get("bytes") is not None:
            size_note = ""
            if result.get("byte_size_match") is True:
                size_note = " (exact local size match)"
            elif result.get("byte_size_match") is False:
                size_note = " (WARNING: local size differs)"
            lines.append(f"Bytes:   {m['bytes']:,}{size_note}")
        lines.append(f"Note:    {m['note']}")
        lines.append(f"Details: {m['verify_url']}")
    elif verdict == "xbox_1021_blake3_reference":
        lines.append("Verdict: REFERENCE HASH (Xbox 1.0.2.1 BLAKE3)")
        lines.append(f"Note:    {result['message']}")
    else:
        lines.append("Verdict: UNVERIFIED — NOT IN LEDGER")
        lines.append(f"Note:    {result['message']}")

    return "\n".join(lines)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Offline SHA-256 checksum verifier against gta6pcportstatus.com's "
            "open-data release & malware blocklist ledger."
        )
    )
    parser.add_argument(
        "targets",
        nargs="*",
        help="One or more local file paths or 64-hex SHA-256 digests to verify.",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Print ledger summary counts and verify digest uniqueness, then exit.",
    )
    parser.add_argument(
        "--ledger",
        type=pathlib.Path,
        default=DEFAULT_LEDGER,
        help=f"Path to sha256-ledger.json (default: {DEFAULT_LEDGER})",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args(argv)

    try:
        ledger = load_ledger(args.ledger)
    except Exception as exc:
        print(f"[ERROR] Failed to read ledger {args.ledger}: {exc}", file=sys.stderr)
        return 3

    if args.stats:
        official = ledger.get("official", [])
        malware = ledger.get("malware_blocklist", [])
        decoys = ledger.get("fileless_decoys", [])
        all_hashes = [e["sha256"].lower() for e in official + malware]
        unique_ok = len(all_hashes) == len(set(all_hashes))
        summary = {
            "dataset_version": ledger.get("dataset_version", "unknown"),
            "updated_at": ledger.get("updated_at"),
            "official": len(official),
            "malware_blocklist": len(malware),
            "total_sha256": len(all_hashes),
            "fileless_decoys": len(decoys),
            "unique_hashes": len(set(all_hashes)),
            "uniqueness_ok": unique_ok,
        }
        if args.json:
            print(json.dumps(summary, indent=2))
        else:
            print(
                f"Ledger {summary['dataset_version']} ({summary['updated_at']}): "
                f"{summary['official']} official + {summary['malware_blocklist']} malware = "
                f"{summary['total_sha256']} SHA-256 digests (+ {summary['fileless_decoys']} .github decoys), "
                f"unique={summary['unique_hashes']} (ok={unique_ok})"
            )
        return 0 if unique_ok else 3

    if not args.targets:
        parser.error("the following arguments are required: targets (unless --stats is used)")

    worst_rc = 0
    results = []
    for target in args.targets:
        rc, res = inspect_target(target, ledger)
        results.append(res)
        # Priority: 2 (malware) > 3 (error) > 1 (unverified) > 0 (official)
        if rc == 2 or worst_rc == 2:
            worst_rc = 2
        elif rc == 3 or worst_rc == 3:
            worst_rc = 3
        elif rc == 1 and worst_rc == 0:
            worst_rc = 1

    if args.json:
        print(json.dumps(results[0] if len(results) == 1 else results, indent=2))
    else:
        print(("\n" + "-" * 72 + "\n").join(format_human(r) for r in results))

    return worst_rc


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
