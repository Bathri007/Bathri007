"""Generate light/dark SVGs for the Bathri007 profile README.

Look: monochrome cards on a sparse dot grid, a home-made 5x7 dot-matrix
lettering (drawn as circles, no external font), serif body text, monospace
labels, and a single red square as the only colour.
"""
import os, textwrap

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".svg"):
        os.remove(os.path.join(OUT, f))

THEMES = {
    "light": dict(card="#f2f2f2", fg="#000000", muted="#666666", grid="#c4c4c4", line="#d6d6d6",
                  off="#dcdcdc", pill="#ffffff", pilltx="#000000", red="#d71921"),
    "dark": dict(card="#000000", fg="#ffffff", muted="#8c8c8c", grid="#2e2e2e", line="#262626",
                 off="#1f1f1f", pill="#ffffff", pilltx="#000000", red="#e5242c"),
}
FONTS = (".serif{font-family:Georgia,'Times New Roman',Times,serif}"
         ".mono{font-family:ui-monospace,SFMono-Regular,'SF Mono',Consolas,'Liberation Mono',Menlo,monospace}")
ANIM = (".up{opacity:0;animation:up .6s cubic-bezier(.2,.7,.2,1) forwards}"
        "@keyframes up{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
        ".on{opacity:0;animation:on .25s steps(2) forwards}@keyframes on{to{opacity:1}}")
REDUCE = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.up,.on{opacity:1}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def d(s):
    return f'style="animation-delay:{s:.2f}s"'


# ---------------------------------------------------------------- dot font
G = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    ".": [".", ".", ".", ".", ".", ".", "#"],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    "-": ["...", "...", "...", "###", "...", "...", "..."],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}


def dot_width(text, p):
    return sum((len(G[c][0]) + 1) * p for c in text) - p


def dots(text, x, y, p, fill, delay=None, step=.035, r=.4):
    """Draw `text` in dot-matrix with pitch p; (x, y) is the top-left."""
    out, cx = [], x
    for i, ch in enumerate(text):
        rows = G[ch]
        cs = "".join(f'<circle cx="{cx + c * p + p / 2:.1f}" cy="{y + rr * p + p / 2:.1f}" r="{p * r:.2f}"/>'
                     for rr, row in enumerate(rows) for c, v in enumerate(row) if v == "#")
        if cs:
            attr = f' class="on" {d(delay + i * step)}' if delay is not None else ""
            out.append(f'<g fill="{fill}"{attr}>{cs}</g>')
        cx += (len(rows[0]) + 1) * p
    return "".join(out)


# ---------------------------------------------------------------- shared
def svg(w, h, label, t, body, grid=True, style=""):
    defs = (f'<defs><pattern id="g" width="48" height="48" patternUnits="userSpaceOnUse">'
            f'<circle cx="24" cy="24" r="1.3" fill="{t["grid"]}"/></pattern></defs>')
    card = (f'<rect width="{w}" height="{h}" rx="20" fill="{t["card"]}"/>'
            + (f'<rect width="{w}" height="{h}" rx="20" fill="url(#g)"/>' if grid else ""))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>{FONTS}{ANIM}{style}{REDUCE}</style>\n'
            f"{defs}{card}\n{body}\n</svg>\n")


def mono(x, y, s, t, size=13, fill=None, anchor="start", extra="", cls="mono", ls="1.6"):
    return (f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" letter-spacing="{ls}" '
            f'text-anchor="{anchor}" fill="{fill or t["muted"]}" {extra}>{esc(s)}</text>')


def pill(x, y, s, t, extra=""):
    w = len(s) * 8.2 + 52
    return (f'<g {extra}><rect x="{x}" y="{y}" width="{w}" height="38" rx="8" fill="{t["pill"]}" '
            f'stroke="{t["line"]}"/>{mono(x + 20, y + 24, s, t, 12, t["pilltx"])}'
            f'<path d="M{x + w - 24} {y + 14} l5 5 l-5 5" fill="none" stroke="{t["pilltx"]}" stroke-width="1.6"/></g>')


# ---------------------------------------------------------------- header
def header(t):
    label = "Bathri Venkatesan. Builds XR, IoT and AI systems, then measures whether they work."
    p = 11
    body = [mono(56, 60, "CS STUDENT  ·  INDIA", t, 13, cls="mono up"),
            f'<rect x="1104" y="49" width="12" height="12" fill="{t["red"]}" class="up"/>',
            mono(1092, 60, "XR / IOT / AI", t, 13, anchor="end", cls="mono up"),
            dots("BATHRI", 56, 100, p, t["fg"], .2),
            dots("VENKATESAN", 56, 196, p, t["fg"], .45),
            f'<text class="serif up" {d(1.1)} x="56" y="330" font-size="26" fill="{t["fg"]}">'
            f'Builds XR, IoT and AI systems, <tspan font-style="italic">then measures whether they work.</tspan></text>']

    # eye glyph: ring of dots that light up like AuraSpace's gaze dwell
    cx, cy, R = 1000, 186, 94
    ring = []
    n = 32
    import math
    for i in range(n):
        a = -math.pi / 2 + i * 2 * math.pi / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        ring.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{t["off"]}"/>')
        ring.append(f'<circle class="on" {d(1.3 + i * .04)} cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{t["fg"]}"/>')
    lid = []
    w, h = 62, 30
    for k in range(-6, 7):
        x = k / 6 * w
        yy = h * (1 - (x / w) ** 2)
        lid.append(f'<circle cx="{cx + x:.1f}" cy="{cy - yy:.1f}" r="3"/>')
        if abs(k) != 6:
            lid.append(f'<circle cx="{cx + x:.1f}" cy="{cy + yy:.1f}" r="3"/>')
    iris = "".join(f'<circle cx="{cx + 18 * math.cos(i * math.pi / 6):.1f}" cy="{cy + 18 * math.sin(i * math.pi / 6):.1f}" r="2.4"/>'
                   for i in range(12))
    body.append("".join(ring))
    body.append(f'<g fill="{t["fg"]}" class="up" {d(.9)}>{"".join(lid)}{iris}</g>')
    body.append(f'<rect class="on" {d(2.65)} x="{cx - 8}" y="{cy - 8}" width="16" height="16" fill="{t["red"]}"/>')
    body.append(pill(906, 300, "VIEW AURASPACE", t, f'class="up" {d(1.5)}'))
    return svg(1200, 370, label, t, "\n".join(body))


# ---------------------------------------------------------------- section labels
def section(num, title):
    def make(t):
        w = dot_width(title, 4)
        body = (mono(0, 30, num, t, 13) + dots(title, 44, 10, 4, t["fg"])
                + f'<line x1="{44 + w + 24}" y1="24" x2="1200" y2="24" stroke="{t["line"]}" stroke-width="1.5"/>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 44" width="1200" height="44" '
                f'role="img" aria-label="{esc(title.title())}"><style>{FONTS}</style>{body}</svg>\n')
    return make


# ---------------------------------------------------------------- stats
STATS = [
    ("18 MS", "command to device, median", "AURASPACE"),
    ("136", "automated tests in one project", "AURASPACE"),
    ("30", "real production faults scored", "INCIDENT INVESTIGATOR"),
    ("18.8 KB", "INT8 model, 98.25% on MNIST", "TINYMLOPS ON ESP32"),
]


def stats(t):
    label = "; ".join(f"{n.lower()} {l} ({s.title()})" for n, l, s in STATS)
    cw = 1200 / 4
    parts = []
    for i, (num, lab, src) in enumerate(STATS):
        x = i * cw + 36
        if i:
            parts.append(f'<line x1="{i * cw}" y1="32" x2="{i * cw}" y2="178" stroke="{t["line"]}" stroke-width="1.5"/>')
        parts.append(mono(x, 52, f"0{i + 1}", t, 12))
        parts.append(dots(num, x, 72, 6, t["fg"], .15 + i * .25, .05))
        parts.append(f'<g class="up" {d(.5 + i * .25)}>'
                     f'<text class="serif" x="{x}" y="146" font-size="17" fill="{t["fg"]}">{esc(lab)}</text>'
                     f'{mono(x, 172, src, t, 11)}</g>')
    return svg(1200, 210, label, t, "\n".join(parts))


# ---------------------------------------------------------------- timeline
TIMELINE = [
    ("APR 2026", "MLOps basics", "CI/CD, Docker, DVC"),
    ("SEP 2026", "First AI apps", "RAG, vision LLMs"),
    ("OCT 2026", "CrowdSentinel", "CV + sensor fusion"),
    ("OCT–NOV 2026", "AuraSpace", "eye-controlled room"),
    ("NOV 2026", "TinyMLOps", "ML on an ESP32"),
    ("DEC 2026", "Incident Investigator", "LLM agent, 30 faults"),
]


def timeline(t):
    label = "Project timeline: " + ", ".join(f"{n} ({dt.title()})" for dt, n, _ in TIMELINE)
    y = 122
    parts = ["".join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{t["muted"]}"/>' for x in range(64, 1140, 12))]
    for i, (dt, name, sub) in enumerate(TIMELINE):
        x = 112 + i * 190
        hi = name == "AuraSpace"
        top = i % 2 == 0
        ys = (58, 82, 102) if top else (170, 194, 214)
        node = (f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" fill="{t["red"]}"/>' if hi else
                f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="{t["card"]}" stroke="{t["fg"]}" stroke-width="2"/>')
        parts.append(f'<g class="up" {d(.2 + i * .2)}>{node}'
                     f'{mono(x, ys[0], dt, t, 11, t["red"] if hi else None, "middle")}'
                     f'<text class="serif" x="{x}" y="{ys[1]}" text-anchor="middle" font-size="19" fill="{t["fg"]}">{esc(name)}</text>'
                     f'{mono(x, ys[2], sub, t, 11, anchor="middle")}</g>')
    return svg(1200, 240, label, t, "\n".join(parts))


# ---------------------------------------------------------------- flow
FLOW = [
    ("Front camera", "PHONE IN A HOLDER"),
    ("MediaPipe", "ON-DEVICE, OFFLINE"),
    ("Look + long blink", "NORMAL BLINKS IGNORED"),
    ("FastAPI", "AUTH · 94 TESTS"),
    ("Room node", "MQTT · 18 MS MEDIAN"),
    ("Digital twin", "CONFIRMED STATE"),
]


def flow(t):
    label = "How AuraSpace works: " + " → ".join(f"{a} ({b.lower()})" for a, b in FLOW)
    bw, gap, x0, by, bh = 166, 24, 36, 70, 112
    parts = [mono(36, 46, "AURASPACE  ·  HOW A LOOK BECOMES A LIGHT SWITCH", t, 12)]
    for i, (a, b) in enumerate(FLOW):
        x = x0 + i * (bw + gap)
        hi = i == 2
        parts.append(f'<g class="up" {d(.15 + i * .2)}>'
                     f'<rect x="{x}" y="{by}" width="{bw}" height="{bh}" rx="12" fill="{t["pill"] if t["card"] != "#000000" else "#0e0e0e"}" stroke="{t["line"]}"/>'
                     + (f'<rect x="{x + bw - 26}" y="{by + 16}" width="10" height="10" fill="{t["red"]}"/>' if hi else "")
                     + mono(x + 16, by + 26, f"0{i + 1}", t, 11)
                     + f'<text class="serif" x="{x + 16}" y="{by + 64}" font-size="18" fill="{t["fg"]}">{esc(a)}</text>'
                     + mono(x + 16, by + 92, b, t, 10, ls="1") + "</g>")
        if i < len(FLOW) - 1:
            ax = x + bw
            parts.append(f'<g class="up" {d(.25 + i * .2)} fill="{t["muted"]}">'
                         + "".join(f'<circle cx="{ax + 6 + k * 6}" cy="{by + bh / 2}" r="1.6"/>' for k in range(3)) + "</g>")
    return svg(1200, 222, label, t, "\n".join(parts))


# ---------------------------------------------------------------- project cards
PROJECTS = {
    "auraspace": ("AURASPACE", "OCT–NOV 2026", True,
                  "Lets a person with limited hand movement switch a lamp, set a fan or call for help with their "
                  "eyes, using a phone camera. AR digital twins show only the state the hardware confirmed.",
                  "UNITY · C# · MEDIAPIPE · FASTAPI · MQTT · ESP32"),
    "incident": ("INCIDENT INVESTIGATOR", "DEC 2026", False,
                 "AI on-call agent that finds the root cause of a production alert, backs every claim with "
                 "checked tool output, and fixes only after a human approves. Scored on 30 injected faults.",
                 "PYTHON · LANGGRAPH · FASTAPI · NEXT.JS · K8S"),
    "tinymlops": ("TINYMLOPS ON ESP32", "NOV 2026", False,
                  "Distils a 504k-parameter CNN into a 14k-parameter INT8 model, gates it on size and accuracy "
                  "in CI, checks it bit for bit on a simulated ESP32 and updates it over WiFi.",
                  "TFLITE MICRO · C++ · PLATFORMIO · DVC · MLFLOW"),
    "crowdsentinel": ("CROWDSENTINEL", "OCT 2026", False,
                      "Crowd-safety digital twin that fuses camera, drone, cell-tower and WiFi counts, tracks its "
                      "own blind spots and sends the drone there. 73% lower density error than CCTV alone, in simulation.",
                      "PYTHON · PYTORCH · OPENCV · FASTAPI"),
}


def card(key, idx):
    title, date, featured, desc, stack = PROJECTS[key]

    def make(t):
        W, H = 590, 330
        body = [mono(32, 46, f"0{idx}  /  {date}", t, 12)]
        if featured:
            body.append(f'<rect x="{W - 44}" y="35" width="12" height="12" fill="{t["red"]}"/>')
            body.append(mono(W - 56, 46, "FEATURED", t, 12, anchor="end"))
        body.append(dots(title, 32, 74, 4, t["fg"], .15, .03))
        lines = textwrap.wrap(desc, 60)
        body.append(f'<text class="serif up" {d(.4)} x="32" y="150" font-size="17.5" fill="{t["fg"]}">'
                    + "".join(f'<tspan x="32" dy="{0 if j == 0 else 27}">{esc(l)}</tspan>' for j, l in enumerate(lines))
                    + "</text>")
        body.append(f'<line x1="32" y1="258" x2="{W - 32}" y2="258" stroke="{t["line"]}" stroke-width="1.5"/>')
        body.append(mono(32, 296, stack, t, 10.5))
        body.append(f'<path d="M{W - 44} 284 l7 7 l-7 7" fill="none" stroke="{t["fg"]}" stroke-width="2"/>')
        return svg(W, H, f"{title.title()}: {desc} Stack: {stack.title()}.", t, "\n".join(body))
    return make


# ---------------------------------------------------------------- toolkit
TOOLKIT = [
    ("BUILD", ["Python", "C#", "C++", "TypeScript", "FastAPI", "Next.js", "PostgreSQL", "Redis", "MQTT"]),
    ("AI / ML", ["PyTorch", "TFLite Micro", "scikit-learn", "LangGraph", "Gemini & Claude APIs", "RAG"]),
    ("XR / DEVICES", ["Unity", "AR Foundation", "MediaPipe", "ESP32", "PlatformIO"]),
    ("SHIP", ["Docker", "Kubernetes", "GitHub Actions", "DVC", "MLflow", "Prometheus", "Grafana Loki & Tempo"]),
]


def toolkit(t):
    label = "Toolkit. " + " ".join(f"{k.title()}: {', '.join(v)}." for k, v in TOOLKIT)
    parts, y = [], 34
    for i, (k, items) in enumerate(TOOLKIT):
        parts.append(f'<g class="up" {d(.1 + i * .15)}>' + mono(36, y + 24, k, t, 12))
        x = 210
        for it in items:
            w = len(it) * 7.8 + 28
            parts.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="36" rx="18" fill="none" stroke="{t["fg"]}" stroke-opacity=".35"/>'
                         + mono(x + w / 2, y + 23, it, t, 12.5, t["fg"], "middle", ls="0.4"))
            x += w + 10
        parts.append("</g>")
        y += 54
    return svg(1200, y + 18, label, t, "\n".join(parts))


JOBS = [("header", header), ("stats", stats), ("timeline", timeline), ("flow", flow), ("toolkit", toolkit),
        ("sec-path", section("01", "THE PATH")), ("sec-built", section("02", "WHAT I'VE BUILT")),
        ("sec-toolkit", section("03", "TOOLKIT"))]
JOBS += [(f"card-{k}", card(k, i + 1)) for i, k in enumerate(PROJECTS)]

for name, fn in JOBS:
    for theme, t in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(fn(t))
print(len(os.listdir(OUT)), "files:", sorted(os.listdir(OUT)))
