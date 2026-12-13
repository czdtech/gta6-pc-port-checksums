# GTA 6 PC Port Checksums & Open-Data Status Ledger

> **Compliance Notice:** This repository contains **0 game files, 0 copyrighted assets, 0 binary mirrors, and 0 repacks — read-only metadata and cryptographic checksums only.** Independent public-record tracker; not affiliated with Rockstar Games or Take-Two Interactive.

Public, machine-readable open-data mirror maintained by **[GTA 6 PC Port Status](https://gta6pcportstatus.com/)** (snapshot updated **2026-12-13**):

- **`254` unique SHA-256 digests** (`251` verified official releases [`191` stable, `60` test] + **`3` confirmed spoofed malware/impostor blocklist hashes**) + Xbox Series `1.0.2.1` BLAKE3 reference digest
- **`29` tracked projects** (`12` live `HTTP 200` ports, `9` DMCA `HTTP 451`, `4` removed `HTTP 404`, `4` multi-runner launchers & utilities)
- **`18` crash & exit-code diagnostic signatures** (`crashes.log` `+0x...` offsets, DXGI GPU faults, PowerShell triage checks)
- **RSS 2.0 feed** (`feed.xml`) combining all 18 telemetry changelog milestones and 4 investigative news dispatches (complementing the live on-site dispatch feed at [https://gta6pcportstatus.com/rss.xml](https://gta6pcportstatus.com/rss.xml))

---

## Interactive Web Tools & Live Pages

Use the zero-upload browser tools on **[gta6pcportstatus.com](https://gta6pcportstatus.com/)** for live telemetry and instant verification:

| Tool / Section | Canonical URL | What It Does |
| :--- | :--- | :--- |
| **Live Dual-Track Status Board** | [https://gta6pcportstatus.com/](https://gta6pcportstatus.com/) | Official Rockstar PC status (`NOT ANNOUNCED`) + live 29-project HTTP/DMCA tracker (`Stage 4 of 6`) |
| **Browser-Local SHA-256 Verifier & Scam Check** | [https://gta6pcportstatus.com/scam-check/](https://gta6pcportstatus.com/scam-check/) | Drag-and-drop WebCrypto SHA-256 file verifier (`0` bytes uploaded) + malware blocklist |
| **Exit-Code & `crashes.log` Decoder** | [https://gta6pcportstatus.com/crash-fixes/](https://gta6pcportstatus.com/crash-fixes/) | Filter all 18 signed exit codes (`-2005270523`, `-1073741819`, `-1073740791`, `Exit 78`) & hex offsets |
| **WebGL GPU Auto-Detect & Console Parity Checker** | [https://gta6pcportstatus.com/pc-requirements/](https://gta6pcportstatus.com/pc-requirements/) | Local WebGL GPU auto-detect (`0` bytes uploaded), PS5 / Series X\|S / PS5 Pro hardware parity & runner picker |
| **10-Runner Side-by-Side Build Comparator** | [https://gta6pcportstatus.com/compare/](https://gta6pcportstatus.com/compare/) | Compare VODKA, LarpCity, MiniXS, LARP-AMD, Darner, Kelvaroq & more side by side |
| **Take-Two DMCA Takedown Log** | [https://gta6pcportstatus.com/dmca-takedowns/](https://gta6pcportstatus.com/dmca-takedowns/) | Wave 1–3 GitHub filings (`~14,000+` disabled repos), Dec 11 Cloudflare notice & live survivors |

### Key Project Dossiers
- **[LarpCity v1.3.1 & Neo t10 Guide](https://gta6pcportstatus.com/larpcity/)** — Official release hashes, `v1.3.1` Final Stable, Dec 11 Cloudflare DMCA audit
- **[VODKA v0.7.0](https://gta6pcportstatus.com/projects/vodka/)** — Experimental AMD RDNA 2+ & Linux CLI, `VODKA-Setup.exe`, `vodka-rdna v1.3.0`
- **[MiniXS v2.1.2](https://gta6pcportstatus.com/projects/minixs/)** — Low-VRAM single-file runner (`86` embedded HLSL shaders)
- **[VILauncher v2.5.0](https://gta6pcportstatus.com/projects/vilauncher/)** — Cross-platform multi-runner manager (*NOT a port*; pre-cert signing notes)
- **[Kelvaroq Forensic Audit](https://gta6pcportstatus.com/projects/kelvaroq/)** — DMCA `451`, private `kelvaroq.eu` (`96%` unverified claim) & blocklisted `.7z` trojan alert

---

## Confirmed Malware & Impostor Blocklist (`3` Hashes)

> **DO NOT EXTRACT OR RUN** any archive matching a SHA-256 digest below. Even after spoofed GitHub repositories return `HTTP 404`, mirrors recirculate across Discord, YouTube, and file hosts.

| Threat Label | Spoofed Source | Fake Filename | Bytes | Confirmed Malicious SHA-256 | Forensic Alert |
| :--- | :--- | :--- | ---: | :--- | :--- |
| **FAKE KELVAROQ TROJAN** | `kelvaroq/kelvaroq (SPOOFED ORG IMPOSTOR — HTTP 404 Dec 13)` | `Kelvaroq-x64.7z (93,406,832 B TROJAN)` | 93,406,832 B | `fbc0e1c103132c79a7051ac277c622f7ed55b1fad04cf021d8458b06901cfb9a` | [Alert](https://gta6pcportstatus.com/projects/kelvaroq/) |
| **FAKE LARPCITY CLONE** | `Larp-City/larp (IMPOSTOR)` | `larp-v1.3.1.zip (FAKE 80.6 MB)` | 80,650,402 B | `17cc634e8673f8ed3de9a311e39ad5641091f1cccc1fb5ee100db603c4c160d0` | [Alert](https://gta6pcportstatus.com/larpcity/) |
| **FAKE LARP-AMD CLONE** | `larpamd/larp-amd (IMPOSTOR)` | `larp-amd-4.6.1.zip (115.3 MB FAKE)` | 115,321,397 B | `cfd86a336c732c8e2b1e78be09df56ed1a7eb3cfc8dab21d2feff2ab1cde3510` | [Alert](https://gta6pcportstatus.com/projects/larp-amd/) |

---

## Offline Verification (CLI, PowerShell & Browser)

### 1. Offline Python CLI (Zero Dependencies)

```bash
# Verify a local file directly against data/sha256-ledger.json
python3 scripts/verify_hash.py /path/to/archive.zip

# Verify a raw 64-hex SHA-256 digest (returns exit 0 = official, 1 = unverified, 2 = MALWARE BLOCKLIST)
python3 scripts/verify_hash.py 646510d49837cad8b7efc6adb5b48a7e1abcad36da95a07bee05cde66e6dd7a8
python3 scripts/verify_hash.py fbc0e1c103132c79a7051ac277c622f7ed55b1fad04cf021d8458b06901cfb9a
```

### 2. Windows PowerShell / Linux / macOS One-Liners

```powershell
# Windows PowerShell
(Get-FileHash .\larp-v1.3.1-windows-FULL.zip -Algorithm SHA256).Hash.ToLower()
```

```bash
# Linux / macOS
sha256sum larp-v1.3.1-windows-FULL.zip
```

Prefer zero-install drag-and-drop verification? Drop any file into **[gta6pcportstatus.com/scam-check/](https://gta6pcportstatus.com/scam-check/)** — hashing runs 100% locally in your browser via WebCrypto (`0` bytes uploaded).

---

## Featured Latest Official Release Checksums

All **`251`** official digests (`191` stable + `60` test builds across 24 projects/forks/launchers) live in [`data/sha256-ledger.json`](data/sha256-ledger.json).

| Project | Release Tag | Filename | Bytes | Official SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| [LarpCity](https://gta6pcportstatus.com/larpcity/) | `v1.3.1` | `larp-v1.3.1-windows-FULL.zip` | 133,940,605 B | `646510d49837cad8b7efc6adb5b48a7e1abcad36da95a07bee05cde66e6dd7a8` |
| [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `v0.7.0` | `vodka-win64.zip` | 18,128,079 B | `5b13c9a6b0df6579185e0d856c015afacced2a65d93d4817838ba18f98880a19` |
| [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `v0.7.0` | `VODKA-Setup.exe` | 13,542,992 B | `ce0abf26e39e8f995debce429fe40a3aebd2c2413cf762b18199d9a428b743d4` |
| [MiniXS](https://gta6pcportstatus.com/projects/minixs/) | `v2.1.2` | `MiniXS.exe` | 34,950,656 B | `d8bd77189c3ff87c620523120db5b9bf2748b9b304709493afd6a24d280f91e6` |
| [VILauncher](https://gta6pcportstatus.com/projects/vilauncher/) | `v2.5.0` | `VILauncher.exe` | 60,427,264 B | `6aee3c374510177a7379bdf16ff46ee56ce1837c2713e83eab04cc186cf8d3db` |
| [LARP-AMD](https://gta6pcportstatus.com/projects/larp-amd/) | `amd-4.7.3` | `larp-amd-4.7.3.zip` | 128,635,730 B | `37cf0273d5cd5eafaaea2547756636b1fe6449d5000b39c9d4401b3813176d85` |
| [Darner](https://gta6pcportstatus.com/projects/darner/) | `v2026.12.12.03` | `darner.exe` | 41,252,864 B | `689958981de7d5d15a6807651ea147c9c063bee49de99a92bed54b1c8d3b1ded` |
| [AmericasLauncher](https://gta6pcportstatus.com/projects/americas-launcher/) | `v3.2.1` | `AmericasLauncher-v3.2.1-win-x64.zip` | 73,181,488 B | `c3bfa1f5bb319323d15b36f8cd1960e71f3f1d3db597e2fea1b4fd679602cf03` |
| [XSEmu](https://gta6pcportstatus.com/projects/xsemu/) | `v0.7.7` | `XSEmuLauncher-windows.zip` | 46,633,861 B | `caa3caec433d7b22b1bbaa1abda772f9fc93484f1dfffec80239e7eb717c2d91` |
| [LarpCity Neo](https://gta6pcportstatus.com/larpcity/) | `neo-t10` | `larpcity-neo-t10-windows-nvidia-FULL.zip` | 132,458,814 B | `a782142c337fa1f09d8b9c66695fb714c241cc11cf384477f2242bd2479eab8c` |
| [VODKA-RDNA](https://gta6pcportstatus.com/projects/vodka/) | `v1.3.0` | `vodka-rdna-win64.zip` | 12,480,335 B | `5fdbbea942188ccbd7871d61167f27f6aa670c779e44a94fb5d95d35c221f059` |
| [GIMZZY](https://gta6pcportstatus.com/projects/gimzzy/) | `4.7` | `GimzzyLarpV4.7-xsemu.zip` | Catalog digest | `088fe67c1c6ebe93a5262448ffbd5e01ca57d5824388d786a02d302081fd2756` |

**Xbox Series `1.0.2.1` Reference BLAKE3:** `b99f876b74d4a77f03af5f878223b27bd647b5c35a79d5decd9f716504239e93` *(used by runners to reject untested console patch `1.0.3.1` / `1.003.001`)*.

---

## 29-Project Live HTTP & DMCA Status Ledger (2026-12-13)

Full structured dataset: [`data/projects-status.json`](data/projects-status.json) · Live web directory: [https://gta6pcportstatus.com/projects/](https://gta6pcportstatus.com/projects/)

| # | Project | Tracked Repo Slug | Board Status | Stage | DMCA Filing |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 1 | [CNF / LARP](https://gta6pcportstatus.com/projects/cnf-larp/) | `larpcity/larp` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 2 | [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `skuza-oss/vodka` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 3 | [Kelvaroq](https://gta6pcportstatus.com/projects/kelvaroq/) | `stellarr-studio/kelvaroq` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-03-take-two.md` |
| 4 | [LARP-AMD](https://gta6pcportstatus.com/projects/larp-amd/) | `iceboerg00/larp-amd` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 5 | [Gimzzy (GIMZZY LARP)](https://gta6pcportstatus.com/projects/gimzzy/) | `atox07/GimmzyLARP-3.0-out-preload` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 6 | [MiniXS](https://gta6pcportstatus.com/projects/minixs/) | `Androtim/MiniXS` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 7 | [VIctory-xmem](https://gta6pcportstatus.com/projects/victory-xmem/) | `lobomfz/VIctory-xmem` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 8 | [Darner](https://gta6pcportstatus.com/projects/darner/) | `tyr0nsur/Darner` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 9 | [Foxhound](https://gta6pcportstatus.com/projects/foxhound/) | `readmet3xt-lab/foxhound` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 10 | [AmericasLauncher (Manager)](https://gta6pcportstatus.com/projects/americas-launcher/) | `isaac-btw/AmericasLauncher` | **NOT A PORT** (`HTTP 200`) | Utility · Multi-Runner Manager | — |
| 11 | [VILauncher (Multi-Runner)](https://gta6pcportstatus.com/projects/vilauncher/) | `dazacode/vilauncher` | **NOT A PORT** (`HTTP 200`) | Utility · Cross-Platform Launcher | — |
| 12 | [XSEmu](https://gta6pcportstatus.com/projects/xsemu/) | `zortos293/XSEmu` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 13 | [ReVIctory](https://gta6pcportstatus.com/projects/revictory/) | `ReTerryDavis/ReVIctory` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 14 | [Broadside-RT](https://gta6pcportstatus.com/projects/broadside-rt/) | `Kemerd/Broadside-RT` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 15 | [Project Whiplash](https://gta6pcportstatus.com/projects/whiplash/) | `vishhhh999/Whiplash-NVIDIA` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | — |
| 16 | [VIctory](https://gta6pcportstatus.com/projects/victory/) | `Marvisak/VIctory` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-6.md` |
| 17 | [VIctory-NVIDIA](https://gta6pcportstatus.com/projects/victory-nvidia/) | `trustno1-coder/VIctory-NVIDIA` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-2.md` |
| 18 | [ScarlettPort](https://gta6pcportstatus.com/projects/scarlettport/) | `ZigZagBoi1/ScarlettPort` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-9.md` |
| 19 | [Veyra (LTT 60FPS Stream)](https://gta6pcportstatus.com/projects/veyra/) | `Likely7/Veyra-NRVideo` | **NOT A PORT** (`HTTP 200`) | Utility · Requires PS5/Xbox | — |
| 20 | [XCL](https://gta6pcportstatus.com/projects/xcl/) | `xcl-dev/xcl` | **DMCA** (`HTTP 451`) | Stage 1 · Groundwork | `2026-12-03-take-two-3.md` |
| 21 | [Belobug](https://gta6pcportstatus.com/projects/belobug/) | `Belobug/VIctory-Belobug-AMD` | **GONE** (`HTTP 404`) | Stage 4 · In-Game 3D | — |
| 22 | [Project Neptune](https://gta6pcportstatus.com/projects/neptune/) | `nebb31/ProjectNeptuneVI` | **GONE** (`HTTP 404`) | Stage 3 · Menus / Render | — |
| 23 | [victory-fork (hyphennn)](https://gta6pcportstatus.com/projects/victory-fork/) | `fxceless/victory-fork` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-8.md` |
| 24 | [AnyXboxX & KLBF Lab](https://gta6pcportstatus.com/projects/anyxboxx/) | `LooperSalty/AnyXboxX` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01 Wave 2 Take-Two DMCA (HTTP 451)` |
| 25 | [VIctory-macOS](https://gta6pcportstatus.com/projects/#p-victory-macos) | `halfwave50/VIctory-macOS-halfwave50` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01 Wave 2 Take-Two DMCA (HTTP 451)` |
| 26 | [Project Leonida](https://gta6pcportstatus.com/projects/leonida/) | `ItsNotRexed/Leonida` | **DMCA** (`HTTP 404`) | Stage 2 · Boots | `2026-11-24-take-two.md` |
| 27 | [five-star-recomp](https://gta6pcportstatus.com/projects/#p-fivestar) | `ThatRecompDev/five-star-recomp` | **GONE** (`HTTP 404`) | Stage 2 · Boots | — |
| 28 | [CGBJ / cool_fox (MP Clip)](https://gta6pcportstatus.com/projects/#p-cgbj) | `codec-d/cool_fox` | **GONE** (`HTTP 404`) | Stage 3 · Menus / Render | — |
| 29 | [ViceHex (Save Editor)](https://gta6pcportstatus.com/projects/vicehex/) | `spk-c/ViceHex` | **NOT A PORT** (`HTTP 200`) | Utility · Save Converter | — |

---

## Repository Files & Raw Machine-Readable Endpoints

| File | Description | Raw Endpoint |
| :--- | :--- | :--- |
| [`data/sha256-ledger.json`](data/sha256-ledger.json) | `251` official + `3` malware blocklist SHA-256 digests + Xbox `1.0.2.1` BLAKE3 | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/sha256-ledger.json) |
| [`data/projects-status.json`](data/projects-status.json) | All `29` tracked projects, HTTP/DMCA states, stages & canonical backlinks | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/projects-status.json) |
| [`data/exit-codes.json`](data/exit-codes.json) | All `18` crash/exit-code diagnostics, `crashes.log` offsets & PowerShell commands | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/exit-codes.json) |
| [`feed.xml`](feed.xml) | Valid RSS 2.0 feed (all 18 changelog milestones + 4 news dispatches) | [Raw RSS 2.0](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/feed.xml) |
| [`scripts/verify_hash.py`](scripts/verify_hash.py) | Zero-dependency Python 3 offline file & hash verifier CLI | [Raw Script](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/scripts/verify_hash.py) |
| [`LICENSE`](LICENSE) | MIT License (open JSON/XML metadata & verification script) | [Raw License](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/LICENSE) |

### Latest Investigative Dispatches
- **2026-12-13** — [GTA 6 PC Port FPS Benchmarks: GTX 1060 Up to RTX 5090](https://gta6pcportstatus.com/news/gta-6-pc-port-fps-benchmarks/) *(Benchmarks)*
- **2026-12-09** — [GTA 6 PC Port Malware Wave: Cloned GitHub Repos & Traps](https://gta6pcportstatus.com/news/gta-6-pc-port-github-malware-traps/) *(Security)*
- **2026-12-09** — [GTA 6 PC Port Repos Move Off GitHub After DMCA Sweeps](https://gta6pcportstatus.com/news/gta-6-pc-port-off-github-shift/) *(Ecosystem)*
- **2026-12-07** — [GTA 6 PC Port AI Race: Claude Limits & Coding Reality](https://gta6pcportstatus.com/news/gta-6-pc-port-claude-ai-coding/) *(Engineering)*

---

## Legal & Non-Affiliation Disclaimer

This repository publishes **only** public-record cryptographic SHA-256 checksums, HTTP/DMCA status telemetry, technical exit-code diagnostics, and RSS metadata mirrored from [https://gta6pcportstatus.com/](https://gta6pcportstatus.com/). It contains **0 game files, 0 copyrighted Rockstar Games or Take-Two Interactive assets, 0 compiled binaries, 0 binary mirrors, and 0 repacks or torrent links**. All trademarks belong to their respective owners. Licensed under the [MIT License](LICENSE).
