"""Generates every SVG of the profile README. Run: python assets/build.py"""
import base64
import math
import random
import xml.dom.minidom
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
FONT = base64.b64encode((HERE / "cinzel-subset.woff2").read_bytes()).decode()
GOLD = "#D4AF37"
PALE = "#F5E3A6"

STYLE = """
@font-face{font-family:Cinzel;font-weight:400 900;src:url(data:font/woff2;base64,%s) format('woff2')}
text{font-family:Cinzel,Georgia,serif;text-anchor:middle}
.spin{animation:spin 120s linear infinite}
.sheen{animation:sheen 6s ease-in-out infinite}
.dust{animation:dust 4s ease-in-out infinite}
.glow{animation:glow 5s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes sheen{0%%,25%%{transform:translateX(-400px)}75%%,100%%{transform:translateX(1400px)}}
@keyframes dust{0%%,100%%{opacity:.1}50%%{opacity:.9}}
@keyframes glow{0%%,100%%{opacity:.45}50%%{opacity:1}}
@media (prefers-reduced-motion:reduce){.spin,.sheen,.dust,.glow{animation:none}.sheen{opacity:0}}
""" % FONT

DEFS = """
<linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6CF"/><stop offset=".42" stop-color="#E3BE4B"/><stop offset=".55" stop-color="#A97C1B"/><stop offset="1" stop-color="#F3D77A"/></linearGradient>
<linearGradient id="rule"><stop offset="0" stop-color="#8A6414" stop-opacity="0"/><stop offset="1" stop-color="#F3D77A"/></linearGradient>
<linearGradient id="ruleR"><stop offset="0" stop-color="#F3D77A"/><stop offset="1" stop-color="#8A6414" stop-opacity="0"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1B8"/><stop offset=".3" stop-color="#B8860B"/><stop offset=".5" stop-color="#FFF1B8"/><stop offset=".75" stop-color="#8A6414"/><stop offset="1" stop-color="#F3D77A"/></linearGradient>
<radialGradient id="bg" cx=".5" cy=".35" r=".8"><stop offset="0" stop-color="#2A2110"/><stop offset=".55" stop-color="#12110F"/><stop offset="1" stop-color="#0D1117"/></radialGradient>
<linearGradient id="light"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
"""


def text(x, y, s, size, fill="url(#metal)", weight=700, spacing=0, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'letter-spacing="{spacing}" fill="{fill}" {extra}>{escape(s)}</text>')


def diamond(x, y, r, fill="url(#metal)"):
    return f'<path d="M{x} {y-r}L{x+r} {y}L{x} {y+r}L{x-r} {y}Z" fill="{fill}"/>'


def stepped(x, y, w, h, s):
    """Rectangle with two-step art deco corners."""
    r, b = x + w, y + h
    return (f"M{x+2*s} {y}H{r-2*s}V{y+s}H{r-s}V{y+2*s}H{r}V{b-2*s}H{r-s}V{b-s}H{r-2*s}V{b}"
            f"H{x+2*s}V{b-s}H{x+s}V{b-2*s}H{x}V{y+2*s}H{x+s}V{y+s}H{x+2*s}Z")


def plate(x, y, w, h, s=12):
    return (f'<path d="{stepped(x, y, w, h, s)}" fill="url(#bg)" stroke="url(#edge)" stroke-width="3"/>'
            f'<path d="{stepped(x+10, y+10, w-20, h-20, s)}" fill="none" stroke="{GOLD}" stroke-opacity=".45"/>')


def rays(cx, cy, r, n, opacity):
    out = []
    for i in range(n):
        a, d = 2 * math.pi * i / n, math.pi / n / 2
        p = [f"{r*math.cos(t):.1f} {r*math.sin(t):.1f}" for t in (a - d, a + d)]
        out.append(f"M0 0L{p[0]}L{p[1]}Z")
    return (f'<g transform="translate({cx} {cy})"><path class="spin" d="{"".join(out)}" '
            f'fill="{GOLD}" opacity="{opacity}"/></g>')


def laurel(cx, cy, r, n=11):
    out = []
    for side in (-1, 1):
        for i in range(n):
            a = math.radians(80 - i * 12.5)
            x, y = cx + side * r * math.cos(a), cy + r * math.sin(a)
            tangent = math.degrees(math.atan2(-math.cos(a), side * -math.sin(a) * -1))
            size = 1 - i * .035
            for tilt in (-32, 32):
                out.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({tangent+tilt:.1f}) '
                           f'scale({size:.2f})" d="M0 0Q13 -9 27 0Q13 9 0 0Z"/>')
    return f'<g fill="url(#metal)">{"".join(out)}</g>'


def svg(name, w, h, title, body, defs=""):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img"><title>{escape(title)}</title><style>{STYLE}</style>'
           f'<defs>{DEFS}{defs}</defs>{body}</svg>')
    xml.dom.minidom.parseString(doc)
    (HERE / f"{name}.svg").write_text(doc, encoding="utf-8", newline="\n")


def hero():
    rnd = random.Random(91)
    w, h, cx, cy = 1200, 560, 600, 178
    name = 'x="600" y="390" font-size="84" font-weight="800" letter-spacing="3"'
    defs = (f'<clipPath id="frame"><path d="{stepped(12, 12, w-24, h-24, 22)}"/></clipPath>'
            f'<clipPath id="name"><text {name}>Aurélio Venturelli</text></clipPath>')
    dust = "".join(
        f'<circle class="dust" style="animation-delay:-{rnd.uniform(0, 4):.1f}s" cx="{rnd.randint(50, w-50)}" '
        f'cy="{rnd.randint(40, 285)}" r="{rnd.uniform(1, 2.8):.1f}" fill="{PALE}"/>' for _ in range(70))
    octagon = " ".join(f"{cx+84*math.cos(math.pi/8+i*math.pi/4):.1f},{cy+84*math.sin(math.pi/8+i*math.pi/4):.1f}"
                       for i in range(8))
    inner = " ".join(f"{cx+74*math.cos(math.pi/8+i*math.pi/4):.1f},{cy+74*math.sin(math.pi/8+i*math.pi/4):.1f}"
                     for i in range(8))
    body = (
        f'<g clip-path="url(#frame)"><rect width="{w}" height="{h}" fill="url(#bg)"/>'
        f'{rays(cx, cy, 900, 36, .10)}{dust}</g>'
        f'<path d="{stepped(12, 12, w-24, h-24, 22)}" fill="none" stroke="url(#edge)" stroke-width="5"/>'
        f'<path d="{stepped(26, 26, w-52, h-52, 22)}" fill="none" stroke="{GOLD}" stroke-opacity=".6" stroke-width="1.5"/>'
        + "".join(diamond(x, y, 9) for x in (48, w-48) for y in (48, h-48))
        + laurel(cx, cy, 116)
        + f'<polygon points="{octagon}" fill="#0D1117" stroke="url(#edge)" stroke-width="5"/>'
        f'<polygon class="glow" points="{inner}" fill="none" stroke="{PALE}" stroke-width="1.5"/>'
        + text(cx, cy + 25, "AV", 72, weight=800, spacing=-3)
        + f'<text {name} fill="url(#metal)">Aurélio Venturelli</text>'
        f'<g clip-path="url(#name)"><rect class="sheen" y="300" width="220" height="130" fill="url(#light)"/></g>'
        f'<rect x="180" y="424" width="390" height="2" fill="url(#rule)"/>'
        f'<rect x="630" y="424" width="390" height="2" fill="url(#ruleR)"/>{diamond(600, 425, 10)}'
        + text(cx, 472, "Full Stack Engineer · AI Workflows", 34, PALE, 600, 2)
        + text(cx, 512, "React · TypeScript · Node.js · Python", 25, GOLD, 500, 3))
    svg("hero", w, h, "Aurélio Venturelli, Full Stack Engineer", body, defs)


def section(slug, label):
    half = len(label) * 17 + 50
    l, r = 600 - half, 600 + half
    svg(f"section-{slug}", 1200, 96, label,
        f'<path d="{stepped(3, 3, 1194, 90, 10)}" fill="url(#bg)" stroke="url(#edge)" stroke-width="2"/>'
        f'<rect x="50" y="43" width="{l-70}" height="2" fill="url(#rule)"/>'
        f'<rect x="110" y="51" width="{l-130}" height="1" fill="url(#rule)"/>'
        f'<rect x="{r+20}" y="43" width="{l-70}" height="2" fill="url(#ruleR)"/>'
        f'<rect x="{r+20}" y="51" width="{l-130}" height="1" fill="url(#ruleR)"/>'
        + diamond(l, 47, 11) + diamond(r, 47, 11)
        + text(600, 63, label, 46, weight=700, spacing=5))


TRIUMPHS = [
    ("7 days to <24h", "Network-incident detection", "Engineering Brasil"),
    ("~4M rows/day", "0 malformed rows", "Engineering Brasil"),
    ("13,000+", "Students served by a RAG assistant", "Mibbers"),
    ("10,270 to 0 ms", "Mobile blocking time", "Refatorando"),
    ("16 days", "To production, with 503 tests", "Slyng"),
    ("50+ devs", "Mentored, 10+ got job offers", "Refatorando"),
]


def triumphs():
    body = ""
    for i, (value, label, where) in enumerate(TRIUMPHS):
        x, y = 4 + (i % 2) * 604, 4 + (i // 2) * 232
        cx = x + 294
        body += (plate(x, y, 588, 216) + text(cx, y + 92, value, 64, weight=800)
                 + f'<rect x="{cx-150}" y="{y+115}" width="135" height="2" fill="url(#rule)"/>'
                 f'<rect x="{cx+15}" y="{y+115}" width="135" height="2" fill="url(#ruleR)"/>' + diamond(cx, y + 116, 7)
                 + text(cx, y + 153, label, 27, "#FFFFFF", 600) + text(cx, y + 188, where, 24, GOLD, 600, 2))
    svg("triumphs", 1200, 692, "Selected results", body)


def project(slug, name, stack, line1, line2):
    defs = f'<clipPath id="p"><path d="{stepped(4, 4, 1192, 292, 18)}"/></clipPath>'
    svg(f"project-{slug}", 1200, 300, name,
        plate(4, 4, 1192, 292, 18)
        + f'<g clip-path="url(#p)">{rays(600, 330, 800, 30, .07)}'
        f'<rect class="sheen" width="200" height="300" fill="url(#light)" opacity=".12"/></g>'
        + text(600, 100, name, 64, weight=800, spacing=3) + text(600, 146, stack, 27, GOLD, 600, 3)
        + text(600, 204, line1, 31, "#FFFFFF", 600) + text(600, 248, line2, 31, "#FFFFFF", 600), defs)


def button(slug, label):
    svg(f"button-{slug}", 280, 76, label,
        f'<path d="{stepped(2, 2, 276, 72, 7)}" fill="url(#bg)" stroke="url(#edge)" stroke-width="3"/>'
        + diamond(26, 38, 6) + diamond(254, 38, 6) + text(140, 48, label, 29, weight=700, spacing=1))


def footer():
    defs = f'<clipPath id="f"><path d="{stepped(4, 4, 1192, 192, 16)}"/></clipPath>'
    svg("footer", 1200, 200, "Let's build something real",
        plate(4, 4, 1192, 192, 16) + f'<g clip-path="url(#f)">{rays(600, 200, 800, 40, .12)}</g>'
        + text(600, 102, "Let’s build something real", 50, weight=800, spacing=2)
        + text(600, 150, "Brazil · UTC-3 · Remote", 28, PALE, 600, 3), defs)


if __name__ == "__main__":
    hero()
    for slug, label in [("about", "About"), ("triumphs", "Triumphs"), ("career", "Career"), ("arsenal", "Arsenal"),
                        ("masterworks", "Masterworks"), ("honours", "Honours"), ("chronicle", "Chronicle"), ("connect", "Let’s Connect")]:
        section(slug, label)
    triumphs()
    project("orchestrator", "Agent Orchestrator", "TypeScript · LangGraph.js",
            "From a plain-English request to a draft PR.", "Nothing merges without human approval.")
    project("comporta", "Comporta", "Go · k6",
            "LLM gateway with keys, budgets and data masking.", "~1,000 req/s at ~1.7 ms p95 overhead.")
    for slug, label in [("email", "Email"), ("linkedin", "LinkedIn"), ("whatsapp", "WhatsApp"),
                        ("portfolio", "Portfolio")]:
        button(slug, label)
    footer()
