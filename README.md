# TCS HackQuest Season 11 — CTF Workspace & Solves

> **Event:** TCS HackQuest Season 11  
> **Date:** December 5, 2026  
> **Purpose:** Personal archive, proof of participation, and collection of challenge artifacts and solve scripts used during the competition.

---

## Overview

This repository preserves the local working directory used to analyze and solve challenges during **TCS HackQuest Season 11**. It contains challenge downloads, forensic evidence bundles, HTTP/asset reconnaissance dumps, and custom PowerShell / Python exploit and decoding scripts.

---

## Repository Structure & Challenges

### 1. Challenge Folders

| Directory | Challenge / Theme | Key Files & Notes |
|---|---|---|
| `01_Identity_Leak/` | **Identity Leak** | Leaked X.509 certificate and private key (`cert_3d6DFE15f9.pem`, `key_3d6DFE15f9.pem`). |
| `02_Click_Bait/` | **Click Bait** | Malicious PowerShell / web lure (`index.html`, `style.css`, `note.txt`, `Verification_Tool.ps1`) and solve script [`decrypt.ps1`](02_Click_Bait/DT20256978740_Click_Bait-39BecEB79A/click_bait_39BecEB79A/decrypt.ps1), which reconstructs the XOR key from two Base64 fragments (`ZGFlNQ==` + `ZjEyMA==` -> `dae5f120`) and safely decodes the payload without executing it. |
| `03_Murphy's_Echoes/` | **Murphy's Echoes** | Network forensics (`Murphys_Echoes_84d4805E39.pcap`) and [`decode.ps1`](03_Murphy's_Echoes/DT20256978740_Murphys_Echoes-84d4805E39/decode.ps1), which uses `tshark` to extract `ip.id` and `ip.frag_offset` from fragmented IP packets (`ip.flags.mf==1`), sorts by `ip.id`, and decodes hidden ASCII data from `ip.frag_offset / 8`. |
| `04_The_Forgotten_Agent/` | **GHOST//TRACE — Case 002: The Forgotten Agent** | 500-point DFIR, AI Security, and Threat Modeling investigation (`5` evidence directories: `01_endpoint/`, `02_network/`, `03_ai_platform/`, `04_threat_model/`, `05_identity/`). |
| `BUILT_DIFFERENT/` | **Built Different** | Image forensics / steganography challenge (`a2559679C5.jpg`). |
| `CIPHER_SPICE/` | **Cipher Spice** | Binary / crypto challenge file (`cipherspice_bDEdCAE890`). |
| `DT20256978740_Ink_Does_not_Lie-1273DB5ef0/` | **Ink Does Not Lie** | Cache export (`cache_export_1273DB5ef0.txt`) containing `session:*` and `keyring:jwt-hs256` entries with `seal:v1:`-prefixed values. |
| `NoneShallPass/` | **None Shall Pass** | Web & JWT RS256-to-HS256 algorithm confusion + ICO LSB inspection. Includes [`full_attack.py`](NoneShallPass/full_attack.py), [`forge_and_test.py`](NoneShallPass/forge_and_test.py), [`forge.ps1`](NoneShallPass/forge.ps1), [`inspect-icon.py`](NoneShallPass/inspect-icon.py), [`inspect-icon-lsb.py`](NoneShallPass/inspect-icon-lsb.py), and [`check.ps1`](NoneShallPass/check.ps1). |
| `SECRET_KICKOFF/` | **Secret Kickoff** | Email archive (`secret-kickoff.mbox`) containing correspondence about a custom cipher. |

---

### 2. Root-Level Scripts & Reconnaissance Artifacts

The workspace root also holds standalone scripts and captured responses from live web/API challenges:

- **Geo / User-Agent Header Probing (`check.ps1`, `check6.ps1`)**  
  Probes region/country-gated endpoints using `PlayStation 5` User-Agent strings and headers (`CF-IPCountry`, `X-AppEngine-Country`, `X-Geo-Country`, `X-Forwarded-For`, `X-Real-IP`, `Accept-Language`, cookies) for `KI` and `NZ`.
- **Automated SVG CAPTCHA + JSON-RPC Exploit (`check2.ps1`)**  
  Fetches SVG math CAPTCHAs from `/_discovery/captcha`, parses `<text>` expressions (`mod`, `XOR`, `AND`, `OR`, `<<`, `>>`, `+`, `-`, `*`, `/`), submits the answer to `/_discovery/captcha/verify` for an `X-Discovery-Token`, chains `admin.getUserDetails` and `debug.getSessionToken` on `/api/rpc`, and retrieves the flag from `/secrets`.
- **Web / Asset / PNG Inspection (`check3.ps1`, `check4.ps1`, `check5.ps1`, `inspect-doome.py`)**  
  Downloads `throne-bg.png` and `doome-styles.css`, inspects PNG metadata chunks (`tEXt`, `iTXt`, `zTXt`) and printable strings (`inspect-doome.py`), extracts external `<script>` references (`check5.ps1`), and probes `/api/Vault.txt`, `/api/status`, and `/rest/v1/releases` with a JWT bearer token (`check4.ps1`).
- **Captured Artifacts**  
  `admin-dashboard.html`, `body.html`, `doome-api-docs.html`, `doome-api-docs.js`, `doome-app.js`, `doome-homepage.html`, `doome-styles.css`, `embedded-icon.bin`, `favicon.b64`, `login_admin.html`, `login_guest.html`, `nsp.html`, `rest_root.json`, `throne-bg.png`.

---

## Tech & Tools Used

- **PowerShell** (`curl.exe`, `Invoke-RestMethod`, `Invoke-WebRequest`, regex/bitwise scripting)
- **Python 3** (`hmac`, `hashlib`, `base64`, `urllib`, `struct` for ICO/PNG binary parsing & JWT forging)
- **Wireshark / `tshark`** (PCAP packet dissection and IP fragmentation analysis)
