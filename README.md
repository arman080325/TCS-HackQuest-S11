<!--
  ████████╗ ██████╗███████╗  ██╗  ██╗ █████╗  ██████╗██╗  ██╗ ██████╗ ██╗   ██╗███████╗███████╗████████╗
  ╚══██╔══╝██╔════╝██╔════╝  ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔═══██╗██║   ██║██╔════╝██╔════╝╚══██╔══╝
     ██║   ██║     ███████╗  ███████║███████║██║     █████╔╝ ██║   ██║██║   ██║█████╗  ███████╗   ██║
     ██║   ██║     ╚════██║  ██╔══██║██╔══██║██║     ██╔═██╗ ██║▄▄ ██║██║   ██║██╔══╝  ╚════██║   ██║
     ██║   ╚██████╗███████║  ██║  ██║██║  ██║╚██████╗██║  ██╗╚██████╔╝╚██████╔╝███████╗███████║   ██║
     ╚═╝    ╚═════╝╚══════╝  ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚══▀▀═╝  ╚═════╝ ╚══════╝╚══════╝   ╚═╝

  Projection-booth notes: every animated banner below is a hand-built SVG in .github/readme/ —
  no GIFs, no external image hosts. They animate natively on GitHub. Rebuild them with
  `python3 .github/readme/generate.py`. This is a personal CTF archive for an authorized,
  educational competition. It ships the METHOD, never a live flag value.
-->

<div align="center">

<img src=".github/readme/hero.svg" width="100%" alt="TCS HackQuest Season 11 — capture-the-flag dossier" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=18&duration=2200&pause=700&color=00FF9C&center=true&vCenter=true&width=760&lines=recon+%E2%86%92+analyze+%E2%86%92+decrypt+%E2%86%92+capture;9+case+files.+9+flags.+every+method+documented.;ClickFix.+JWT+confusion.+IP-fragment+covert+channels.;%24+whoami+%E2%86%92+operator%3A+arman080325" alt="recon → analyze → decrypt → capture" />

<br/><br/>

<img src="https://img.shields.io/badge/EVENT-TCS%20HackQuest%20S11-00ff9c?style=for-the-badge&labelColor=05070a" alt="Event" />
<img src="https://img.shields.io/badge/CASES-9%20captured-22d3ee?style=for-the-badge&labelColor=05070a" alt="9 cases" />
<img src="https://img.shields.io/badge/FLAG%20FORMAT-HQ11%7B...%7D-ffb000?style=for-the-badge&labelColor=05070a" alt="Flag format HQ11{...}" />
<img src="https://img.shields.io/badge/FLAGS-redacted%20for%20solvers-ff3b4e?style=for-the-badge&labelColor=05070a" alt="Flags redacted" />

<br/>

<img src="https://skillicons.dev/icons?i=powershell,python,bash,linux,wireshark&theme=dark" alt="PowerShell · Python · Bash · Linux · Wireshark" />

</div>

<br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

<div align="center">

### `// ./brief --what-is-this`

</div>

This repository is the **operator's working directory** from **TCS HackQuest Season 11** — a capture-the-flag competition held **December 5, 2026**. It preserves the challenge downloads, the forensic evidence bundles, the HTTP/asset reconnaissance dumps, and — most importantly — the **custom PowerShell and Python solve scripts** used to recover each flag.

> [!IMPORTANT]
> This is an archive of an **authorized, educational CTF**. Every script here is a *write-up* of how a challenge was solved, kept for reference and proof of participation. **No live flag values are published** — the folders ship the method, so a future reader can follow the reasoning and capture the flag themselves. The malware sample in Case 02 has had its final execution **cut on purpose** (see its analyst note); it is safe to read, not to run.

<br/>

<!-- ═══════════════════════════════════════════════════════════════ CASE DOSSIER -->
<div align="center">

## `cat ./cases/*`  —  THE DOSSIER

<sub>nine case files</sub>

</div>

<a href="#c01"><img src=".github/readme/case-01.svg" width="100%" alt="Case 01 — Identity Leak (Crypto · PKI)" /></a>
<a id="c01"></a>

**Leaked X.509 material.** The archive holds a certificate and its matching private key — `cert_3d6DFE15f9.pem` and `key_3d6DFE15f9.pem`. The whole point of the case: a private key that should never leave the server is sitting in the open, so whatever it protected can now be impersonated or decrypted.

```bash
openssl x509 -in cert_3d6DFE15f9.pem -noout -subject -issuer -dates
openssl rsa  -in key_3d6DFE15f9.pem  -noout -modulus | openssl md5   # must match the cert's modulus
```

<br/>

<a href="#c02"><img src=".github/readme/case-02.svg" width="100%" alt="Case 02 — Click Bait (Malware · ClickFix)" /></a>
<a id="c02"></a>

**A ClickFix lure, defanged.** A fake Cloudflare "verify you are human" page silently copies a one-line PowerShell stager to the clipboard; the victim pastes it into **Win+R** and runs the attacker's work by hand. The captured payload, `Verification_Tool.ps1`, encrypts its real command with a **XOR key split across two Base64 fragments** — one hidden in the `.ps1`, one in the `style.css`.

```text
ZGFlNQ==  ->  "dae5"   (from the .ps1)
ZjEyMA==  ->  "f120"   (from style.css)
XOR key  =  "dae5f120"
```

Solve script [`decrypt.ps1`](02_Click_Bait/DT20256978740_Click_Bait-39BecEB79A/click_bait_39BecEB79A/decrypt.ps1) rebuilds the key and XOR-decodes the blob to **print** the payload — it never executes it.

> [!WARNING]
> ClickFix campaigns are active in the real world. **Never paste a command a web page tells you to run.** You won't always get a warning.

<br/>

<a href="#c03"><img src=".github/readme/case-03.svg" width="100%" alt="Case 03 — Murphy's Echoes (Network · Forensics)" /></a>
<a id="c03"></a>

**A covert channel in IP fragmentation.** Hidden data is smuggled in the **fragment-offset field** of fragmented IP packets (`ip.flags.mf == 1`). Sort the fragments by `ip.id`, divide each offset by 8, and the bytes spell out ASCII. [`decode.ps1`](03_Murphy's_Echoes/DT20256978740_Murphys_Echoes-84d4805E39/decode.ps1) drives `tshark` to do exactly that:

```powershell
tshark -r Murphys_Echoes_84d4805E39.pcap -Y "ip.flags.mf==1" -T fields -e ip.id -e ip.frag_offset
# → sort by ip.id → char(offset / 8) → the hidden message
```

<br/>

<a href="#c04"><img src=".github/readme/case-04.svg" width="100%" alt="Case 04 — The Forgotten Agent (DFIR · AI-Security · Threat Modeling · 500 pts)" /></a>
<a id="c04"></a>

> **GHOST//TRACE — Case 002.** The 500-point flagship. A developer workstation was compromised through a browser social-engineering attack; the engineer had access to an internal **AI agent deployment platform**. The task is to reconstruct the whole chain — endpoint → network → AI platform → identity — and name the exact secret that walked out.

The evidence is split across five disciplines:

| Folder | Collected from |
|---|---|
| `01_endpoint/` | Maya's workstation — process events, browser history, PowerShell history, recovered `.env` |
| `02_network/` | DNS logs, Squid proxy, gateway access, NetFlow |
| `03_ai_platform/` | agent run history, tool-call records, model-gateway traces, deployment manifests |
| `04_threat_model/` | the security team's trust-boundary legend (`TB-0 … TB-n`) |
| `05_identity/` | vault audit + token audit |

**Flag format** ties the whole narrative together:

```text
HQ11{<initial_pid>:<agent_id>:<trust_boundary>:<secret_value>}
       └ malicious PID   └ abused agent  └ crossed TB   └ secret accessed
```

<details>
<summary><b>🔗 the kill-chain the evidence reconstructs</b></summary>
<br/>

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#05070a','primaryColor':'#0a0e13','primaryTextColor':'#9fb4c7','primaryBorderColor':'#ff3b4e','lineColor':'#00ff9c','clusterBkg':'#0a0e13','clusterBorder':'#16222e','fontFamily':'JetBrains Mono, monospace'}}}%%
flowchart LR
    A["browser lure<br/>ClickFix"] --> B["endpoint<br/>malicious process · PID"]
    B --> C["stolen creds<br/>recovered .env"]
    C --> D["AI gateway<br/>TB-0 to TB-1"]
    D --> E["abused agent<br/>AG-0x"]
    E --> F["vault access<br/>secret exfiltrated"]
    F --> G["HQ11 pid:agent:TB:secret"]
```

</details>

<br/>

<a href="#c05"><img src=".github/readme/case-05.svg" width="100%" alt="Case 05 — Built Different (Forensics · Stego)" /></a>
<a id="c05"></a>

**Image steganography.** A single JPEG (`a2559679C5.jpg`, 1024×1454, with an Exif/TIFF segment) hides the payload. First moves: read the metadata, then carve for appended or embedded data.

```bash
exiftool a2559679C5.jpg            # Exif / TIFF direntries
binwalk -e a2559679C5.jpg          # appended archives / trailing bytes
strings -n 8 a2559679C5.jpg | grep -i hq11
```

<br/>

<a href="#c06"><img src=".github/readme/case-06.svg" width="100%" alt="Case 06 — Cipher Spice (Reversing · Crypto)" /></a>
<a id="c06"></a>

**A native binary that guards a secret.** `cipherspice_bDEdCAE890` is an **ELF 64-bit x86-64** executable (dynamically linked, *not stripped* — symbols intact, so the logic is readable). The job is to reverse the check routine and recover the key it validates against.

```bash
file cipherspice_bDEdCAE890        # ELF 64-bit LSB pie, not stripped
strings -n 6 cipherspice_bDEdCAE890
objdump -d cipherspice_bDEdCAE890  # or drop it into Ghidra / radare2
```

<br/>

<a href="#c07"><img src=".github/readme/case-07.svg" width="100%" alt="Case 07 — Ink Does Not Lie (Crypto · Secrets)" /></a>
<a id="c07"></a>

**A leaked secrets cache.** `cache_export_1273DB5ef0.txt` is a dump of `session:*` records and a `keyring:jwt-hs256` entry, every value wrapped in a `seal:v1:` envelope. The sealed values share a constant prefix — a tell that the same key/nonce scheme protects them all, which is the crack in the wall.

```text
KEY:   keyring:jwt-hs256
VALUE: seal:v1:Rt1NZ3icOkBwdGPD1splADXI1BQ7rfrK...   <- recover this, and the sessions unseal
```

<br/>

<a href="#c08"><img src=".github/readme/case-08.svg" width="100%" alt="Case 08 — None Shall Pass (Web · JWT · Stego)" /></a>
<a id="c08"></a>

**JWT algorithm confusion, then a pixel-level pivot.** The app signs tokens with **RS256** and helpfully serves its **public** key at `/key`. Classic mistake: the verifier also accepts **HS256**. So you re-sign a forged `role=admin` token with **HS256 using the public key as the HMAC secret**, and the server trusts it. After the dashboard opens, a second secret hides in the **alpha-channel LSBs of the favicon**.

```text
guest login -> GET /key (RS256 pub) -> forge {"alg":"HS256"} role=admin  (key = pubkey bytes)
            -> GET /dashboard  OK ACCESS GRANTED -> scan favicon.ico alpha-plane LSB -> flag
```

Scripts: [`full_attack.py`](NoneShallPass/full_attack.py) · [`forge_and_test.py`](NoneShallPass/forge_and_test.py) · [`forge.ps1`](NoneShallPass/forge.ps1) · [`inspect-icon-lsb.py`](NoneShallPass/inspect-icon-lsb.py) — the terminal below is this exact session.

<br/>

<a href="#c09"><img src=".github/readme/case-09.svg" width="100%" alt="Case 09 — Secret Kickoff (Crypto · Cipher)" /></a>
<a id="c09"></a>

**A homemade cipher in an email thread.** `secret-kickoff.mbox` is a correspondence between two students (`aarav@football.local`, `vivaan@football.local`) agreeing to use *"the custom cipher we developed on the last bench."* The thread itself leaks the crib — the football chatter is the key context, and the final message is the ciphertext to break.

<br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

<!-- ═══════════════════════════════════════════════════════════════ SIGNATURE TERMINAL -->
<div align="center">

## `./full_attack.py`  —  A CAPTURE, LIVE

Case 08 end to end: forge the token, walk through the dashboard, pull the flag out of the favicon.

</div>

<div align="center">
  <img src=".github/readme/terminal.svg" width="100%" alt="Animated exploit terminal: JWT alg-confusion login, forged admin token, dashboard access, favicon LSB recovery, and a redacted FLAG CAPTURED line" />
</div>

<br/>

<!-- ═══════════════════════════════════════════════════════════════ SCOREBOARD -->
<img src=".github/readme/scoreboard.svg" width="100%" alt="Case files grouped by discipline: Crypto 4, Forensics 3, Web/JWT 2, Stego 2, and one each of Malware, Reversing, Network, DFIR/AI" />

<br/>

<!-- ═══════════════════════════════════════════════════════════════ ARSENAL -->
<img src=".github/readme/arsenal.svg" width="100%" alt="The arsenal: PowerShell, Python 3, tshark, OpenSSL, JWT forge, LSB/stego, base64/XOR, strings/hexdump" />

<br/>

<!-- ═══════════════════════════════════════════════════════════════ LIVE RECON -->
<div align="center">

## `// ./recon --live-targets`

</div>

Beyond the nine downloadable cases, the workspace root holds scripts and captured responses from the **live web/API** challenges:

<table>
<tr>
<td width="50%" valign="top">

**🌐 "Doome" web/API** — `check3/4/5.ps1`, `inspect-doome.py`
- grabs `/api/public-token`, probes `/api/Vault.txt`, `/api/status`, `/rest/v1/releases` with a bearer JWT
- inspects `throne-bg.png` metadata chunks (`tEXt`/`iTXt`/`zTXt`) for hidden strings
- captured surface: `doome-homepage.html`, `doome-api-docs.js`, `admin-dashboard.html`

**📍 Geo-gating bypass** — `check.ps1`, `check6.ps1`
- spoofs a `PlayStation 5` User-Agent and a fan of country headers (`X-AppEngine-Country`, `X-Geo-Country`, `X-Forwarded-For`, …) to reach region-locked content for **NZ / KI**

</td>
<td width="50%" valign="top">

**🧩 CAPTCHA + JSON-RPC chain** — `check2.ps1`
- fetches SVG math CAPTCHAs from `/_discovery/captcha`, parses the `<text>` expression (`mod`, `XOR`, `AND`, `OR`, `<<`, `>>`, arithmetic)
- submits the answer for an `X-Discovery-Token`
- chains `admin.getUserDetails` → `debug.getSessionToken` on `/api/rpc`, then reads `HQ11{…}` from `/secrets`

```text
captcha -> token -> admin.getUserDetails
        -> debug.getSessionToken -> /secrets
```

</td>
</tr>
</table>

<details>
<summary><b>🗂️ repository map</b></summary>
<br/>

```text
TCS-HackQuest-S11/
├── 01_Identity_Leak/        leaked X.509 cert + private key
├── 02_Click_Bait/           ClickFix PowerShell stager + decrypt.ps1
├── 03_Murphy's_Echoes/      PCAP + decode.ps1 (IP-fragment covert channel)
├── 04_The_Forgotten_Agent/  GHOST//TRACE 500-pt DFIR/AI-sec dossier (5 evidence dirs)
├── BUILT_DIFFERENT/         JPEG steganography
├── CIPHER_SPICE/            ELF x86-64 crackme
├── DT..._Ink_Does_not_Lie/  sealed-secrets cache export
├── NoneShallPass/           JWT RS256->HS256 + ICO-LSB  (full_attack.py ...)
├── SECRET_KICKOFF/          custom-cipher mbox thread
├── check*.ps1               live recon: geo-gate, captcha/RPC, Doome API
├── doome-*, *.html, *.json  captured web surface
└── .github/readme/          the animated SVGs + generate.py
```

</details>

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

# Python solves (None Shall Pass)
python3 ./NoneShallPass/inspect-icon-lsb.py   # offline — reads embedded-icon.bin
python3 ./NoneShallPass/full_attack.py        # needs the live target to be up

# Rebuild every animated banner in this README
python3 ./.github/readme/generate.py
```

> [!NOTE]
> The live web/API scripts point at `challenge.tcshackquest.com` endpoints that are **only up during the event** — they're preserved as a record of method, and the captured `*.html` / `*.json` responses are what remains to read offline.

<br/>

<!-- ═══════════════════════════════════════════════════════════════ CREDITS -->
<div align="center">

<img src=".github/readme/credits.svg" width="100%" alt="ACCESS GRANTED — 9/9 flags verified" />

<br/><br/>

<sub><b>Disclaimer.</b> Everything here was produced for <b>TCS HackQuest Season 11</b>, an authorized, educational capture-the-flag competition, and is kept as a personal archive and learning reference. Techniques are documented for <b>defensive and educational</b> purposes; the ClickFix sample is <b>defanged</b>, and no live flag values are published.</sub>

<br/>

<sub>operator · <a href="https://github.com/arman080325">@arman080325</a> &nbsp;·&nbsp; if a write-up here taught you something, a ⭐ keeps the terminal warm.</sub>

<br/><br/>

<img src=".github/readme/divider.svg" width="100%" alt="" />

</div>
