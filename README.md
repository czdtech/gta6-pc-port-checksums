# GTA 6 PC Port Checksums & Open-Data Status Ledger

> **Compliance Notice:** This repository contains **0 game files, 0 copyrighted assets, 0 binary mirrors, and 0 repacks — read-only metadata and cryptographic checksums only.** Independent public-record tracker; not affiliated with Rockstar Games or Take-Two Interactive.

Public, machine-readable open-data mirror maintained by **[GTA 6 PC Port Status](https://gta6pcportstatus.com/)** (**v30**, snapshot updated **2026-12-18**):

- **`434` unique SHA-256 digests** (`414` verified official & community-pinned releases [`327` stable, `84` test, `3` community-pinned via XSEmu] + **`20` confirmed spoofed malware/impostor blocklist hashes** + **`2` fileless `.github` Org decoys**) + Xbox Series `1.0.2.1` BLAKE3 reference digest
- **`34` tracked projects** (`8` live `HTTP 200` port repos [noting `Broadside-RT` officially unmaintained Dec 12] + `5` live `HTTP 200` non-port tools, `14` DMCA `HTTP 451`, `7` offline/removed `HTTP 404` across `23` Take-Two DMCA notices disabling `~15,600+` GitHub repositories through Wave 4)
- **`20` crash & exit-code diagnostic signatures** (including `-529697949` / `0xE06D7363` C++ unhandled exception, Frame 0 `0x80000003` / `LARP_ALLOW_NO_RT=1` / `DelusionFix` / MiniXS RT-ON, `crashes.log` `+0x...` offsets, DXGI GPU faults & PowerShell checks)
- **RSS 2.0 feed** (`feed.xml`) combining all 23 telemetry changelog milestones and 4 investigative news dispatches (complementing the live on-site dispatch feed at [https://gta6pcportstatus.com/rss.xml](https://gta6pcportstatus.com/rss.xml))

---

## Interactive Web Tools & Live Pages

Use the zero-upload browser tools on **[gta6pcportstatus.com](https://gta6pcportstatus.com/)** for live telemetry and instant verification:

| Tool / Section | Canonical URL | What It Does |
| :--- | :--- | :--- |
| **Live Dual-Track Status Board** | [https://gta6pcportstatus.com/](https://gta6pcportstatus.com/) | Official Rockstar PC status (`NOT ANNOUNCED`) + live 34-project HTTP/DMCA tracker (`Stage 4 of 6`, Wave 4 synced) |
| **Browser-Local SHA-256 Verifier & Scam Check** | [https://gta6pcportstatus.com/scam-check/](https://gta6pcportstatus.com/scam-check/) | Drag-and-drop WebCrypto SHA-256 file & URL/repo/PowerShell verifier (`0` bytes uploaded) across `414` official + `20` malware hashes (`434` total) + `2` `.github` decoys |
| **Exit-Code & `crashes.log` Decoder** | [https://gta6pcportstatus.com/crash-fixes/](https://gta6pcportstatus.com/crash-fixes/) | Filter all `20` signed exit codes (`-529697949`, `-2005270523`, `-1073741819`, `-1073740791`, `Exit 78`, `LARP_ALLOW_NO_RT=1`) & hex offsets |
| **WebGL GPU Auto-Detect & Console Parity Checker** | [https://gta6pcportstatus.com/pc-requirements/](https://gta6pcportstatus.com/pc-requirements/) | Local WebGL GPU auto-detect (`0` bytes uploaded), PS5 / Series X\|S / PS5 Pro hardware parity & runner picker (VODKA v0.7.7, Clancy v1.9.9, Vodka Legacy v0.8.8) |
| **13-Runner Side-by-Side Build Comparator** | [https://gta6pcportstatus.com/compare/](https://gta6pcportstatus.com/compare/) | Compare VODKA v0.7.7, Clancy v1.9.9, JAXE v2026.12.18.7, Gimzzy V5-1, Darner v2026.12.17.01 (Gitea), archived LarpCity / MiniXS / Whiskey & more |
| **Take-Two DMCA Takedown Log** | [https://gta6pcportstatus.com/dmca-takedowns/](https://gta6pcportstatus.com/dmca-takedowns/) | Wave 1–4 GitHub filings (`23` notices / `~15,600+` disabled repos incl. `2026-12-15-take-two.md`), off-GitHub Gitea survivors & live status |

### Key v30 / Wave 4 Highlights (Dec 18, 2026)
- **[VODKA v0.7.7](https://gta6pcportstatus.com/projects/vodka/)** (`13,481★`, `skuza-oss/vodka`) — Live `HTTP 200`; triggers one-time VSH5 shader/pipeline rebuild; paired with `vodka-rdna v1.4.2-pre.3` / `v1.4.1` (`556★` + Gitea mirror) & `tequila v0.3.0` (`209★`).
- **[Clancy (`clancy-larp`) v1.9.9](https://gta6pcportstatus.com/projects/clancy-larp/)** (`465★`, `ka1qux/clancy-larp`) — Live `HTTP 200`; Win + Linux multi-GPU LARP fork (NVIDIA one-time shader re-translate); `motherforge/mothercore` (`26★`) flagged as attribution-stripped clone.
- **[JAXE v2026.12.18.7](https://gta6pcportstatus.com/projects/jaxe/)** (`29★`, `git.gtahub.st/MrEikka/jaxe`) — Off-GitHub Gitea `HTTP 200` (`97.85 MB`, `#160` RX 7000/9000 damage crash fix); author ships 0 checksum sidecars (automated patrol `v2026.12.18.7`, `v2026.12.18.5` & XSEmu-pinned `v2026.12.16.1` / `v2026.12.12.2` indexed in ledger).
- **[Gimzzy V5-1](https://gta6pcportstatus.com/projects/gimzzy/)** (`19★`, `git.gtahub.st/gimzzy/GimzzyLarp`) — Off-GitHub Gitea `HTTP 200` (`238.39 MB`, flicker/FG/F10 freeze fixes; XSEmu-audited `V4.8` digest in ledger).
- **[VIctory-RX580 v0.3.5](https://gta6pcportstatus.com/projects/victory-rx580/)** (`335★`, `bymsec/victory-rx580`) & **Vodka Legacy (NoMesh) `v0.8.8`** (`263★`, `cgz12345/vodka-legacy`, formerly `larp-nomesh-patch`) — Legacy non-mesh GPU forks (`v0.8.6`–`v0.8.8` added to ledger).
- **[Darner v2026.12.17.01](https://gta6pcportstatus.com/projects/darner/)** (`tyr0nsur/Darner` GitHub `HTTP 451` Wave 4; claimed Gitea `git.gtahub.st/TrustNo1/Darner` `216★` `HTTP 200`, `48.78 MB` after unbundling `nvngx_dlssnr.dll`).
- **[LarpCity / CNF (`larpcity/larp`)](https://gta6pcportstatus.com/larpcity/)** — GitHub API `HTTP 451` / Web `HTTP 404` in Dec 15 Wave 4 DMCA (`2026-12-15-take-two.md`, `+1,600` forks); off-GitHub `larpcity.xyz` & `git.larpcity.xyz` (`106★`, `v1.4-rc.2` & `neo-t15`) stay `HTTP 200`.
- **[Whiskey](https://gta6pcportstatus.com/projects/whiskey/) (`HTTP 404` Dec 15, not DMCA), [MiniXS](https://gta6pcportstatus.com/projects/minixs/) (`HTTP 404` Dec 15–16), [LARP-AMD](https://gta6pcportstatus.com/projects/larp-amd/), [VIctory-xmem](https://gta6pcportstatus.com/projects/victory-xmem/), [Foxhound](https://gta6pcportstatus.com/projects/foxhound/), [ReVIctory](https://gta6pcportstatus.com/projects/revictory/)** (`HTTP 451` Wave 4) — Historical official SHA-256 digests preserved in ledger for offline verification.
- **[AmericasLauncher v3.4.8](https://gta6pcportstatus.com/projects/americas-launcher/)** (`3,471★`), **[VILauncher v2.5.1](https://gta6pcportstatus.com/projects/vilauncher/)** (`1,140★`), **[Kerosene v0.13.1-alpha](https://gta6pcportstatus.com/projects/kerosene/)** (`750★`), **[Veyra v2.2.5](https://gta6pcportstatus.com/projects/veyra/)** (`7,242★`), **[Save Garage v1.64.0](https://gta6pcportstatus.com/save-file-location/)** (`750★`) — Live `HTTP 200` non-port tools & utilities.

---

## Active Phishing, Trojan Clusters, ClickFix & Provenance Warnings (Defanged)

> **SECURITY NOTICE:** All scam/malware domains below are intentionally **defanged** (`[.]`) with **zero clickable links**. Never visit these domains, never disable Windows Defender, and never paste obfuscated PowerShell commands from GitHub Issues or social replies.

| Campaign / Entity | Category | Forensic Verdict & Indicator (Defanged) | Advisory |
| :--- | :--- | :--- | :--- |
| **`build-kelvaroq/kelvaroq` (3-Hop Chain)** | LIVE `.7z` Trojan | LIVE `HTTP 200` 3rd-hop spoof (`@remixqnua`, 404 dls) dropping `85,646,933 B` `Kelvaroq-x64.7z` after `kelvaroq/kelvaroq` & `kelvaroq-build/kelvaroq` went `404`. Official `kelvaroq.eu` redirects `301` -> `realmoon.ai/en/` with 0 public builds; avoid unsigned post-DMCA re-uploads (`fablinoo/kelvaroq`, `Comasss/kelvaroq-build`, `bardaexe/Kelvaroq`). | [Kelvaroq Alert](https://gta6pcportstatus.com/projects/kelvaroq/) |
| **`*-build/*` & `build-*` `.7z` Cluster** | LIVE Trojan Drop Cluster | Rotated `HTTP 200` repos dropping `.7z` trojans: `build-tequila/tequila` (72 dls, replacing `404` `tequila-build`), `LMB-build/larp-more-better` (296 dls, exact `91,992,128 B` match), `VISF-build/VISF` (43 dls, `91,992,112 B`), `CNF-larp-amd/larp-amd` (68 dls, `82,144,949 B`), `build-vodka/vodka` (208 dls), `vodka-amd-build/vodka-amd` (180 dls), `larpcity-build/larpcity` (257 dls), & `Americas-Launcher-desktop/AmericasLauncher` (4 dls, replacing `404` `Americas-Launcher`). | [Scam Check](https://gta6pcportstatus.com/scam-check/) |
| **Fileless `.github` Decoys & Fake Ports** | Org Decoy / Spoof Repos | Two fileless Org README decoys (`Americas-Launcher-GTA/.github` & `GTA-Americas-Launcher/.github`) pushing `bit[.]ly/americaslauncher`; `mgzta/whiskey` (20 dls, size-mismatched `whiskey-win64.zip`); `reinmolly/GTA-6-PC-RELEASE-PORT-2026` (`gta6.setup.x64.zip` lure). | [Scam Check](https://gta6pcportstatus.com/scam-check/) |
| **`veyra-nrv[.]com`, `syslab[.]sbs` & `gitapp[.]click`** | Phishing / ClickFix / Password Lures | `veyra-nrv[.]com` (`Veyra NRV.exe` `Wacatac.B!ml` stealer/miner) & `syslab[.]sbs` ClickFix PowerShell (`iex (irm ...)`) fail DNS as of Dec 18 but stay blocklisted alongside `gitapp[.]click` (`Archive password: 123`) & Huntress `PROMO2026` / `PASS.2026.zip` / `REVSTEALER` packs. | [Veyra Alert](https://gta6pcportstatus.com/projects/veyra/) · [Scam Check](https://gta6pcportstatus.com/scam-check/) |
| **`monte-alt/vesper` & `motherforge/mothercore`** | Closed-Source / Stripped Clone | `monte-alt/vesper` (`201★`, `v1.0.1`, 2,202 dls) distributes closed-source unverifiable `.exe` binaries; `motherforge/mothercore` (`26★`, `v0.3.5`) stripped upstream `ka1qux/clancy-larp` GPL credits. | [Clancy Expose](https://gta6pcportstatus.com/projects/clancy-larp/) |

---

## Confirmed Malware & Impostor Blocklist (`20` Hashes + `2` `.github` Decoys)

> **DO NOT EXTRACT OR RUN** any archive matching a SHA-256 digest below. Even after spoofed GitHub repositories return `HTTP 404`, mirrors recirculate across Discord, YouTube, and file hosts.

| Threat Label | Spoofed Source | Fake Filename | Bytes | Confirmed Malicious SHA-256 | Forensic Alert |
| :--- | :--- | :--- | ---: | :--- | :--- |
| **FAKE KELVAROQ TROJAN (3rd Hop)** | `build-kelvaroq/kelvaroq (IMPOSTOR — LIVE HTTP 200)` | `Kelvaroq-x64.7z (85,646,933 B TROJAN)` | 85,646,933 B | `663423033cb824891c952189ca6e212c7becf3c0689d4c0ecd0ca01f3b5e1504` | [Alert](https://gta6pcportstatus.com/projects/kelvaroq/) |
| **FAKE KELVAROQ TROJAN (2nd Hop)** | `kelvaroq-build/kelvaroq (IMPOSTOR — HTTP 404 Dec 15)` | `Kelvaroq-x64.7z (93,406,832 B TROJAN)` | 93,406,832 B | `278210c50d114ddfd4094d2e5f7d0791b61b69b8aceac13b3979960272d605e4` | [Alert](https://gta6pcportstatus.com/projects/kelvaroq/) |
| **FAKE KELVAROQ TROJAN (1st Hop)** | `kelvaroq/kelvaroq (SPOOFED ORG IMPOSTOR — HTTP 404 Dec 13)` | `Kelvaroq-x64.7z (93,406,832 B TROJAN)` | 93,406,832 B | `fbc0e1c103132c79a7051ac277c622f7ed55b1fad04cf021d8458b06901cfb9a` | [Alert](https://gta6pcportstatus.com/projects/kelvaroq/) |
| **FAKE TEQUILA TROJAN (Rotated)** | `build-tequila/tequila (IMPOSTOR — LIVE HTTP 200)` | `tequila-launcher-x64.7z (91,992,128 B TROJAN)` | 91,992,128 B | `02b368fed3fb8f78e8d6623164eb91eeef061dd112f4c0968b12fe71f3e3afb1` | [Alert](https://gta6pcportstatus.com/projects/vodka/) |
| **FAKE TEQUILA TROJAN (Prior Hop)** | `tequila-build/tequila (IMPOSTOR — HTTP 404 Dec 16)` | `tequila-launcher-x64.7z (91,992,128 B TROJAN)` | 91,992,128 B | `a79a1f47bba018f57f331f3079a98c7daee372c46947f12a2c9cbb2aed302693` | [Alert](https://gta6pcportstatus.com/projects/vodka/) |
| **FAKE LMB TROJAN** | `LMB-build/larp-more-better (IMPOSTOR — LIVE HTTP 200)` | `larp-more-better_x64.7z (91,992,128 B TROJAN)` | 91,992,128 B | `b498d2aad277c22afbe7608d0cc5434d3c364be099a28a23a627d6c01596c275` | [Alert](https://gta6pcportstatus.com/scam-check/) |
| **FAKE VISF TROJAN** | `VISF-build/VISF (IMPOSTOR — LIVE HTTP 200)` | `VISF-Mod-x64.7z (91,992,112 B TROJAN)` | 91,992,112 B | `5e8116976eb6e381edf94cd927b03c79791c30e57e04d4fa2daa752cdce144ce` | [Alert](https://gta6pcportstatus.com/scam-check/) |
| **FAKE LARP-AMD TROJAN** | `CNF-larp-amd/larp-amd (IMPOSTOR — LIVE HTTP 200)` | `larp-amd-Windows-x64.7z (82,144,949 B TROJAN)` | 82,144,949 B | `5cf07cc5bfdb6040831ebbf5f5167b8798eac7e55352c9d860448441318b7b65` | [Alert](https://gta6pcportstatus.com/projects/larp-amd/) |
| **FAKE AMERICASLAUNCHER TROJAN (Rotated)** | `Americas-Launcher-desktop/AmericasLauncher (IMPOSTOR — LIVE HTTP 200)` | `AmericasLauncher-v2.2.2-win-x64.7z (104,793,173 B TROJAN)` | 104,793,173 B | `c26572f7c84ebe7ffaf77ef64c7a54c91d54d33b863b92d59fdd0ba340e76a25` | [Alert](https://gta6pcportstatus.com/projects/americas-launcher/) |
| **FAKE AMERICASLAUNCHER TROJAN (Prior)** | `Americas-Launcher/AmericasLauncher (IMPOSTOR — HTTP 404 Dec 16)` | `AmericasLauncher-v2.2.2-win-x64.7z (104,793,173 B TROJAN)` | 104,793,173 B | `99a7228317378805850a5a95219af11402c4b1cf5dcf5b81230409f506eba0be` | [Alert](https://gta6pcportstatus.com/projects/americas-launcher/) |
| **FAKE AMERICASLAUNCHER CLONE** | `americaslauncher-gta6/americas-launcher-cnf (IMPOSTOR — LIVE HTTP 200)` | `americas-launcher-v2.5.5.zip (115,141,872 B TROJAN)` | 115,141,872 B | `4286fb80e948f09331a5fd608396448539bc669385069b846d149ecb080bb31e` | [Alert](https://gta6pcportstatus.com/projects/americas-launcher/) |
| **FAKE VODKA TROJAN** | `build-vodka/vodka (IMPOSTOR — LIVE HTTP 200)` | `VODKA-x64.7z (89,898,042 B TROJAN)` | 89,898,042 B | `541dc3a2dba17f50a4b979dc9da7a4407fb981c3a9561ed03bc74bb9cf9242c4` | [Alert](https://gta6pcportstatus.com/projects/vodka/) |
| **FAKE VODKA-AMD TROJAN** | `vodka-amd-build/vodka-amd (IMPOSTOR — LIVE HTTP 200)` | `VODKA-AMD-x64.7z (89,898,050 B TROJAN)` | 89,898,050 B | `23aa3e7d494fdfd1bc2a568c2860ea99a631646baa8f625851e1f7a81b9afe2d` | [Alert](https://gta6pcportstatus.com/projects/vodka/) |
| **FAKE LARPCITY TROJAN** | `larpcity-build/larpcity (IMPOSTOR — LIVE HTTP 200)` | `larpcity-x64.7z (89,898,050 B TROJAN)` | 89,898,050 B | `0241e0489596c052207840a51af5f977210f4c6f4c7f4dacc7c8c22bd4b7b043` | [Alert](https://gta6pcportstatus.com/larpcity/) |
| **FAKE WHISKEY IMPOSTOR** | `mgzta/whiskey (IMPOSTOR — LIVE HTTP 200)` | `whiskey-win64.zip (18,641,195 B IMPOSTOR)` | 18,641,195 B | `af7c10b1b2f3d92b6c730bc92a37a71f85dab561f52460cc30499966769871d1` | [Alert](https://gta6pcportstatus.com/projects/whiskey/) |
| **FAKE PC PORT RELEASE** | `reinmolly/GTA-6-PC-RELEASE-PORT-2026 (IMPOSTOR — LIVE HTTP 200)` | `gta6.setup.x64.zip (12,831,548 B IMPOSTOR)` | 12,831,548 B | `31e8ea35439bb0ecac21a37272b6288a197bd88c4694c514e750a740ef86f7a5` | [Alert](https://gta6pcportstatus.com/scam-check/) |
| **FAKE INSTALLER TROJAN BOTNET** | `Uploadtreclip/gta6-gta-6-pc-updated & neutronattorneygraph/gta6-pc-gta-6-updated (HTTP 404 Dec 16)` | `Installer-x64-v1.3.8.zip (20,027,476 B TROJAN)` | 20,027,476 B | `6eb9162ca18b98ec5ac6b8784ea03e4378f93b7071f2a2a9313bd89b4996323a` | [Alert](https://gta6pcportstatus.com/scam-check/) |
| **FAKE TRAINER / PORT TROJAN** | `ProtectorProvide71/gta-6-pc-port (HTTP 404 Dec 16)` | `Installer-x64-v1.2.9.zip (3,575,049 B TROJAN)` | 3,575,049 B | `25a499e7aba65af6b2a26569af26f2bc477f4aed43e05dd84fc6501411855d09` | [Alert](https://gta6pcportstatus.com/projects/kerosene/) |
| **FAKE LARPCITY CLONE** | `Larp-City/larp (IMPOSTOR)` | `larp-v1.3.1.zip (FAKE 80.6 MB)` | 80,650,402 B | `17cc634e8673f8ed3de9a311e39ad5641091f1cccc1fb5ee100db603c4c160d0` | [Alert](https://gta6pcportstatus.com/larpcity/) |
| **FAKE LARP-AMD CLONE** | `larpamd/larp-amd (IMPOSTOR)` | `larp-amd-4.6.1.zip (115.3 MB FAKE)` | 115,321,397 B | `cfd86a336c732c8e2b1e78be09df56ed1a7eb3cfc8dab21d2feff2ab1cde3510` | [Alert](https://gta6pcportstatus.com/projects/larp-amd/) |

---

## Offline Verification (CLI, PowerShell & Browser)

### 1. Offline Python CLI (Zero Dependencies)

```bash
# Inspect ledger totals and verify uniqueness (414 official + 20 malware = 434 + 2 decoys)
python3 scripts/verify_hash.py --stats

# Verify a local file directly against data/sha256-ledger.json
python3 scripts/verify_hash.py /path/to/archive.zip

# Verify a raw 64-hex SHA-256 digest (exit 0 = official, 1 = unverified, 2 = MALWARE BLOCKLIST)
python3 scripts/verify_hash.py 33adef9bf127396137a40876e6ff0eae59da65ca95745c61224234db10961971
python3 scripts/verify_hash.py 5bae52410780a4f5446ac9d705e174f38271b0d4c90e0e66b4303fff6812b8cd
python3 scripts/verify_hash.py 663423033cb824891c952189ca6e212c7becf3c0689d4c0ecd0ca01f3b5e1504
```

### 2. Windows PowerShell / Linux / macOS One-Liners

```powershell
# Windows PowerShell
(Get-FileHash .\vodka-win64.zip -Algorithm SHA256).Hash.ToLower()
```

```bash
# Linux / macOS
sha256sum vodka-win64.zip
```

Prefer zero-install drag-and-drop verification? Drop any file into **[gta6pcportstatus.com/scam-check/](https://gta6pcportstatus.com/scam-check/)** — hashing runs 100% locally in your browser via WebCrypto (`0` bytes uploaded).

---

## Featured Latest Official Release Checksums

All **`414`** official & community-pinned digests (`327` stable + `84` test + `3` community-pinned across tracked projects, forks, launchers & utilities) live in [`data/sha256-ledger.json`](data/sha256-ledger.json) and [`SHA256SUMS.txt`](SHA256SUMS.txt).

| Project | Release Tag | Filename | Bytes | Official SHA-256 |
| :--- | :--- | :--- | ---: | :--- |
| [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `v0.7.7` | `vodka-win64.zip` | 24,205,186 B | `33adef9bf127396137a40876e6ff0eae59da65ca95745c61224234db10961971` |
| [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `v0.7.7` | `vodka-linux-x86_64.tar.gz` | 26,318,743 B | `b1f7d2a418094d909a6667dba03966fdd00ecd4346929645201b8852c22fdd4e` |
| [VODKA-RDNA](https://gta6pcportstatus.com/projects/vodka/) | `v1.4.2-pre.3` | `vodka-rdna-win64.zip` | 20,758,789 B | `a4f8846c7f861d146a8ab45ea2e254fa7dceeafc14a621ffb67da67e73c4a024` |
| [VODKA-RDNA](https://gta6pcportstatus.com/projects/vodka/) | `v1.4.1` | `vodka-rdna-win64.zip` | 12,778,765 B | `c3e189d847b7343b54243db480b13e946f72a5fd5fd2c24f9510c5457277e9f1` |
| [Clancy](https://gta6pcportstatus.com/projects/clancy-larp/) | `v1.9.9` | `Clancy-1.9.9.zip` | 26,133,033 B | `2c917de338a0e7c9a37458e24c138e0b163524e58e12a195a7de92cc79c855c5` |
| [Tequila](https://gta6pcportstatus.com/projects/vodka/) | `v0.3.0` | `tequila-win64.zip` | 19,448,044 B | `494ddccdd5665491e39e94e85629bf83e1e6904dab33a7e0827359a9289d6553` |
| [JAXE](https://gta6pcportstatus.com/projects/jaxe/) | `v2026.12.18.7` | `jaxe-v2026.12.18.7.zip` | 97,853,717 B | `df722f61fd84e17ca29054f87da04341552135930f2aabcb1ea277ed133725b8` |
| [JAXE](https://gta6pcportstatus.com/projects/jaxe/) | `v2026.12.18.5` *(superseded by `v2026.12.18.7`)* | `jaxe-v2026.12.18.5.zip` | 97,850,489 B | `d2ad8d796c36f3e7dafe1602217122a83ffbedfad89f2a33bd5ee0118f5abd35` |
| [JAXE](https://gta6pcportstatus.com/projects/jaxe/) | `v2026.12.16.1` *(XSEmu #740 pin)* | `jaxe-v2026.12.16.1.zip` | 96,878,260 B | `c3384b1e1b418d5c8d24adb4b50ae6db98e4bd68b1e152e41361f7816a91c9b3` |
| [GIMZZY](https://gta6pcportstatus.com/projects/gimzzy/) | `V4.8` *(XSEmu-audited)* | `GimzzyLarpV4.8.zip` | 235,390,282 B | `34ad1ef250492efd21a52eae10505f6fa9bf8a06df4bb361aad55a563b0994c4` |
| [Vodka Legacy (NoMesh)](https://gta6pcportstatus.com/projects/victory-rx580/) | `v0.8.8` | `vodka-nomesh-v0.8.8-win64.zip` | 201,406,178 B | `5bae52410780a4f5446ac9d705e174f38271b0d4c90e0e66b4303fff6812b8cd` |
| [AmericasLauncher](https://gta6pcportstatus.com/projects/americas-launcher/) | `v3.4.8` | `AmericasLauncher-v3.4.8-win-x64.zip` | 73,784,123 B | `68bcf838f2c2caf1cb42b4a33c04d826965e63472e463c13f8751d117bdd838a` |
| [VILauncher](https://gta6pcportstatus.com/projects/vilauncher/) | `v2.5.1` | `VILauncher.exe` | 60,335,104 B | `1c3171af0308a5d2e15971a43c95ee9ddbce1046896558eae4fcf4efaeef4ed2` |
| [Kerosene](https://gta6pcportstatus.com/projects/kerosene/) | `v0.13.1-alpha` | `Kerosene-0.13.1-alpha-larp.zip` | 9,073,383 B | `c52a9c74a5204abc10d77c9ac7b42534f9a026adea42d8bdcd27c3c6240cf1ba` |
| [Save Garage](https://gta6pcportstatus.com/save-file-location/) | `v1.64.0` | `SaveGarage-1.64.0-windows-x64.zip` | 46,593,022 B | `23f47ea148998c00facc5593bb44cc3819a31c8080562b70c0725e734e8d7a17` |
| [XSEmu](https://gta6pcportstatus.com/projects/xsemu/) | `v0.7.8` | `XSEmuLauncher-windows.zip` | 46,666,853 B | `ed893d2483bc7e72ebc96373c311de5caaaa60f5f7ce496c0c02e9de83bbb49b` |
| [LarpCity](https://gta6pcportstatus.com/larpcity/) | `v1.3.1` *(GH 404/451 archive)* | `larp-v1.3.1-windows-FULL.zip` | 133,940,605 B | `646510d49837cad8b7efc6adb5b48a7e1abcad36da95a07bee05cde66e6dd7a8` |
| [MiniXS](https://gta6pcportstatus.com/projects/minixs/) | `v2.1.2` *(GH 404 archive)* | `MiniXS.exe` | 34,950,656 B | `d8bd77189c3ff87c620523120db5b9bf2748b9b304709493afd6a24d280f91e6` |
| [VIctory-RX580](https://gta6pcportstatus.com/projects/victory-rx580/) | `v0.3.5` | `OldWolf-rx580-simo.zip` | 71,947,706 B | `f8f46a24860ac2dfe895b54a5a27efc527da623787d32e9a3a5c186f8e8f872d` |
| [Veyra](https://gta6pcportstatus.com/projects/veyra/) | `v2.2.5` | `Veyra-2.2.5-NVIDIA-win64-portable.zip` | 801,517,967 B | `33570e6958582fc73304f470ec5e0d1b88c1d7225cb042a5ee521b286eca5e4e` |

**Xbox Series `1.0.2.1` Reference BLAKE3:** `b99f876b74d4a77f03af5f878223b27bd647b5c35a79d5decd9f716504239e93` *(used by runners to reject untested console patch `1.0.3.1` / `1.003.001`)*.

---

## 34-Project Wave 4 HTTP & DMCA Status Ledger (2026-12-18)

Summary: **`8` live port repos + `5` live non-port tools (`HTTP 200`), `14` DMCA (`HTTP 451`), `7` offline/removed (`HTTP 404`)** across `23` Take-Two DMCA notices (`~15,600+` disabled GitHub repos). Full structured dataset: [`data/projects-status.json`](data/projects-status.json) · Live web directory: [https://gta6pcportstatus.com/projects/](https://gta6pcportstatus.com/projects/)

| # | Project | Tracked Repo Slug | Board Status | Stage | DMCA Filing / Notes |
| ---: | :--- | :--- | :--- | :--- | :--- |
| 1 | [CNF / LARP](https://gta6pcportstatus.com/projects/cnf-larp/) | `larpcity/larp` | **GONE** (`GH API 451 / Web 404`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (`git.larpcity.xyz` `v1.4-rc.2` / `neo-t15` stays `200`) |
| 2 | [VODKA](https://gta6pcportstatus.com/projects/vodka/) | `skuza-oss/vodka` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | `v0.7.7` (`13,481★`, `vodka-rdna v1.4.2-pre.3` & `tequila v0.3.0`) |
| 3 | [Whiskey](https://gta6pcportstatus.com/projects/whiskey/) | `nerofrizzy/Whiskey` | **GONE** (`HTTP 404`) | Stage 4 · In-Game 3D | Removed Dec 15 (not DMCA; read-only Gitea archive) |
| 4 | [Clancy (clancy-larp)](https://gta6pcportstatus.com/projects/clancy-larp/) | `ka1qux/clancy-larp` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | `v1.9.9` (`465★`, Win/Linux multi-GPU) |
| 5 | [Kelvaroq](https://gta6pcportstatus.com/projects/kelvaroq/) | `stellarr-studio/kelvaroq` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-03-take-two.md` (`kelvaroq.eu` `301` -> `realmoon.ai/en/`) |
| 6 | [LARP-AMD](https://gta6pcportstatus.com/projects/larp-amd/) | `iceboerg00/larp-amd` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (Wave 4; Gitea `amd-4.7.4` archive) |
| 7 | [Gimzzy (GIMZZY LARP)](https://gta6pcportstatus.com/projects/gimzzy/) | `atox07/GimmzyLARP-3.0-out-preload` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | Off-GitHub Gitea `V5-1` (`238.39 MB`) |
| 8 | [MiniXS](https://gta6pcportstatus.com/projects/minixs/) | `Androtim/MiniXS` | **GONE** (`HTTP 404`) | Stage 4 · In-Game 3D | Flipped `404` Dec 15–16 (last `v2.2.1`; `minixs.dev` down) |
| 9 | [JAXE](https://gta6pcportstatus.com/projects/jaxe/) | `git.gtahub.st/MrEikka/jaxe` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | Gitea `v2026.12.18.7` (`29★`, `97.85 MB`) |
| 10 | [VIctory-RX580 (Old Wolf)](https://gta6pcportstatus.com/projects/victory-rx580/) | `bymsec/victory-rx580` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | `v0.3.5` (`335★`, `vodka-legacy v0.8.8` `263★`) |
| 11 | [VIctory-xmem](https://gta6pcportstatus.com/projects/victory-xmem/) | `lobomfz/VIctory-xmem` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (Wave 4; Linux RADV source-only) |
| 12 | [Darner](https://gta6pcportstatus.com/projects/darner/) | `tyr0nsur/Darner` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (Gitea `v2026.12.17.01` `48.78 MB` stays `200`) |
| 13 | [Foxhound](https://gta6pcportstatus.com/projects/foxhound/) | `readmet3xt-lab/foxhound` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (Wave 4; source-only) |
| 14 | [AmericasLauncher (Manager)](https://gta6pcportstatus.com/projects/americas-launcher/) | `isaac-btw/AmericasLauncher` | **NOT A PORT** (`HTTP 200`) | Utility · Multi-Runner Manager | `v3.4.8` (`3,471★`) |
| 15 | [VILauncher (Multi-Runner)](https://gta6pcportstatus.com/projects/vilauncher/) | `dazacode/vilauncher` | **NOT A PORT** (`HTTP 200`) | Utility · Cross-Platform Launcher | `v2.5.1` (`1,140★`) |
| 16 | [Kerosene (Mod Menu)](https://gta6pcportstatus.com/projects/kerosene/) | `ACDevkit/Kerosene` | **NOT A PORT** (`HTTP 200`) | Utility · Story-Mode Trainer | `v0.13.1-alpha` (`750★`) |
| 17 | [XSEmu](https://gta6pcportstatus.com/projects/xsemu/) | `zortos293/XSEmu` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | `v0.7.8` (`1,692★`, `#739`/`#740` catalog pins) |
| 18 | [ReVIctory](https://gta6pcportstatus.com/projects/revictory/) | `ReTerryDavis/ReVIctory` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-15-take-two.md` (Wave 4; Bogdy Gitea `launcher-v2.0.0` `200`) |
| 19 | [Broadside-RT](https://gta6pcportstatus.com/projects/broadside-rt/) | `Kemerd/Broadside-RT` | **LIVE** (`HTTP 200` · *Unmaintained Dec 12*) | Stage 4 · In-Game 3D | Frozen at `rt-test-14` |
| 20 | [Project Whiplash](https://gta6pcportstatus.com/projects/whiplash/) | `vishhhh999/Whiplash-NVIDIA` | **LIVE** (`HTTP 200`) | Stage 4 · In-Game 3D | Dormant Codeberg mirror |
| 21 | [VIctory](https://gta6pcportstatus.com/projects/victory/) | `Marvisak/VIctory` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-6.md` |
| 22 | [VIctory-NVIDIA](https://gta6pcportstatus.com/projects/victory-nvidia/) | `trustno1-coder/VIctory-NVIDIA` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-2.md` |
| 23 | [ScarlettPort](https://gta6pcportstatus.com/projects/scarlettport/) | `ZigZagBoi1/ScarlettPort` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-9.md` |
| 24 | [Veyra (LTT 60FPS Stream)](https://gta6pcportstatus.com/projects/veyra/) | `Likely7/Veyra-NRVideo` | **NOT A PORT** (`HTTP 200`) | Utility · Requires PS5/Xbox | `v2.2.5` (`7,242★`) |
| 25 | [XCL](https://gta6pcportstatus.com/projects/xcl/) | `xcl-dev/xcl` | **DMCA** (`HTTP 451`) | Stage 1 · Groundwork | `2026-12-03-take-two-3.md` |
| 26 | [Belobug](https://gta6pcportstatus.com/projects/belobug/) | `Belobug/VIctory-Belobug-AMD` | **GONE** (`HTTP 404`) | Stage 4 · In-Game 3D | Self-removed Nov 27 |
| 27 | [Project Neptune](https://gta6pcportstatus.com/projects/neptune/) | `nebb31/ProjectNeptuneVI` | **GONE** (`HTTP 404`) | Stage 3 · Menus / Render | — |
| 28 | [victory-fork (hyphennn)](https://gta6pcportstatus.com/projects/victory-fork/) | `fxceless/victory-fork` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01-take-two-8.md` |
| 29 | [AnyXboxX & KLBF Lab](https://gta6pcportstatus.com/projects/anyxboxx/) | `LooperSalty/AnyXboxX` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01` Wave 2 DMCA |
| 30 | [VIctory-macOS](https://gta6pcportstatus.com/projects/#p-victory-macos) | `halfwave50/VIctory-macOS-halfwave50` | **DMCA** (`HTTP 451`) | Stage 4 · In-Game 3D | `2026-12-01` Wave 2 DMCA |
| 31 | [Project Leonida](https://gta6pcportstatus.com/projects/leonida/) | `ItsNotRexed/Leonida` | **DMCA** (`HTTP 404`) | Stage 2 · Boots | `2026-11-24-take-two.md` |
| 32 | [five-star-recomp](https://gta6pcportstatus.com/projects/#p-fivestar) | `ThatRecompDev/five-star-recomp` | **GONE** (`HTTP 404`) | Stage 2 · Boots | — |
| 33 | [CGBJ / cool_fox (MP Clip)](https://gta6pcportstatus.com/projects/#p-cgbj) | `codec-d/cool_fox` | **GONE** (`HTTP 404`) | Stage 3 · Menus / Render | — |
| 34 | [ViceHex (Save Editor)](https://gta6pcportstatus.com/projects/vicehex/) | `spk-c/ViceHex` | **NOT A PORT** (`HTTP 200`) | Utility · Save Converter | `v1.39.0` (+ Save Garage `v1.64.0`) |

---

## Repository Files & Raw Machine-Readable Endpoints

| File | Description | Raw Endpoint |
| :--- | :--- | :--- |
| [`data/sha256-ledger.json`](data/sha256-ledger.json) | `414` official/community-pinned + `20` malware blocklist (`434` total) SHA-256 digests + `2` `.github` decoys + Xbox `1.0.2.1` BLAKE3 | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/sha256-ledger.json) |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | Standard `sha256sum`-compatible text ledger of all `414` verified official & community-pinned digests | [Raw Text](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/SHA256SUMS.txt) |
| [`data/projects-status.json`](data/projects-status.json) | All `34` tracked projects (`8` live ports, `5` live tools, `14` DMCA, `7` offline), Wave 4 HTTP/DMCA states & canonical backlinks | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/projects-status.json) |
| [`data/exit-codes.json`](data/exit-codes.json) | All `20` crash/exit-code diagnostics (`-529697949`, `0x80000003` Frame 0, `crashes.log` offsets & PowerShell commands) | [Raw JSON](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/data/exit-codes.json) |
| [`feed.xml`](feed.xml) | Valid RSS 2.0 feed (all 23 changelog milestones + 4 news dispatches) | [Raw RSS 2.0](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/feed.xml) |
| [`scripts/verify_hash.py`](scripts/verify_hash.py) | Zero-dependency Python 3 offline file & hash verifier CLI (`--stats`, `--json`) | [Raw Script](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/scripts/verify_hash.py) |
| [`LICENSE`](LICENSE) | MIT License (open JSON/XML metadata & verification script) | [Raw License](https://raw.githubusercontent.com/czdtech/gta6-pc-port-checksums/main/LICENSE) |

### Latest Investigative Dispatches
- **2026-12-13** — [GTA 6 PC Port FPS Benchmarks: GTX 1060 Up to RTX 5090](https://gta6pcportstatus.com/news/gta-6-pc-port-fps-benchmarks/) *(Benchmarks)*
- **2026-12-09** — [GTA 6 PC Port Repos Move Off GitHub After DMCA Sweeps](https://gta6pcportstatus.com/news/gta-6-pc-port-off-github-shift/) *(Ecosystem)*
- **2026-12-09** — [GTA 6 PC Port Malware Wave: Cloned GitHub Repos & Traps](https://gta6pcportstatus.com/news/gta-6-pc-port-github-malware-traps/) *(Security)*
- **2026-12-07** — [GTA 6 PC Port AI Race: Claude Limits & Coding Reality](https://gta6pcportstatus.com/news/gta-6-pc-port-claude-ai-coding/) *(Engineering)*

---

## Legal & Non-Affiliation Disclaimer

This repository publishes **only** public-record cryptographic SHA-256 checksums, HTTP/DMCA status telemetry, technical exit-code diagnostics, and RSS metadata mirrored from [https://gta6pcportstatus.com/](https://gta6pcportstatus.com/). It contains **0 game files, 0 copyrighted Rockstar Games or Take-Two Interactive assets, 0 compiled binaries, 0 binary mirrors, and 0 repacks or torrent links**. All trademarks belong to their respective owners. Licensed under the [MIT License](LICENSE).
