#!/usr/bin/env python3
"""Generates the animated SVG set used by the TCS HackQuest S11 README.

Theme: "terminal dossier" — phosphor-green on black, matrix rain, scanlines,
RGB-split glitch, and a flag-capture terminal. Every asset is self-contained
(no external fonts/images) so GitHub renders it inline; animation is CSS
keyframes + SMIL only.

Usage:  python3 .github/readme/generate.py      (writes next to this file)
"""
import math
import os
import random
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

VOID = "#05070a"
PANEL = "#0a0e13"
GREEN = "#00ff9c"   # phosphor — primary
AMBER = "#ffb000"
RED = "#ff3b4e"     # malware / alert
CYAN = "#22d3ee"
VIOLET = "#a371f7"
GRID = "#16222e"    # borders, resting
DIM = "#5b7082"     # secondary text
TEXT = "#9fb4c7"
BRIGHT = "#e6f0f7"

MONO = "'JetBrains Mono','Fira Code','Cascadia Code','SFMono-Regular',Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace"

random.seed(11)
GLYPHS = "01ABCDEF</>{}[]#$%&*+=HQ11アカサ10x7F"


def write(name, body):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)
    print("wrote", name, len(body), "bytes")


def svg_open(w, h, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n'
        f"<title>{escape(title)}</title>\n"
    )


def defs():
    return f"""
  <linearGradient id="bg" x1="0" y1="0" x2="0.6" y2="1">
    <stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{VOID}"/>
  </linearGradient>
  <linearGradient id="phosphor" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox" spreadMethod="reflect">
    <stop offset="0" stop-color="{GREEN}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{GREEN}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;-1 0;0 0" dur="7s" repeatCount="indefinite"/>
  </linearGradient>
  <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
    <feGaussianBlur stdDeviation="3.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="hardglow" x="-60%" y="-60%" width="220%" height="220%">
    <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch"/>
    <feColorMatrix values="0 0 0 0 0  0 0 0 0 1  0 0 0 0 0.6  0 0 0 0.05 0"/>
  </filter>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" y="0" fill="#000" opacity="0.28"/>
  </pattern>
  <pattern id="mesh" width="34" height="34" patternUnits="userSpaceOnUse">
    <path d="M34 0H0V34" fill="none" stroke="{GRID}" stroke-width="1" opacity="0.5"/>
  </pattern>
"""


def frame(w, h, rx=10, fill="url(#bg)"):
    return f"""
<clipPath id="card"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="{fill}"/>
  <rect width="{w}" height="{h}" fill="url(#mesh)"/>
"""


def frame_close(w, h, rx=10, border=GRID):
    return f"""
  <rect width="{w}" height="{h}" fill="url(#scan)"/>
  <rect width="{w}" height="{h}" filter="url(#grain)"/>
</g>
<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="{rx}" fill="none" stroke="{border}" stroke-width="1.5"/>
"""


def matrix_rain(w, h, cols=30, lh=17, opacity=0.5):
    """Falling glyph columns; each column loops seamlessly (two stacked runs)."""
    out = ['<g opacity="%s">' % opacity]
    n = int(h / lh) + 2
    cw = w / cols
    for c in range(cols):
        x = c * cw + 4
        run = [random.choice(GLYPHS) for _ in range(n)]
        dur = random.uniform(5.5, 12)
        delay = random.uniform(0, 8)
        col = GREEN if c % 5 else CYAN
        tspans = "".join(f'<tspan x="{x:.0f}" dy="{lh}">{escape(ch)}</tspan>' for ch in run)
        tspans2 = "".join(f'<tspan x="{x:.0f}" dy="{lh}">{escape(ch)}</tspan>' for ch in run)
        runh = n * lh
        out.append(
            f'<g><text font-family="{MONO}" font-size="13" fill="{col}" opacity="0.55">'
            f'<tspan x="{x:.0f}" y="{-runh}">​</tspan>{tspans}{tspans2}'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="0 {runh}" '
            f'dur="{dur:.1f}s" begin="-{delay:.1f}s" repeatCount="indefinite"/></text>'
            # bright leading char
            f'<text font-family="{MONO}" font-size="13" fill="{BRIGHT}" filter="url(#glow)">'
            f'<tspan x="{x:.0f}" y="0">{escape(random.choice(GLYPHS))}</tspan>'
            f'<animate attributeName="y" values="0;{h+lh}" dur="{dur*0.6:.1f}s" begin="-{delay:.1f}s" repeatCount="indefinite"/></text></g>'
        )
    out.append("</g>")
    return "\n".join(out)


def glitch_text(x, y, s, size, fill="url(#phosphor)", anchor="middle", textlen=None, weight="700", dur=4.2):
    tl = f' textLength="{textlen}" lengthAdjust="spacingAndGlyphs"' if textlen else ""
    common = f'font-family="{MONO}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{tl}'
    return f"""
  <g filter="url(#glow)">
    <text x="{x}" y="{y}" {common} fill="{RED}" opacity="0.8">{escape(s)}
      <animate attributeName="dx" values="0;-3;2;0;3;-2;0" keyTimes="0;0.02;0.04;0.5;0.52;0.54;1" dur="{dur}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.8;0.8;0.2;0.8;0.8" keyTimes="0;0.49;0.51;0.53;1" dur="{dur}s" repeatCount="indefinite"/>
    </text>
    <text x="{x}" y="{y}" {common} fill="{CYAN}" opacity="0.8">{escape(s)}
      <animate attributeName="dx" values="0;3;-2;0;-3;2;0" keyTimes="0;0.02;0.04;0.5;0.52;0.54;1" dur="{dur}s" repeatCount="indefinite"/>
    </text>
    <text x="{x}" y="{y}" {common} fill="{fill}">{escape(s)}</text>
  </g>"""


def cursor(x, y, h=18, w=10, color=GREEN, dur=1.0):
    return (f'<rect x="{x}" y="{y-h+2}" width="{w}" height="{h}" fill="{color}">'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="{dur}s" '
            f'calcMode="discrete" repeatCount="indefinite"/></rect>')


# ───────────────────────────────────────────────────────────── hero ──
def hero():
    W, H = 1280, 480
    s = [svg_open(W, H, "TCS HackQuest Season 11 — capture-the-flag dossier")]
    s.append("<defs>" + defs() + f"""
  <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75">
    <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.75"/>
  </radialGradient>
</defs>
<style>
.led {{ animation: led 1.4s steps(1,end) infinite; }}
@keyframes led {{ 0%,60%{{opacity:1}} 61%,100%{{opacity:0.25}} }}
.boot tspan {{ opacity:0; }}
</style>
""")
    s.append(frame(W, H))
    s.append(f'  {matrix_rain(W, H, cols=34)}')
    s.append(f'  <rect width="{W}" height="{H}" fill="url(#vig)"/>')

    # top chrome bar
    s.append(f"""
  <g>
    <circle cx="26" cy="26" r="5" fill="{RED}"/><circle cx="46" cy="26" r="5" fill="{AMBER}"/><circle cx="66" cy="26" r="5" fill="{GREEN}"/>
    <text x="90" y="31" font-family="{MONO}" font-size="13" fill="{DIM}">operator@hackquest: ~/TCS-HackQuest-S11 — ssh</text>
    <text x="{W-26}" y="31" text-anchor="end" font-family="{MONO}" font-size="12" fill="{GREEN}" class="led">● SECURE SHELL</text>
    <line x1="14" y1="44" x2="{W-14}" y2="44" stroke="{GRID}"/>
  </g>
""")

    # boot log (typed line by line via staggered opacity)
    boot = [
        ("$ ", "./connect --season 11 --mode ctf", GREEN, BRIGHT),
        ("", "[ ok ] handshake ········· AES-256 / curve25519", DIM, GREEN),
        ("", "[ ok ] loading case files ········· 9 archived", DIM, GREEN),
        ("", "[ ok ] solve scripts mounted ·· ps1 + py + tshark", DIM, GREEN),
    ]
    by = 78
    for i, (p, t, pc, tc) in enumerate(boot):
        beg = i * 0.5
        s.append(f'  <text x="72" y="{by + i*24}" font-family="{MONO}" font-size="14">'
                 f'<tspan fill="{pc}">{escape(p)}</tspan><tspan fill="{tc}">{escape(t)}</tspan>'
                 f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{beg/6:.3f};{(beg+0.15)/6:.3f};1" dur="6s" fill="freeze"/></text>')

    # glitch wordmark
    s.append(f'  <text x="72" y="236" font-family="{MONO}" font-size="15" fill="{AMBER}" letter-spacing="7">TCS // SEASON 11</text>')
    s.append(glitch_text(72, 318, "HACKQUEST", 96, anchor="start", textlen=W-300, dur=4.6))
    s.append(f'  <text x="72" y="356" font-family="{MONO}" font-size="16" fill="{TEXT}" letter-spacing="2">capture · analyze · decrypt · <tspan fill="{GREEN}">capture the flag</tspan></text>')

    # flag prompt typing
    fy = 414
    flag = "HQ11{" + "█" * 18 + "}"
    s.append(f"""
  <rect x="72" y="{fy-26}" width="{W-144}" height="44" rx="8" fill="#000" fill-opacity="0.5" stroke="{GRID}"/>
  <text x="90" y="{fy+3}" font-family="{MONO}" font-size="17"><tspan fill="{GREEN}">flag&gt; </tspan><tspan fill="{AMBER}">{escape(flag)}</tspan></text>
  <text x="{W-90}" y="{fy+3}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{DIM}">// 9 captured · redacted for solvers</text>
  {cursor(472, fy+4, color=AMBER)}
""")
    s.append(frame_close(W, H, border=GRID))
    s.append("</svg>\n")
    write("hero.svg", "".join(s))


# ────────────────────────────────────────────────────────── divider ──
def divider():
    W, H = 1280, 40
    s = [svg_open(W, H, "data stream")]
    s.append("<defs>" + defs() + f'<clipPath id="dc"><rect width="{W}" height="{H}" rx="8"/></clipPath></defs>')
    s.append(f'<g clip-path="url(#dc)"><rect width="{W}" height="{H}" fill="{PANEL}"/>')
    stream = " ".join(f"{random.randint(0,255):02x}" for _ in range(120))
    for yoff, col, dur, op in [(16, GREEN, 26, 0.5), (31, CYAN, 34, 0.3)]:
        s.append(f'<text y="{yoff}" font-family="{MONO}" font-size="12" fill="{col}" opacity="{op}" xml:space="preserve">'
                 f'<tspan x="0">{stream}  {stream}</tspan>'
                 f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="{dur}s" repeatCount="indefinite"/></text>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#scan)"/></g>')
    s.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="8" fill="none" stroke="{GRID}"/></svg>')
    write("divider.svg", "".join(s))


# ────────────────────────────────────────────────────── case headers ──
CASES = [
    ("01", "IDENTITY_LEAK", ["CRYPTO", "PKI"], GREEN),
    ("02", "CLICK_BAIT", ["MALWARE", "CLICKFIX"], RED),
    ("03", "MURPHYS_ECHOES", ["NETWORK", "FORENSICS"], CYAN),
    ("04", "THE_FORGOTTEN_AGENT", ["DFIR", "AI-SEC", "★500"], VIOLET),
    ("05", "BUILT_DIFFERENT", ["FORENSICS", "STEGO"], CYAN),
    ("06", "CIPHER_SPICE", ["REVERSING", "CRYPTO"], AMBER),
    ("07", "INK_DOES_NOT_LIE", ["CRYPTO", "SECRETS"], GREEN),
    ("08", "NONE_SHALL_PASS", ["WEB", "JWT", "STEGO"], AMBER),
    ("09", "SECRET_KICKOFF", ["CRYPTO", "CIPHER"], GREEN),
]


def case_headers():
    W, H = 1280, 92
    for num, name, tags, accent in CASES:
        s = [svg_open(W, H, f"Case {num} — {name}")]
        s.append("<defs>" + defs() + f"""
<clipPath id="hc"><rect width="{W}" height="{H}" rx="10"/></clipPath>
</defs>
<style>.led{{animation:led 1.6s steps(1,end) infinite}}@keyframes led{{0%,55%{{opacity:1}}56%,100%{{opacity:0.2}}}}</style>
<g clip-path="url(#hc)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#mesh)"/>
  <rect x="0" y="0" width="6" height="{H}" fill="{accent}"/>
  <!-- case number cell -->
  <rect x="22" y="20" width="56" height="52" rx="6" fill="#000" fill-opacity="0.5" stroke="{accent}"/>
  <text x="50" y="56" text-anchor="middle" font-family="{MONO}" font-size="30" font-weight="700" fill="{accent}" filter="url(#glow)">{num}</text>
  <text x="98" y="38" font-family="{MONO}" font-size="12" fill="{DIM}" letter-spacing="3">CASE FILE // HQ11</text>
"""
        )
        s.append(glitch_text(98, 70, name, 30, anchor="start", dur=5.2 + int(num) * 0.1).replace('fill="url(#phosphor)"', f'fill="{BRIGHT}"'))
        # category chips
        cx = 98
        chipy = 78
        chips = []
        # measure after name: place chips on the right instead
        rx = W - 40
        for t in reversed(tags):
            wch = 16 + len(t) * 9
            rx -= wch + 8
            chips.append(f'<rect x="{rx}" y="26" width="{wch}" height="22" rx="11" fill="#000" fill-opacity="0.4" stroke="{accent}" stroke-opacity="0.6"/>'
                         f'<text x="{rx + wch/2}" y="41" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{accent}">{escape(t)}</text>')
        s.append("".join(chips))
        s.append(f'<text x="{W-40}" y="68" text-anchor="end" font-family="{MONO}" font-size="12" fill="{GREEN}" class="led">● SOLVED · ARCHIVED</text>')
        # solved stamp
        s.append(f"""
  <g transform="translate(760 44) rotate(-7)" opacity="0.85">
    <rect x="-66" y="-19" width="132" height="38" rx="5" fill="none" stroke="{GREEN}" stroke-width="2.5"/>
    <text x="0" y="7" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="700" fill="{GREEN}" letter-spacing="3">CAPTURED</text>
  </g>
  <rect width="{W}" height="{H}" fill="url(#scan)"/>
</g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="10" fill="none" stroke="{GRID}"/>
</svg>
""")
        write(f"case-{num}.svg", "".join(s))


# ─────────────────────────────────────────────── terminal (signature) ──
def terminal():
    W, H = 1280, 560
    DUR = 14
    s = [svg_open(W, H, "Flag-capture terminal: None Shall Pass — JWT alg-confusion + ICO LSB")]
    s.append("<defs>" + defs() + f"""
  <clipPath id="tc"><rect width="{W}" height="{H}" rx="10"/></clipPath>
  <clipPath id="body"><rect x="0" y="48" width="{W}" height="{H-48}"/></clipPath>
</defs>
<style>.led{{animation:led 1.3s steps(1,end) infinite}}@keyframes led{{0%,55%{{opacity:1}}56%,100%{{opacity:0.2}}}}</style>
""")
    s.append(frame(W, H))
    # title bar
    s.append(f"""
  <circle cx="26" cy="24" r="5" fill="{RED}"/><circle cx="46" cy="24" r="5" fill="{AMBER}"/><circle cx="66" cy="24" r="5" fill="{GREEN}"/>
  <text x="{W/2}" y="29" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{DIM}">case 08 · none_shall_pass — exploit session</text>
  <text x="{W-24}" y="29" text-anchor="end" font-family="{MONO}" font-size="12" fill="{RED}" class="led">● LIVE</text>
  <line x1="0" y1="48" x2="{W}" y2="48" stroke="{GRID}"/>
""")
    lines = [
        ("$ ", "python3 full_attack.py --target challenge.tcshackquest.com:22299", GREEN, BRIGHT),
        ("", "[*] login role=guest ............................ 200 OK", DIM, TEXT),
        ("", "[+] GET /key  → RS256 public key captured (451 B)", DIM, GREEN),
        ("", "[*] alg-confusion: re-sign HS256 using the PUBLIC key as the HMAC secret", DIM, AMBER),
        ("", "[*] forging  {\"alg\":\"HS256\"}  payload role=admin  variant=exact", DIM, TEXT),
        ("", "    eyJhbGciOiJIUzI1NiJ9.eyJyb2xlIjoiYWRtaW4iLi4ufQ.k3Y-f0rg3d", DIM, CYAN),
        ("", "[+] GET /dashboard  cookie=token ....  200 OK   « ACCESS GRANTED »", DIM, GREEN),
        ("", "[*] pivot → favicon.ico  scanning alpha-plane LSB channel ...", DIM, TEXT),
        ("", "[+] recovered 24 bytes from 32bpp icon  (inspect-icon-lsb.py)", DIM, GREEN),
        ("$ ", "cat flag.txt", GREEN, BRIGHT),
    ]
    y0 = 84
    lh = 30
    per = 0.07  # fraction of loop per line reveal
    s.append('<g clip-path="url(#body)" font-family="%s" font-size="14.5">' % MONO)
    for i, (p, t, pc, tc) in enumerate(lines):
        beg = 0.03 + i * per
        y = y0 + i * lh
        s.append(f'  <text x="26" y="{y}" opacity="0"><tspan fill="{pc}">{escape(p)}</tspan><tspan fill="{tc}">{escape(t)}</tspan>'
                 f'<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{beg:.3f};{beg+0.004:.3f};1" dur="{DUR}s" repeatCount="indefinite"/></text>')
    # flag reveal line (glitch) after last cat
    fy = y0 + len(lines) * lh + 8
    beg = 0.03 + len(lines) * per
    flag = "HQ11{" + "█" * 16 + "}"
    s.append(f"""
  <g opacity="0">
    <rect x="22" y="{fy-24}" width="620" height="40" rx="6" fill="#001a12" stroke="{GREEN}"/>
    <text x="38" y="{fy+2}" font-family="{MONO}" font-size="18" font-weight="700">
      <tspan fill="{GREEN}">&gt;&gt;&gt; FLAG CAPTURED  </tspan><tspan fill="{AMBER}">{escape(flag)}</tspan></text>
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{beg:.3f};{beg+0.01:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>
    <animate attributeName="x" values="0;0;-4;3;0;0" keyTimes="0;{beg:.3f};{beg+0.01:.3f};{beg+0.02:.3f};{beg+0.03:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>
  </g>
  <text x="660" y="{fy+2}" font-family="{MONO}" font-size="12" fill="{DIM}" opacity="0">// value redacted — the repo ships the method, not the answer
    <animate attributeName="opacity" values="0;0;0.9;0.9" keyTimes="0;{beg+0.02:.3f};{beg+0.05:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>
  </text>
""")
    # prompt cursor at the very bottom
    cy = fy + 40
    s.append(f'  <text x="26" y="{cy}" fill="{GREEN}">$ </text>{cursor(44, cy+2, color=GREEN, dur=1.0)}')
    s.append("</g>")
    s.append(frame_close(W, H))
    s.append("</svg>\n")
    write("terminal.svg", "".join(s))


# ──────────────────────────────────────────────────────── scoreboard ──
def scoreboard():
    W, H = 1280, 420
    DUR = 9
    disciplines = [
        ("CRYPTO", 4, GREEN),
        ("FORENSICS", 3, CYAN),
        ("WEB / JWT", 2, AMBER),
        ("STEGO", 2, VIOLET),
        ("MALWARE", 1, RED),
        ("REVERSING", 1, AMBER),
        ("NETWORK", 1, CYAN),
        ("DFIR / AI-SEC", 1, VIOLET),
    ]
    maxv = max(v for _, v, _ in disciplines)
    s = [svg_open(W, H, "Case files by discipline")]
    s.append("<defs>" + defs() + "</defs>")
    s.append(frame(W, H))
    s.append(f"""
  <text x="40" y="52" font-family="{MONO}" font-size="13" fill="{DIM}" letter-spacing="4">// ./scoreboard --group-by discipline</text>
  <text x="40" y="84" font-family="{MONO}" font-size="30" font-weight="700" fill="{BRIGHT}">CASE FILES BY DISCIPLINE</text>
  <text x="{W-40}" y="84" text-anchor="end" font-family="{MONO}" font-size="14" fill="{GREEN}">9 CAPTURED / 9</text>
""")
    bx, bw, y0, gy = 360, 720, 128, 32
    for i, (name, v, col) in enumerate(disciplines):
        y = y0 + i * gy
        full = bw * v / maxv
        a = 0.05 + i * 0.05
        b = a + 0.18
        blocks = v
        s.append(f"""
  <text x="{bx-20}" y="{y+15}" text-anchor="end" font-family="{MONO}" font-size="15" fill="{TEXT}">{escape(name)}</text>
  <rect x="{bx}" y="{y}" width="{bw}" height="20" rx="4" fill="#000" fill-opacity="0.4" stroke="{GRID}"/>
  <rect x="{bx}" y="{y}" width="0" height="20" rx="4" fill="{col}" opacity="0.9" filter="url(#glow)">
    <animate attributeName="width" values="0;0;{full:.0f};{full:.0f}" keyTimes="0;{a:.3f};{b:.3f};1" calcMode="spline" keySplines="0 0 1 1;0.2 0.8 0.2 1;0 0 1 1" dur="{DUR}s" repeatCount="indefinite"/>
  </rect>
  <text x="{bx + full + 14:.0f}" y="{y+15}" font-family="{MONO}" font-size="14" fill="{col}" opacity="0">{'■ ' * blocks}x{v}
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{b:.3f};{b+0.02:.3f};1" dur="{DUR}s" repeatCount="indefinite"/>
  </text>""")
    s.append(f'  <text x="40" y="{H-28}" font-family="{MONO}" font-size="13" fill="{DIM}">flagship ▸ <tspan fill="{VIOLET}">THE FORGOTTEN AGENT</tspan> — 500 pts · DFIR + AI-security + threat-modeling kill-chain</text>')
    s.append(frame_close(W, H))
    s.append("</svg>\n")
    write("scoreboard.svg", "".join(s))


# ─────────────────────────────────────────────────────────── arsenal ──
def arsenal():
    W, H = 1280, 300
    tools = [
        ("PowerShell", "recon · forging · bitwise", GREEN),
        ("Python 3", "hmac · struct · urllib", CYAN),
        ("tshark", "pcap · ip-frag dissect", AMBER),
        ("OpenSSL", "x509 · keys · PKI", GREEN),
        ("JWT forge", "RS256 → HS256", RED),
        ("LSB / stego", "ICO · PNG · JPEG", VIOLET),
        ("base64 · XOR", "key reconstruction", AMBER),
        ("strings · hexdump", "ELF · blob triage", CYAN),
    ]
    s = [svg_open(W, H, "Arsenal / loadout")]
    s.append("<defs>" + defs() + "</defs>")
    s.append(frame(W, H))
    s.append(f'  <text x="40" y="52" font-family="{MONO}" font-size="13" fill="{DIM}" letter-spacing="4">// loadout --list</text>')
    s.append(f'  <text x="40" y="84" font-family="{MONO}" font-size="30" font-weight="700" fill="{BRIGHT}">THE ARSENAL</text>')
    cols = 4
    cw, ch, gx, gy = 280, 76, 20, 18
    x0 = 40
    y0 = 110
    for i, (name, sub, col) in enumerate(tools):
        r, c = divmod(i, cols)
        x = x0 + c * (cw + gx)
        y = y0 + r * (ch + gy)
        a = 0.1 + i * 0.08
        s.append(f"""
  <g opacity="0">
    <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="#000" fill-opacity="0.45" stroke="{GRID}"/>
    <rect x="{x}" y="{y}" width="4" height="{ch}" rx="2" fill="{col}"/>
    <circle cx="{x+26}" cy="{y+ch/2}" r="7" fill="none" stroke="{col}" stroke-width="2"/>
    <circle cx="{x+26}" cy="{y+ch/2}" r="2.5" fill="{col}"><animate attributeName="opacity" values="1;0.3;1" dur="2s" begin="-{i*0.3}s" repeatCount="indefinite"/></circle>
    <text x="{x+46}" y="{y+32}" font-family="{MONO}" font-size="16" fill="{BRIGHT}">{escape(name)}</text>
    <text x="{x+46}" y="{y+54}" font-family="{MONO}" font-size="12" fill="{DIM}">{escape(sub)}</text>
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{a:.3f};{min(a+0.08,0.98):.3f};1" dur="3s" fill="freeze"/>
  </g>""")
    s.append(frame_close(W, H))
    s.append("</svg>\n")
    write("arsenal.svg", "".join(s))


# ─────────────────────────────────────────────────────────── credits ──
def credits():
    W, H = 1280, 300
    DUR = 7
    s = [svg_open(W, H, "ACCESS GRANTED")]
    s.append("<defs>" + defs() + f"""
  <radialGradient id="pg" cx="0.5" cy="0.5" r="0.7"><stop offset="0" stop-color="{GREEN}" stop-opacity="0.18"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></radialGradient>
</defs>
""")
    s.append(frame(W, H))
    s.append(f'  {matrix_rain(W, H, cols=30, opacity=0.3)}')
    s.append(f'  <rect width="{W}" height="{H}" fill="url(#pg)"/>')
    # progress bar filling then ACCESS GRANTED
    s.append(f"""
  <rect x="340" y="120" width="600" height="18" rx="9" fill="#000" fill-opacity="0.5" stroke="{GRID}"/>
  <rect x="342" y="122" width="0" height="14" rx="7" fill="{GREEN}" filter="url(#glow)">
    <animate attributeName="width" values="0;596;596;0" keyTimes="0;0.45;0.5;1" dur="{DUR}s" repeatCount="indefinite"/>
  </rect>
  <text x="{W/2}" y="110" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{DIM}">decrypting session ········· 9/9 flags verified</text>
""")
    s.append(glitch_text(W / 2, 200, "ACCESS GRANTED", 54, dur=3.6))
    s.append(f'  <text x="{W/2}" y="236" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{TEXT}">TCS HackQuest · Season 11 · operator <tspan fill="{GREEN}">arman080325</tspan></text>')
    s.append(f'  <text x="{W/2}" y="262" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{DIM}">{escape("recon · reverse · exploit · capture — then write it all down")}</text>')
    s.append(frame_close(W, H, border=GRID))
    s.append("</svg>\n")
    write("credits.svg", "".join(s))


hero()
divider()
case_headers()
terminal()
scoreboard()
arsenal()
credits()
