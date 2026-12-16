"""Generate light/dark SVGs for the Bathri007 profile README.

Look: a clean store-like layout: soft grey and pastel rounded cards, bold
system-font headlines, two-tone section headings, small eyebrows, a blue pill
button and round chevron buttons. Plain vector illustrations, no logos.
"""
import os, textwrap, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".svg"):
        os.remove(os.path.join(OUT, f))

THEMES = {
    "light": dict(fg="#1d1d1f", muted="#6e6e73", tile="#f5f5f7", accent="#8a1538", blue="#0071e3",
                  orange="#b64400", chip="#ffffff", line="#d2d2d7", hero1="#d9ecff", hero2="#f5f5f7",
                  btn="#ffffff", btnfg="#1d1d1f",
                  aura="#e2eeff", auraink="#1f5fbf", inc="#ffe9e1", incink="#b8432a",
                  tiny="#e3f4e8", tinyink="#1f7a45", crowd="#efe8ff", crowdink="#6a42c2"),
    "dark": dict(fg="#f5f5f7", muted="#a1a1a6", tile="#1d1d1f", accent="#ff6f96", blue="#2997ff",
                 orange="#ff9f45", chip="#2c2c2e", line="#424245", hero1="#0e2138", hero2="#1d1d1f",
                 btn="#2c2c2e", btnfg="#f5f5f7",
                 aura="#0f2340", auraink="#7fb4ff", inc="#33190f", incink="#ff9b7d",
                 tiny="#0f2a1a", tinyink="#6fdc9b", crowd="#241a3a", crowdink="#b99bff"),
}
SANS = ("-apple-system,BlinkMacSystemFont,'SF Pro Display','SF Pro Text','Helvetica Neue',"
        "'Segoe UI',Helvetica,Arial,sans-serif")
CSS = (f"text{{font-family:{SANS}}}"
       ".up{opacity:0;animation:up .7s cubic-bezier(.2,.7,.2,1) forwards}"
       "@keyframes up{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}"
       ".ring{animation:ring 1.3s cubic-bezier(.4,0,.2,1) 1s forwards}"
       "@keyframes ring{to{stroke-dashoffset:0}}"
       "@media (prefers-reduced-motion:reduce){*{animation:none!important}.up{opacity:1}.ring{stroke-dashoffset:0!important}}")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def d(s):
    return f'style="animation-delay:{s:.2f}s"'


def svg(w, h, label, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>{CSS}</style>\n{defs}\n{body}\n</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def eyebrow(x, y, s, fill, anchor="start"):
    return text(x, y, s, 12.5, fill, 600, anchor, 'letter-spacing="0.6"')


def chevron_btn(cx, cy, t, r=20):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{t["btn"]}" stroke="{t["line"]}" stroke-opacity=".6"/>'
            f'<path d="M{cx - 3} {cy - 7} l7 7 l-7 7" fill="none" stroke="{t["btnfg"]}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def eye(cx, cy, s, ink):
    """Eye glyph with a gaze-dwell ring that fills once. s = scale."""
    w, h = 44 * s, 24 * s
    almond = f'M{cx - w:.1f} {cy} Q{cx} {cy - 2 * h:.1f} {cx + w:.1f} {cy} Q{cx} {cy + 2 * h:.1f} {cx - w:.1f} {cy} Z'
    R = 70 * s
    circ = 2 * math.pi * R
    return (f'<path d="{almond}" fill="none" stroke="{ink}" stroke-width="{4 * s:.1f}" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{15 * s:.1f}" fill="{ink}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="none" stroke="{ink}" stroke-opacity=".22" stroke-width="{5 * s:.1f}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R:.1f}" fill="none" stroke="{ink}" stroke-width="{5 * s:.1f}" '
            f'stroke-linecap="round" transform="rotate(-90 {cx} {cy})" class="ring" '
            f'stroke-dasharray="{circ:.0f}" stroke-dashoffset="{circ:.0f}"/>')


# ---------------------------------------------------------------- header
def header(t):
    label = "Bathri Venkatesan. Builds XR, IoT and AI systems. Then measures whether they work."
    defs = (f'<defs><linearGradient id="hero" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{t["hero1"]}"/><stop offset="1" stop-color="{t["hero2"]}"/></linearGradient>'
            f'<linearGradient id="icon" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#7cc4ff"/><stop offset="1" stop-color="#3a6df0"/></linearGradient></defs>')
    body = [f'<rect width="1200" height="400" rx="28" fill="url(#hero)"/>',
            f'<g class="up" {d(.05)}>' + eyebrow(64, 78, "CS STUDENT  ·  XR, IOT AND AI  ·  INDIA", t["muted"]) + "</g>",
            f'<g class="up" {d(.2)}>' + text(60, 168, "Bathri Venkatesan", 80, t["accent"], 700, extra='letter-spacing="-2"') + "</g>",
            f'<g class="up" {d(.45)}>' + text(64, 230, "Builds XR, IoT and AI systems.", 34, t["fg"], 700, extra='letter-spacing="-0.5"')
            + text(64, 274, "Then measures whether they work.", 34, t["muted"], 700, extra='letter-spacing="-0.5"') + "</g>",
            f'<g class="up" {d(.7)}><rect x="64" y="314" width="188" height="46" rx="23" fill="{t["blue"]}"/>'
            + text(158, 343, "View AuraSpace", 17, "#ffffff", 500, "middle") + "</g>",
            f'<g class="up" {d(.85)}>' + text(276, 343, "Featured project ›", 17, t["blue"], 400) + "</g>",
            f'<g class="up" {d(.5)}><rect x="910" y="96" width="210" height="210" rx="48" fill="url(#icon)"/>'
            + eye(1015, 201, 1.15, "#ffffff") + "</g>"]
    return svg(1200, 400, label, "\n".join(body), defs)


# ---------------------------------------------------------------- section heading
def section(lead, rest):
    def make(t):
        body = (f'<text x="0" y="46" font-size="34" font-weight="700" letter-spacing="-0.6">'
                f'<tspan fill="{t["accent"]}">{esc(lead)}</tspan><tspan fill="{t["muted"]}"> {esc(rest)}</tspan></text>')
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 64" width="1200" height="64" '
                f'role="img" aria-label="{esc(lead + " " + rest)}"><style>text{{font-family:{SANS}}}</style>{body}</svg>\n')
    return make


# ---------------------------------------------------------------- stats
STATS = [
    ("18 ms", "command to device, median", "AURASPACE"),
    ("136", "automated tests in one project", "AURASPACE"),
    ("30", "real production faults scored", "INCIDENT INVESTIGATOR"),
    ("18.8 KB", "INT8 model, 98.25% on MNIST", "TINYMLOPS ON ESP32"),
]


def stats(t):
    label = "; ".join(f"{n} {l} ({s.title()})" for n, l, s in STATS)
    gap, w = 20, (1200 - 3 * 20) / 4
    parts = []
    for i, (num, lab, src) in enumerate(STATS):
        x = i * (w + gap)
        parts.append(f'<g class="up" {d(.1 + i * .15)}><rect x="{x}" y="0" width="{w}" height="170" rx="22" fill="{t["tile"]}"/>'
                     + eyebrow(x + 26, 40, src, t["muted"])
                     + text(x + 24, 102, num, 50, t["fg"], 700, extra='letter-spacing="-1.5"')
                     + text(x + 26, 140, lab, 16, t["muted"]) + "</g>")
    return svg(1200, 170, label, "\n".join(parts))


# ---------------------------------------------------------------- timeline
TIMELINE = [
    ("SEP 2026", ["First AI apps"], "RAG, vision LLMs"),
    ("OCT 2026", ["CrowdSentinel"], "CV + sensor fusion"),
    ("OCT–NOV 2026", ["AuraSpace"], "Eye-controlled room"),
    ("NOV 2026", ["TinyMLOps"], "ML on an ESP32"),
    ("DEC 2026", ["Incident", "Investigator"], "LLM agent, 30 faults"),
]


def timeline(t):
    label = "Project timeline: " + ", ".join(f"{' '.join(n)} ({dt.title()})" for dt, n, _ in TIMELINE)
    gap = 14
    n = len(TIMELINE)
    w = (1200 - (n - 1) * gap) / n
    parts = []
    for i, (dt, names, sub) in enumerate(TIMELINE):
        x = i * (w + gap)
        hi = names == ["AuraSpace"]
        parts.append(f'<g class="up" {d(.1 + i * .12)}><rect x="{x:.1f}" y="0" width="{w:.1f}" height="176" rx="20" fill="{t["tile"]}"/>'
                     + eyebrow(x + 20, 36, dt, t["orange"] if hi else t["muted"])
                     + "".join(text(x + 20, 80 + j * 26, n, 21, t["fg"], 700, extra='letter-spacing="-0.3"') for j, n in enumerate(names))
                     + text(x + 20, 152, sub, 14, t["muted"])
                     + "</g>")
    return svg(1200, 176, label, "\n".join(parts))


# ---------------------------------------------------------------- flow
FLOW = [
    ("Front camera", "Phone in a holder"),
    ("MediaPipe", "On-device, offline"),
    ("Look + long blink", "Normal blinks ignored"),
    ("FastAPI", "Auth, 94 backend tests"),
    ("Room node", "MQTT, 18 ms median"),
    ("AR digital twin", "Phone today, glasses-ready"),
]


def flow(t):
    label = "How AuraSpace works, on a phone today and built for XR glasses: " + " → ".join(f"{a} ({b.lower()})" for a, b in FLOW)
    parts = [f'<rect width="1200" height="260" rx="24" fill="{t["tile"]}"/>',
             f'<g class="up" {d(.05)}>' + eyebrow(40, 52, "HOW AURASPACE WORKS", t["muted"])
             + f'<text x="40" y="92" font-size="28" font-weight="700" letter-spacing="-0.4"><tspan fill="{t["fg"]}">A look becomes a light switch.</tspan>'
             f'<tspan fill="{t["muted"]}"> On a phone today, built for XR glasses.</tspan></text>' + "</g>"]
    step = 1120 / 6
    for i, (a, b) in enumerate(FLOW):
        cx = 40 + step * i + 20
        hi = i == 2
        parts.append(f'<g class="up" {d(.2 + i * .15)}>'
                     f'<circle cx="{cx:.1f}" cy="152" r="20" fill="{t["blue"] if hi else t["chip"]}" stroke="{t["line"]}" stroke-opacity="{0 if hi else .8}"/>'
                     + text(f"{cx:.1f}", 158, str(i + 1), 16, "#ffffff" if hi else t["fg"], 600, "middle")
                     + text(f"{cx - 20:.1f}", 206, a, 17, t["fg"], 600)
                     + text(f"{cx - 20:.1f}", 230, b, 14, t["muted"]) + "</g>")
        if i < 5:
            parts.append(f'<g class="up" {d(.3 + i * .15)}><line x1="{cx + 30:.1f}" y1="152" x2="{cx + step - 30:.1f}" y2="152" '
                         f'stroke="{t["line"]}" stroke-width="2"/>'
                         f'<path d="M{cx + step - 36:.1f} 146 l6 6 l-6 6" fill="none" stroke="{t["line"]}" stroke-width="2" '
                         f'stroke-linecap="round" stroke-linejoin="round"/></g>')
    return svg(1200, 260, label, "\n".join(parts))


# ---------------------------------------------------------------- project art
def art_aura(t, x, y):
    ink = t["auraink"]
    tiles = ""
    for i, lab in enumerate(["Lamp", "Fan", "Help"]):
        tx = x + 190 + i * 96
        on = i == 0
        tiles += (f'<rect x="{tx}" y="{y + 22}" width="82" height="82" rx="18" fill="{ink if on else t["chip"]}"/>'
                  + text(tx + 41, y + 69, lab, 15, t["chip"] if on else t["fg"], 600, "middle"))
    return eye(x + 70, y + 63, .82, ink) + tiles


def art_incident(t, x, y):
    ink = t["incink"]
    rows = [("ALERT", "a production alert fires", ink), ("CHECK", "logs, metrics, traces", t["muted"]),
            ("CAUSE", "root cause, with evidence", t["fg"])]
    out = (f'<rect x="{x}" y="{y}" width="460" height="128" rx="16" fill="{t["chip"]}"/>'
           + "".join(f'<circle cx="{x + 22 + k * 14}" cy="{y + 20}" r="4.5" fill="{t["line"]}"/>' for k in range(3)))
    for j, (k, v, c) in enumerate(rows):
        yy = y + 56 + j * 26
        out += text(x + 22, yy, k, 12, c, 700, extra='letter-spacing="0.6"') + text(x + 92, yy, v, 15, t["fg"])
    return out


def art_tiny(t, x, y):
    ink = t["tinyink"]
    cx, cy = x + 64, y + 64
    pins = "".join(f'<rect x="{cx - 39 + k * 18}" y="{cy - 62}" width="6" height="14" rx="2" fill="{ink}"/>'
                   f'<rect x="{cx - 39 + k * 18}" y="{cy + 48}" width="6" height="14" rx="2" fill="{ink}"/>'
                   f'<rect x="{cx - 62}" y="{cy - 39 + k * 18}" width="14" height="6" rx="2" fill="{ink}"/>'
                   f'<rect x="{cx + 48}" y="{cy - 39 + k * 18}" width="14" height="6" rx="2" fill="{ink}"/>' for k in range(5))
    chip = (pins + f'<rect x="{cx - 48}" y="{cy - 48}" width="96" height="96" rx="14" fill="{ink}"/>'
            + text(cx, cy + 6, "INT8", 18, t["chip"], 700, "middle"))
    bars = ""
    for j, (lab, val, frac) in enumerate([("Teacher CNN", "504k params", 1.0), ("INT8 student", "14k params", .14)]):
        yy = y + 34 + j * 58
        bars += (text(x + 170, yy, lab, 14, t["fg"], 600) + text(x + 460, yy, val, 14, t["muted"], 400, "end")
                 + f'<rect x="{x + 170}" y="{yy + 12}" width="290" height="10" rx="5" fill="{t["chip"]}"/>'
                 f'<rect x="{x + 170}" y="{yy + 12}" width="{290 * frac:.0f}" height="10" rx="5" fill="{ink}"/>')
    return chip + bars


def art_crowd(t, x, y):
    ink = t["crowdink"]
    out = ""
    for r in range(5):
        for c in range(17):
            dens = min(1, math.exp(-((c - 4.5) ** 2 / 10 + (r - 2) ** 2 / 4))
                       + .8 * math.exp(-((c - 12.5) ** 2 / 6 + (r - 2.5) ** 2 / 3)))
            out += (f'<circle cx="{x + 10 + c * 27}" cy="{y + 12 + r * 22}" r="{3 + 4 * dens:.1f}" '
                    f'fill="{ink}" fill-opacity="{.15 + .8 * dens:.2f}"/>')
    bx, by = x + 10 + 12.5 * 27, y + 12 + 2 * 22
    out += (f'<circle cx="{bx}" cy="{by}" r="46" fill="none" stroke="{t["fg"]}" stroke-width="2" stroke-dasharray="5 6"/>'
            + text(bx, y + 138, "blind spot: send the drone", 13, t["fg"], 600, "middle"))
    return out


PROJECTS = {
    "auraspace": ("AuraSpace", "FEATURED  ·  OCT–NOV 2026", True, "aura", art_aura,
                  "Lets a person with limited hand movement switch a lamp, set a fan or call for help with "
                  "their eyes, using a phone camera. AR digital twins show only the state the hardware confirmed.",
                  "Unity · C# · MediaPipe · FastAPI · MQTT · ESP32"),
    "incident": ("Incident Investigator", "DEC 2026", False, "inc", art_incident,
                 "An AI on-call agent that finds the root cause of a production alert, backs every claim with "
                 "checked tool output, and fixes only after a human approves. Scored on 30 injected faults.",
                 "Python · LangGraph · FastAPI · Next.js · Kubernetes"),
    "tinymlops": ("TinyMLOps on ESP32", "NOV 2026", False, "tiny", art_tiny,
                  "Distils a 504k-parameter CNN into a 14k-parameter INT8 model, gates it on size and accuracy "
                  "in CI, checks it bit for bit on a simulated ESP32 and updates it over WiFi.",
                  "TFLite Micro · C++ · PlatformIO · DVC · MLflow"),
    "crowdsentinel": ("CrowdSentinel", "OCT 2026", False, "crowd", art_crowd,
                      "A crowd-safety digital twin that fuses camera, drone, cell-tower and WiFi counts, tracks its "
                      "own blind spots and sends the drone there. 73% lower density error than CCTV alone, in simulation.",
                      "Python · PyTorch · OpenCV · FastAPI"),
}


def card(key):
    title, brow, featured, col, art, desc, stack = PROJECTS[key]

    def make(t):
        W, H = 590, 520
        body = [f'<rect width="{W}" height="{H}" rx="28" fill="{t[col]}"/>',
                eyebrow(40, 56, brow, t["orange"] if featured else t["muted"]),
                text(38, 104, title, 36, t["fg"], 700, extra='letter-spacing="-0.8"')]
        lines = textwrap.wrap(desc, 60)
        body.append(f'<text x="40" y="146" font-size="17" fill="{t["fg"]}" fill-opacity=".86">'
                    + "".join(f'<tspan x="40" dy="{0 if j == 0 else 26}">{esc(l)}</tspan>' for j, l in enumerate(lines))
                    + "</text>")
        body.append(text(40, 270, stack, 14, t["muted"], 500))
        body.append(f'<g class="up" {d(.3)}>{art(t, 40, 316)}</g>')
        body.append(chevron_btn(W - 48, H - 44, t))
        return svg(W, H, f"{title}: {desc} Built with {stack.replace(' · ', ', ')}.", "\n".join(body))
    return make


# ---------------------------------------------------------------- toolkit
TOOLKIT = [
    ("Build", ["Python", "C#", "C++", "TypeScript", "FastAPI", "Next.js", "PostgreSQL", "Redis", "MQTT"]),
    ("AI & ML", ["PyTorch", "TFLite Micro", "scikit-learn", "LangGraph", "Gemini & Claude APIs", "RAG"]),
    ("XR & devices", ["Unity", "AR Foundation", "MediaPipe", "ESP32", "PlatformIO"]),
    ("Ship", ["Docker", "Kubernetes", "GitHub Actions", "DVC", "MLflow", "Prometheus", "Grafana Loki & Tempo"]),
]


def toolkit(t):
    label = "Toolkit. " + " ".join(f"{k}: {', '.join(v)}." for k, v in TOOLKIT)
    parts, y = [], 36
    for i, (k, items) in enumerate(TOOLKIT):
        parts.append(f'<g class="up" {d(.1 + i * .12)}>' + text(40, y + 25, k, 17, t["fg"], 700))
        x = 200
        for it in items:
            w = len(it) * 8.1 + 30
            parts.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="38" rx="19" fill="{t["chip"]}"/>'
                         + text(f"{x + w / 2:.1f}", y + 25, it, 15, t["fg"], 400, "middle"))
            x += w + 10
        parts.append("</g>")
        y += 54
    H = y + 22
    return svg(1200, H, label, f'<rect width="1200" height="{H}" rx="24" fill="{t["tile"]}"/>\n' + "\n".join(parts))


JOBS = [("header", header), ("stats", stats), ("timeline", timeline), ("flow", flow), ("toolkit", toolkit),
        ("sec-path", section("The path.", "Four months of building.")),
        ("sec-built", section("What I've built.", "Pick one to explore.")),
        ("sec-toolkit", section("Toolkit.", "What these projects run on."))]
JOBS += [(f"card-{k}", card(k)) for k in PROJECTS]

for name, fn in JOBS:
    for theme, t in THEMES.items():
        with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(fn(t))
print(len(os.listdir(OUT)), "files")
