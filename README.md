<!--
  ████████╗ ██████╗███████╗  ██╗  ██╗ █████╗  ██████╗██╗  ██╗ ██████╗ ██╗   ██╗███████╗███████╗████████╗
  ╚══██╔══╝██╔════╝██╔════╝  ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔═══██╗██║   ██║██╔════╝██╔════╝╚══██╔══╝
     ██║   ██║     ███████╗  ███████║███████║██║     █████╔╝ ██║   ██║██║   ██║█████╗  ███████╗   ██║
     ██║   ██║     ╚════██║  ██╔══██║██╔══██║██║     ██╔═██╗ ██║▄▄ ██║██║   ██║██╔══╝  ╚════██║   ██║
     ██║   ╚██████╗███████║  ██║  ██║██║  ██║╚██████╗██║  ██╗╚██████╔╝╚██████╔╝███████╗███████║   ██║
     ╚═╝    ╚═════╝╚══════╝  ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚══▀▀═╝  ╚═════╝ ╚══════╝╚══════╝   ╚═╝

  Every animated banner below is a hand-built SVG in .github/readme/ — no GIFs, no external
  image hosts. They animate natively on GitHub. Rebuild with `python3 .github/readme/generate.py`.
  This is a participant's personal archive of an authorized, educational CTF. It documents the
  METHOD for every solved challenge and intentionally redacts the literal flag values.
  Not affiliated with or endorsed by Tata Consultancy Services.
-->

<div align="center">

<img src=".github/readme/hero.svg" width="100%" alt="TCS HackQuest Season 11 — capture-the-flag dossier" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2200&pause=700&color=00FF9C&center=true&vCenter=true&width=780&lines=11+challenges+solved+%E2%80%94+2600+points;recon+%E2%86%92+reverse+%E2%86%92+decrypt+%E2%86%92+capture;JWT+confusion.+IP-frag+covert+channels.+ClickFix.;manual+analysis+only+%E2%80%94+no+automated+scanners" alt="11 challenges solved — 2600 points" />

<br/><br/>

<img src="https://img.shields.io/badge/EVENT-TCS%20HackQuest%20S11-7c5cff?style=for-the-badge&labelColor=05070a" alt="Event" />
<img src="https://img.shields.io/badge/SOLVED-11%20challenges-00ff9c?style=for-the-badge&labelColor=05070a" alt="11 solved" />
<img src="https://img.shields.io/badge/SCORE-2600%20pts-00a9e0?style=for-the-badge&labelColor=05070a" alt="2600 points" />
<img src="https://img.shields.io/badge/FLAGS-redacted%20for%20solvers-ff3b4e?style=for-the-badge&labelColor=05070a" alt="Flags redacted" />

<br/>

<img src="https://skillicons.dev/icons?i=powershell,python,bash,linux,wireshark&theme=dark" alt="PowerShell · Python · Bash · Linux · Wireshark" />

</div>

<br/>

<!-- ═══════════════════════════════════════════════════════════════ SCORECARD -->
<img src=".github/readme/scorecard.svg" width="100%" alt="Contest scorecard — Arman Ahemad Khan · CT ID DT20256978740 · Silicon University, Bhubaneswar · 11 solved · 2600 pts" />

<br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

<div align="center">

### `// ./brief --what-is-this`

</div>

This repository is the **operator's working directory** from **TCS HackQuest Season 11 — Round 1** (**05 December 2026**). It preserves the challenge downloads, forensic evidence bundles, HTTP/asset reconnaissance dumps, and the **custom PowerShell / Python solve scripts** used to recover each flag. The write-ups below mirror the report submitted to the contest portal.

> [!IMPORTANT]
> Archive of an **authorized, educational CTF**. Everything was solved through **manual, targeted analysis and offline work on downloaded artifacts — no automated vulnerability scanners or brute-force tooling**. These are *write-ups*: each case documents the method so a future reader can learn it. **Literal flag values are redacted** (`HQ11{•••}`). The ClickFix malware sample (Case 02) has had its final execution **cut on purpose** and is safe to read, not to run.

<br/>

<!-- ═══════════════════════════════════════════════════════════════ CASE DOSSIER -->
<div align="center">

## `cat ./cases/*`  —  THE DOSSIER

<sub>eleven captured · 2600 points · in report order</sub>

</div>

<img src=".github/readme/case-01.svg" width="100%" alt="Case 01 — Identity Leak (Crypto · PKI · 100 pts)" />

A nested zip held a **PEM X.509 certificate and its EC P-256 private key** (`cert_3d6DFE15f9.pem`, `key_3d6DFE15f9.pem`), self-signed for `CN=auth.hackquest.local`. Dumping the full certificate (`openssl x509 -text` / `certutil -dump`) surfaced a non-standard **Netscape Comment extension** (OID `2.16.840.1.113730.1.13`) holding a Base64 blob — decode it and out falls the flag.

```bash
openssl x509 -in cert_3d6DFE15f9.pem -noout -text | grep -A2 "Netscape Comment"
# base64 -d  ->  HQ11{•••}
openssl rsa -in key_3d6DFE15f9.pem -noout -modulus | openssl md5   # confirms the key matches the cert
```

> **Finding.** Sensitive data was embedded in a certificate extension that is trusted and shared without review. The private key shipped alongside the certificate is a second leak — anyone holding it can impersonate `auth.hackquest.local`.

<br/>

<img src=".github/readme/case-02.svg" width="100%" alt="Case 02 — Click Bait (Malware · ClickFix · 100 pts)" />

A mirrored phishing page: a fake Cloudflare *"Verify you are human"* checkbox writes a hidden **PowerShell stager** to the clipboard and tells the victim to press **Win+R → Ctrl+V → Enter** — the **ClickFix** technique, where the victim runs the malware themselves. The captured `Verification_Tool.ps1` shows a fake *"Installing Root Certificates"* bar, then XOR-decrypts `$encData` (`b7_x`) and pipes it to `IEX`. The XOR key is **split across two sources**:

```text
$s6f = "ZGFlNQ=="   ->  base64  ->  "dae5"   (in the .ps1)
/* x-content-hash: ZjEyMA== */  ->  "f120"   (mirrored style.css)
XOR key = "dae5f120"
```

Solve script [`decrypt.ps1`](02_Click_Bait/DT20256978740_Click_Bait-39BecEB79A/click_bait_39BecEB79A/decrypt.ps1) rebuilds the key and XOR-decodes the blob to **print** the payload (and the flag) — `IEX` replaced with output only.

> **Finding.** Splitting the key between payload and C2 resource was meant to defeat offline analysis; because the mirrored site still carried the second half, the payload was fully recovered without ever contacting the attacker. **Never paste a command a web page tells you to run.**

<br/>

<img src=".github/readme/case-03.svg" width="100%" alt="Case 03 — Spin Your Luck (Web · Broken Access Control · 100 pts)" />

A prize wheel that **never lets you win**. DevTools showed clicking **SPIN fires no request** — the outcome is decided client-side in `wheel.js`: `WHEEL_CONFIG.jackpotEnabled: false` filters the grand-jackpot wedge out of the reachable pool and `nearMissProbability: 0.5` scripts half the spins into a near-miss. But the flag is issued **server-side** by `claimJackpotFlag()`, which `POST`s to `/api/spins` then `/api/claim-jackpot` with `{ segmentId: "GRAND_JACKPOT" }`.

```text
POST /api/spins                             -> { spinId }
POST /api/claim-jackpot {spinId, GRAND_JACKPOT} -> { success:true, flag:"HQ11{•••}" }
```

Replaying those two requests from the browser console bypassed the rigged client entirely.

> **Finding.** The win condition lived only in the client; the server trusted any request naming the jackpot segment. Classic **broken access control / client-side trust** — the server should validate a genuine server-generated winning spin.

<br/>

<img src=".github/readme/case-04.svg" width="100%" alt="Case 04 — Birth of an Admin (Web · JSON-RPC · 300 pts)" />

A guest account and an admin-only `/secrets` page. The chain:

1. Every API response carried `Link: </_discovery>; rel="service-desc"` — a hidden discovery doc.
2. `/_discovery` was behind a CAPTCHA that **leaked the puzzle in cleartext** inside its `imageRaw` SVG `<text>` (e.g. `0xA9 XOR 0x70`) — solved programmatically, `POST`ed to `/_discovery/captcha/verify` for an `X-Discovery-Token`.
3. The token revealed a **JSON-RPC 2.0** interface at `/api/rpc` plus `system.listAllMethods`.
4. Two methods were misconfigured: `admin.getUserDetails` (category *admin* but `requiresAdmin: false`) and `debug.getSessionToken`.
5. `admin.getUserDetails {userId:1}` returned the admin's `apiKey` → `debug.getSessionToken` minted a valid **admin session token** → set as cookie → `/secrets` unlocked.

> **Finding.** A privileged RPC method shipped with its admin check disabled, and a debug method would mint a session token from any API key. Two authorization gaps chained into full account takeover. *(Flag was dynamically generated per solve.)*

<br/>

<img src=".github/readme/case-05.svg" width="100%" alt="Case 05 — Murphy's Echoes (Network · Forensics · 300 pts)" />

A 557-packet capture, mostly a **decoy flood** of DNS queries to `*.tesseract.relay`. The real channel: 63 ICMP echo-requests from `10.8.0.7` carrying an innocent `TESSERACT-RELAY-7 LINK KEEPALIVE` payload — so content inspection saw nothing. The trick is in the **IP header**: the More-Fragments flag is set and the **fragment-offset field holds printable ASCII** (impossible for a genuine 60-byte packet).

```text
extract ip.frag_offset per packet  ->  scrambled characters
re-order by ip.id (identification)  ->  ...HQ11{•••}...
```

[`decode.ps1`](03_Murphy's_Echoes/DT20256978740_Murphys_Echoes-84d4805E39/decode.ps1) drives `tshark` to do exactly this.

> **Finding.** Exfiltration via an **IP-fragmentation covert channel** — data in header fields (fragment offset + MF flag), ordering carried in the IP ID. Content-only firewalls miss it; detection means flagging fragmented ICMP keepalives and anomalous offsets on non-fragmentable packets.

<br/>

<img src=".github/readme/case-06.svg" width="100%" alt="Case 06 — The Forgotten Agent (DFIR · AI-Security · Threat Modeling · 500 pts)" />

> **GHOST//TRACE — Case 002.** The 500-point flagship. A developer workstation was compromised through a browser social-engineering attack; the engineer had access to an internal **AI agent deployment platform**. Reconstruct the whole chain and name the exact secret that walked out. The flag concatenates four correlated values:

```text
HQ11{<initial_pid>:<agent_id>:<trust_boundary>:<secret_value>}     (all values redacted here)
```

| Step | What the evidence shows | Evidence |
|---|---|---|
| **1 · Endpoint** | Chrome opened a trojanized `msupdate_check.msi`; a hidden, unsigned PowerShell (`-EncodedCommand`, Base64/UTF-16LE) was launched by `chrome.exe` → the **initial malicious PID**; child process is the 2nd-stage implant | `01_endpoint/` process, browser, prefetch |
| **2 · Network** | DNS maps the C2 host to its IP; proxy/NetFlow show the workstation pulling the MSI and later a `/collect?id=…` beacon | `02_network/` dns, squid, netflow |
| **3 · Identity → AI platform** | A deprecated **static `LEGACY_GW_TOKEN`** from the recovered `.env` is reused from the external IP; token-audit flags an external-source anomaly; the legacy gateway accepts a `POST /agents/<AG>/run` → the **abused agent** | `01_endpoint/.env`, `05_identity/token_audit`, `02_network/gateway` |
| **4 · Trust boundary** | The run executes as a **shared tool-worker identity** and invokes `secret_fetch` against `vault.corp.internal`; tool-call records label the crossing **TB-2** (tool-workers → Vault) | `03_ai_platform/`, `04_threat_model/legend` |
| **5 · Vault** | The vault audit shows a successful read under `policy-tb2-secrets` for the production **model-signing-key** — the final secret component | `05_identity/vault_audit.log` |

<details>
<summary><b>🔗 the reconstructed kill-chain</b></summary>
<br/>

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#05070a','primaryColor':'#0a0e13','primaryTextColor':'#9fb4c7','primaryBorderColor':'#ff3b4e','lineColor':'#00ff9c','clusterBkg':'#0a0e13','clusterBorder':'#16222e','fontFamily':'JetBrains Mono, monospace'}}}%%
flowchart LR
    A["browser lure<br/>trojanized .msi"] --> B["endpoint<br/>hidden PowerShell · PID"]
    B --> C["2nd-stage implant<br/>recovered .env"]
    C --> D["reused legacy<br/>gateway token"]
    D --> E["abused agent<br/>AG-run"]
    E --> F["shared tool-worker<br/>crosses TB-2"]
    F --> G["Vault read<br/>model-signing-key"]
    G --> H["HQ11 pid:agent:TB:secret"]
```

</details>

> **Finding.** A trojanized MSI ran hidden PowerShell; an external actor reused a **deprecated legacy gateway token** to invoke the agent, which used its **shared tool-worker identity** to cross **TB-2** and read the production model-signing-key from Vault. Lessons: kill static legacy tokens, scope agent/tool-worker identities per-boundary, and alert on external-origin service-account use.

<br/>

<img src=".github/readme/case-07.svg" width="100%" alt="Case 07 — Cipher Spice (Reversing · Crypto · 300 pts)" />

A 64-bit **ELF x86-64** (`cipherspice_bDEdCAE890`), *not stripped*. Disassembly (`objdump -d` / Ghidra) exposed the transform `spice_cipher()`: for each byte, `rol8((b XOR 0xB8) & 0xFF, 3)` — XOR with `0xB8`, then rotate left 3 bits — compared against a hard-coded 38-byte `TARGET_BYTES`.

```python
# keyless + reversible → invert offline, no execution needed
plain = bytes(((b >> 3 | b << 5) & 0xFF) ^ 0xB8 for b in TARGET_BYTES)   # ror8 then XOR 0xB8
```

> **Finding.** A reversible, keyless byte transform with the expected output baked into the binary — fully recoverable by **static reverse engineering** without ever running the executable.

<br/>

<img src=".github/readme/case-08.svg" width="100%" alt="Case 08 — Dr. Doome's Vault (Web · JWT · Broken Access Control · 300 pts)" />

The public API issued a guest JWT (**RS256**, `kid=countdown-1`) and published its RSA key via JWKS; `/api/Vault.txt` returned **`423 Locked`** behind a countdown to 17 Dec 2026. Two bugs chained:

1. **RS256 → HS256 algorithm confusion.** Rebuild the RSA public key from the JWKS `n`/`e`, then forge `{"alg":"HS256"}` `role=admin` **signing with the public-key PEM as the HMAC secret**. The server verifies RS256 with that key, so it also accepts it as the HS256 secret → `200 OK`.
2. **Broken access control.** The forged admin token still saw `content=null` and `423` — but enumerating the **PostgREST** OpenAPI root revealed an undocumented `/scheduled_files`. `GET /rest/v1/scheduled_files?select=*` returned the same record with the **`content` column fully populated**: the time-lock was enforced only on the file-serving endpoint, not the underlying table.

> **Finding.** JWT algorithm-confusion gave admin; a parallel data path ignored the countdown that gated the public endpoint. The animated terminal below replays this exact session. *(Flag was dynamically generated per solve.)*

<br/>

<img src=".github/readme/case-09.svg" width="100%" alt="Case 09 — Ink Doesn't Lie (Crypto · Known-Plaintext · 400 pts)" />

A production cache dump of `KEY`/`VALUE` **sealed records** (`seal:v1:…`) plus keyring entries. A `keyring:seal` entry *claimed* XOR with a `key_hex` that was **truncated/forged** — a decoy. The real crack is a **known-plaintext attack**: every sealed session blob begins with the same 48-byte ciphertext prefix, and that prefix decrypts to the standard JWT header `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9` → XOR recovers the **26-byte repeating key**.

```text
key = ciphertext_prefix XOR known_JWT_header        (26-byte repeating XOR key)
decrypt every seal:v1: value → JWTs + keyring:jwt-hs256 (the real HS256 secret, base64url k)
verify each JWT with HMAC-SHA256 → 41 genuine, 4 forged (decoy "HQ!!{…}" secrets)
```

Only one **genuine** session belonged to the vault service (`sub=svc-vault`) — its payload held the real flag.

> **Finding.** The attacker planted four forged vault sessions with invalid signatures and fake `HQ!!{…}` secrets. **Verifying each JWT signature** against the recovered key separated the one authentic session from the forgeries — the signature doesn't lie.

<br/>

<img src=".github/readme/case-10.svg" width="100%" alt="Case 10 — Blank Signature (Web · JWT · 100 pts)" />

Theme: *"every door opens for a pass, nobody's questioned one in years."* Credentials were leaked to the browser console (`cyberpunk` / `edgerunners`); login set a **HS256 JWT** `{role:"user"}` with a 60-second expiry. The name says it all — the server accepts the **`none` algorithm**:

```text
header  {"alg":"none","typ":"JWT"}
payload {"role":"admin","exp":<far future>}
token   <header>.<payload>.          ← trailing dot, empty signature
```

Swapping the cookie for that unsigned token granted admin and revealed the flag.

> **Finding.** JWT verification accepted `alg:none`, so the signature check could be skipped entirely — any user could mint an admin token. Fix: reject `none`, pin the expected algorithm, verify server-side.

<br/>

<img src=".github/readme/case-11.svg" width="100%" alt="Case 11 — Secret Kickoff (Crypto · Cipher · 100 pts)" />

An `.mbox` thread between two students agreeing to use *"the custom cipher we developed on the last bench."* The message held **26 decimal numbers** plus a hint to *"give them the breadth of the alphabet."* Each decimal is a clean `k/26` fraction (`0.038 = 1/26`, `1.000 = 26/26`) → map to alphabet positions `A–Z`, then peel a **Caesar shift**:

```text
0.038, 0.077, … ×26 → letters → brute-force 26 shifts → shift 19 → BRIGHTROSECONIFEROUSHOLLOW
```

Entering *"Bright Rose Coniferous Hollow"* as the location returned the flag.

> **Finding.** A simple reversible scheme (`k/26` → letter, then Caesar +19). Decoding the numeric sequence and testing all 26 shifts fully recovers the plaintext.

<br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

<!-- ═══════════════════════════════════════════════════════════════ SIGNATURE TERMINAL -->
<div align="center">

## `./doome_vault.py`  —  A CAPTURE, LIVE

Case 08 end to end: forge an HS256 token with the RSA public key, then slip past the time-lock via `/scheduled_files`.

</div>

<div align="center">
  <img src=".github/readme/terminal.svg" width="100%" alt="Animated exploit terminal: RS256 to HS256 JWT confusion, forged admin token, PostgREST enumeration, scheduled_files broken access control, and a redacted FLAG CAPTURED line" />
</div>

<br/>

<!-- ═══════════════════════════════════════════════════════════════ SCOREBOARD -->
<img src=".github/readme/scoreboard.svg" width="100%" alt="Points by discipline: Web/JWT/API 800, Crypto 600, DFIR/AI-Security 500, Reversing 300, Network Forensics 300, Malware Analysis 100" />

<br/>

<!-- ═══════════════════════════════════════════════════════════════ ARSENAL -->
<img src=".github/readme/arsenal.svg" width="100%" alt="The arsenal: OpenSSL/certutil, objdump/Ghidra, Wireshark/tshark, JWT forging, known-plaintext XOR, DevTools, HMAC-SHA256, Python/PowerShell" />

<br/>

<!-- ═══════════════════════════════════════════════════════════════ LEDGER -->
<div align="center">

## `// ./ledger --all`

</div>

| # | Challenge | Category | Pts | Where it lives in this repo |
|:--:|---|---|:--:|---|
| 01 | Identity Leak | Crypto · PKI | 100 | `01_Identity_Leak/` |
| 02 | Click Bait | Malware · ClickFix | 100 | `02_Click_Bait/` |
| 03 | Spin Your Luck | Web · Broken-AC | 100 | live target *(console replay)* |
| 04 | Birth of an Admin | Web · JSON-RPC | 300 | live target — `check2.ps1` *(captcha→RPC chain)* |
| 05 | Murphy's Echoes | Network Forensics | 300 | `03_Murphy's_Echoes/` |
| 06 | The Forgotten Agent | DFIR · AI-Sec · ★ | 500 | `04_The_Forgotten_Agent/` |
| 07 | Cipher Spice | Reversing · Crypto | 300 | `CIPHER_SPICE/` |
| 08 | Dr. Doome's Vault | Web · JWT · Broken-AC | 300 | live target — `check3/4/5.ps1`, `doome-*`, `inspect-doome.py` |
| 09 | Ink Doesn't Lie | Crypto · Known-PT | 400 | `DT..._Ink_Does_not_Lie/` |
| 10 | Blank Signature | Web · JWT | 100 | live target *(cookie forge)* |
| 11 | Secret Kickoff | Crypto · Cipher | 100 | `SECRET_KICKOFF/` |
| | **Total** | | **2600** | **11 / 11 submitted & accepted** |

> [!NOTE]
> **Live-target challenges** (`challenge.tcshackquest.com`, `doome…`) were solved against servers that were **only up during the event**. What remains here is the method plus captured responses (`*.html`, `*.json`, `rest_root.json`, `admin-dashboard.html`, …) and the recon scripts.

<details>
<summary><b>🛰️ live-recon toolkit at the repo root</b></summary>
<br/>

- **`check2.ps1`** — the full *Birth of an Admin* chain: SVG-CAPTCHA solver → `X-Discovery-Token` → JSON-RPC `admin.getUserDetails` → `debug.getSessionToken` → `/secrets`.
- **`check.ps1`, `check6.ps1`** — geo-gating probes: `PlayStation 5` User-Agent + a fan of country headers (`X-AppEngine-Country`, `X-Geo-Country`, `X-Forwarded-For`, …) for **NZ / KI**.
- **`check3.ps1`, `check4.ps1`, `check5.ps1`, `inspect-doome.py`** — *Dr. Doome's Vault* recon: `/api/public-token`, `/api/Vault.txt`, `/rest/v1/releases`, PNG metadata chunks (`tEXt`/`iTXt`/`zTXt`) in `throne-bg.png`.

</details>

<details>
<summary><b>🗂️ repository map</b></summary>
<br/>

```text
TCS-HackQuest-S11/
├── 01_Identity_Leak/        leaked X.509 cert + EC private key           (solved)
├── 02_Click_Bait/           ClickFix PowerShell stager + decrypt.ps1     (solved)
├── 03_Murphy's_Echoes/      PCAP + decode.ps1 — IP-frag covert channel   (solved)
├── 04_The_Forgotten_Agent/  GHOST//TRACE 500-pt DFIR/AI-sec, 5 evidence dirs (solved)
├── CIPHER_SPICE/            ELF x86-64 crackme — rol8/XOR transform       (solved)
├── DT..._Ink_Does_not_Lie/  sealed-secrets cache — known-plaintext XOR    (solved)
├── SECRET_KICKOFF/          custom-cipher mbox — k/26 + Caesar            (solved)
├── NoneShallPass/           JWT + ICO-LSB  —  attempted, not solved
├── BUILT_DIFFERENT/         JPEG stego     —  attempted, not solved
├── check*.ps1               live recon: captcha/RPC, geo-gate, Doome API
├── doome-*, *.html, *.json  captured web surface from live targets
└── .github/readme/          the animated SVGs + generate.py
```

</details>

<br/>

<!-- ═══════════════════════════════════════════════════════════════ ATTEMPTS -->
<div align="center">

## `// ./attempts --unsolved`

</div>

Challenges opened but not finished inside the window — kept honest, and as next targets:

| Challenge | Pts | Status |
|---|:--:|---|
| None Shall Pass | 500 | attempted — JWT + ICO-LSB recon in `NoneShallPass/` (`full_attack.py`, `inspect-icon-lsb.py`) |
| Open Source Secrets | 400 | attempted |
| Grand-Theft-TukTuk | 200 | attempted |
| Built Different | 100 | attempted — JPEG stego triage in `BUILT_DIFFERENT/` |

<br/>

<!-- ═══════════════════════════════════════════════════════════════ RUN -->
<div align="center">

## `// ./run --how`

</div>

The archive is scripts and evidence, not a single app. Pick the tool each case needs:

```bash
# PowerShell solves (Click Bait, Murphy's Echoes, live recon)
pwsh ./02_Click_Bait/.../decrypt.ps1          # prints the decoded payload, never runs it
pwsh "./03_Murphy's_Echoes/.../decode.ps1"    # needs tshark on PATH

# Native reversing (Cipher Spice)
file   ./CIPHER_SPICE/.../cipherspice_*        # ELF 64-bit, not stripped
objdump -d ./CIPHER_SPICE/.../cipherspice_*    # or Ghidra / radare2

# Crypto / PKI (Identity Leak, Ink Doesn't Lie)
openssl x509 -in ./01_Identity_Leak/.../cert_*.pem -noout -text

# Rebuild every animated banner in this README
python3 ./.github/readme/generate.py
```

<br/>

<!-- ═══════════════════════════════════════════════════════════════ CREDITS -->
<div align="center">

<img src=".github/readme/credits.svg" width="100%" alt="ACCESS GRANTED — 11/11 flags accepted · 2600 pts" />

<br/><br/>

<sub><b>Disclaimer.</b> This is a participant's personal archive from <b>TCS HackQuest Season 11</b>, an authorized, educational capture-the-flag competition, kept as a learning reference and record of participation. It is <b>not affiliated with, sponsored by, or endorsed by Tata Consultancy Services</b>; all names and marks belong to their owners. Techniques are documented for <b>defensive and educational</b> purposes only; the ClickFix sample is <b>defanged</b> and no live flag values are published.</sub>

<br/>

<sub>operator · <b>Arman Ahemad Khan</b> · <a href="https://github.com/arman080325">@arman080325</a> · Silicon University, Bhubaneswar &nbsp;·&nbsp; if a write-up here taught you something, a ⭐ keeps the terminal warm.</sub>

<br/><br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

</div>
