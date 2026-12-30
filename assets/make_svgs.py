"""Generate the animated SVGs (light + dark) used by the ArfanCodes profile README.

Run:  python assets/make_svgs.py assets
Every image gets a -light and a -dark file; the README picks one with <picture>.
"""
import sys, pathlib
from xml.sax.saxutils import escape

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    # Slate blue taken from the profile photo background (#566a83 at the top to #0f1f39 at the bottom)
    "light": dict(ink="#1f2328", muted="#56627a", faint="#c9d3e1", cell="#e8edf4", card="#f8fafc", accent="#0b6aa8", gold="#b7791f"),
    "dark":  dict(ink="#e6edf3", muted="#97a3b8", faint="#2f3d56", cell="#1a2538", card="#0f1828", accent="#5ec8ff", gold="#e3b341"),
}
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
REDUCE = "@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} {extra} }}"


def svg(w, h, label, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<style>\ntext {{ font-family: {FONT}; }}\n{style}\n</style>\n{body}\n</svg>\n')


# ---------------------------------------------------------------- header
LINES = [
    "Full stack developer. TypeScript, Python, React, Azure",
    "Worked on StaffLy and Shadan Office, both in daily use",
    "Four hackathon podiums. Final year IT at MJCET, Hyderabad",
]
CYCLE = 12


def header(t):
    n, pct = len(LINES), 100 / len(LINES)
    body, styles = [], []
    for i, text in enumerate(LINES):
        a, b = i * pct, (i + 1) * pct
        first = f"0% {{ opacity: 1; }}" if i == 0 else f"0%, {a:.2f}% {{ opacity: 0; }} {a + .01:.2f}% {{ opacity: 1; }}"
        styles.append(
            f"@keyframes show{i} {{ {first} {b - 2:.2f}% {{ opacity: 1; }} {b:.2f}%, 100% {{ opacity: 0; }} }}\n"
            f"@keyframes type{i} {{ 0%, {a:.2f}% {{ transform: scaleX(0); }} {a + pct * .35:.2f}%, 100% {{ transform: scaleX(1); }} }}\n"
            f".v{i} {{ animation: show{i} {CYCLE}s linear infinite; }} .k{i} {{ animation: type{i} {CYCLE}s steps(30, end) infinite; }}")
        body.append(f'<clipPath id="cp{i}"><rect class="clip k{i}" x="8" y="118" width="640" height="40"/></clipPath>'
                    f'<g class="ln v{i}" clip-path="url(#cp{i})"><text x="8" y="146" class="sub">{escape(text)}</text></g>')

    cols, rows, size, gap = 9, 5, 13, 5
    for r in range(rows):
        for c in range(cols):
            d = ((c * 7 + r * 13) % 23) / 23 * 5.5
            on = (c * 5 + r * 3) % 7 != 0
            body.append(f'<rect class="cell{" on" if on else ""}" style="animation-delay:{d:.2f}s" '
                        f'x="{712 + c * (size + gap)}" y="{52 + r * (size + gap)}" width="{size}" height="{size}" rx="3"/>')

    style = f"""
.name {{ font-size: 46px; font-weight: 700; fill: {t['ink']}; letter-spacing: -1px; }}
.sub  {{ font-size: 21px; fill: {t['muted']}; }}
.rule {{ stroke: {t['accent']}; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 120; animation: draw 1.1s .2s ease-out backwards; }}
.base {{ stroke: {t['faint']}; stroke-width: 1; }}
.ln {{ opacity: 0; }} .v0 {{ opacity: 1; }}
.clip {{ transform-box: fill-box; transform-origin: left; }}
.cell {{ fill: {t['cell']}; }}
.cell.on {{ animation: punch 7s ease-out infinite; }}
@keyframes draw {{ from {{ stroke-dashoffset: 120; }} to {{ stroke-dashoffset: 0; }} }}
@keyframes punch {{ 0%, 8% {{ fill: {t['cell']}; }} 14%, 82% {{ fill: {t['accent']}; }} 100% {{ fill: {t['cell']}; }} }}
{chr(10).join(styles)}
""" + REDUCE.format(extra=f".v0 {{ opacity: 1; }} .rule {{ stroke-dashoffset: 0; }} .cell.on {{ fill: {t['accent']}; }}")
    return svg(880, 200, "Mohammed Arfan. " + LINES[0], style,
               f'<text x="8" y="86" class="name">Mohammed Arfan</text>\n'
               f'<line class="rule" x1="10" y1="108" x2="130" y2="108"/>\n'
               + "\n".join(body) +
               f'\n<line class="base" x1="8" y1="186" x2="872" y2="186"/>')


# ---------------------------------------------------------------- project cards
# Each card has a small line drawing that loops: a hint of what the project does.
GLYPHS = {
    # seedling growing out of salty ground
    "seedling": """
<path class="g draw" style="--len:60" d="M32 58 V30"/>
<path class="g draw d1" style="--len:50" d="M32 40 C20 40 14 32 14 22 C26 22 32 30 32 40"/>
<path class="g draw d2" style="--len:50" d="M32 32 C44 32 50 24 50 14 C38 14 32 22 32 32"/>
<path class="g" d="M10 58 H54"/>
<rect class="salt s1" x="14" y="61" width="5" height="5" transform="rotate(45 16.5 63.5)"/>
<rect class="salt s2" x="30" y="62" width="4" height="4" transform="rotate(45 32 64)"/>
<rect class="salt s3" x="44" y="61" width="5" height="5" transform="rotate(45 46.5 63.5)"/>""",
    # clock with a sweeping hand, then a tick
    "clock": """
<circle class="g" cx="32" cy="34" r="24"/>
<line class="g hand" x1="32" y1="34" x2="32" y2="18"/>
<line class="g" x1="32" y1="34" x2="42" y2="34"/>
<path class="g draw tick" style="--len:30" d="M44 52 l6 6 l12 -14"/>""",
    # a spending line that draws, ending in a dot
    "chart": """
<path class="g" d="M6 58 H60" />
<polyline class="g draw" style="--len:90" points="8,50 20,40 30,44 42,26 56,18"/>
<circle class="dot endp" cx="56" cy="18" r="4"/>""",
    # order steps: placed, cooking, ready
    "steps": """
<line class="g" x1="12" y1="34" x2="52" y2="34"/>
<circle class="step st1" cx="12" cy="34" r="7"/>
<circle class="step st2" cx="32" cy="34" r="7"/>
<circle class="step st3" cx="52" cy="34" r="7"/>""",
    # map pin with a ripple
    "pin": """
<ellipse class="ripple" cx="32" cy="56" rx="6" ry="2.5"/>
<path class="g" d="M32 54 C22 40 18 34 18 26 a14 14 0 0 1 28 0 c0 8 -4 14 -14 28z"/>
<circle class="g" cx="32" cy="26" r="5"/>""",
    # a certificate: lines write in, then a seal
    "doc": """
<path class="g" d="M14 8 H42 L52 18 V58 H14z"/>
<path class="g" d="M42 8 V18 H52"/>
<path class="g draw" style="--len:26" d="M21 26 H45"/>
<path class="g draw d1" style="--len:26" d="M21 34 H45"/>
<path class="g draw d2" style="--len:16" d="M21 42 H35"/>
<circle class="seal" cx="44" cy="50" r="6"/>""",
    # rolling wave
    "wave": """
<clipPath id="wv"><rect x="4" y="10" width="56" height="50"/></clipPath>
<g clip-path="url(#wv)"><path class="g wave" d="M-56 40 q14 -14 28 0 t28 0 t28 0 t28 0 t28 0"/>
<path class="g wave w2" d="M-56 52 q14 -10 28 0 t28 0 t28 0 t28 0 t28 0"/></g>
<path class="g" d="M20 26 q8 -10 20 -4 q-4 4 -8 4z"/>""",
}

CARDS_ALL = [
    dict(slug="lavan-mitra", glyph="seedling", award="3rd place, DATANYX'26", name="Lavan Mitra",
         desc=["Voice-first crop advice for salt-affected farms,", "in 11 Indian languages, with ML yield estimates"],
         stack="Python · scikit-learn · Sarvam AI · Azure"),
    dict(slug="staffly", glyph="clock", award="In production", name="StaffLy",
         desc=["Attendance and leave for schools and colleges,", "running daily on biometric devices"],
         stack="TypeScript · React · Node · Azure SQL"),
    dict(slug="peso", glyph="chart", award="2nd place, DataNyx 2025", name="Peso",
         desc=["Personal finance app with AI risk scores", "and budget predictions from spending"],
         stack="React Native · Expo · Supabase · Prisma"),
    dict(slug="shadan-office", glyph="doc", award="In daily use", name="Shadan Office",
         desc=["Office system for a women's degree college:", "admissions, fees, results, certificates, NAAC"],
         stack="TypeScript · React · Electron · Azure SQL"),
]
ORDER = ["lavan-mitra", "staffly", "shadan-office", "peso"]
CARDS = sorted(CARDS_ALL, key=lambda c: ORDER.index(c["slug"]))


def card(c, t):
    w, h = 430, 200
    award_fill = t["gold"] if c.get("win") else t["accent"]
    style = f"""
.frame {{ fill: {t['card']}; stroke: {t['faint']}; stroke-width: 1.2; }}
.aw   {{ font-size: 13px; font-weight: 600; fill: {award_fill}; }}
.nm   {{ font-size: 26px; font-weight: 700; fill: {t['ink']}; letter-spacing: -.4px; }}
.ds   {{ font-size: 14.5px; fill: {t['muted']}; }}
.st   {{ font-size: 13px; fill: {t['ink']}; opacity: .8; }}
.sep  {{ stroke: {t['faint']}; }}
.g    {{ fill: none; stroke: {t['accent']}; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
.draw {{ stroke-dasharray: var(--len); stroke-dashoffset: var(--len); animation: draw 5s ease-in-out infinite; }}
.d1 {{ animation-delay: .5s; }} .d2 {{ animation-delay: .9s; }} .tick {{ animation-delay: 1.4s; }}
@keyframes draw {{ 0% {{ stroke-dashoffset: var(--len); }} 30%, 85% {{ stroke-dashoffset: 0; }} 100% {{ stroke-dashoffset: var(--len); }} }}
.salt {{ fill: {t['faint']}; animation: blink 3s ease-in-out infinite; }} .s2 {{ animation-delay: .6s; }} .s3 {{ animation-delay: 1.2s; }}
@keyframes blink {{ 0%, 100% {{ opacity: .3; }} 50% {{ opacity: 1; }} }}
.seal {{ fill: {t['accent']}; opacity: 0; animation: pop 5s ease-in-out infinite; animation-delay: .6s; }}
.hand {{ transform-origin: 32px 34px; animation: spin 5s linear infinite; }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
.dot {{ fill: {t['accent']}; }}
.endp {{ opacity: 0; animation: pop 5s ease-in-out infinite; }}
@keyframes pop {{ 0%, 28% {{ opacity: 0; }} 34%, 85% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
.step {{ fill: {t['card']}; stroke: {t['accent']}; stroke-width: 2.2; animation: fillstep 4.5s step-end infinite; }}
.st2 {{ animation-delay: .9s; }} .st3 {{ animation-delay: 1.8s; }}
@keyframes fillstep {{ 0% {{ fill: {t['accent']}; }} 70% {{ fill: {t['card']}; }} }}
.ripple {{ fill: none; stroke: {t['accent']}; stroke-width: 1.5; transform-origin: 32px 56px; animation: ripple 2.4s ease-out infinite; }}
@keyframes ripple {{ from {{ transform: scale(.6); opacity: 1; }} to {{ transform: scale(3.2); opacity: 0; }} }}
.wave {{ animation: roll 3s linear infinite; }} .w2 {{ animation-duration: 4.5s; opacity: .6; }}
@keyframes roll {{ to {{ transform: translateX(56px); }} }}
""" + REDUCE.format(extra=".draw { stroke-dashoffset: 0; } .endp, .seal { opacity: 1; } .step { fill: " + t['accent'] + "; }")
    win_mark = ""
    if c.get("win"):
        # small trophy before the award text
        win_mark = (f'<path transform="translate(24 22)" fill="none" stroke="{t["gold"]}" stroke-width="1.6" stroke-linejoin="round" '
                    f'd="M3 0 h8 v4 a4 4 0 0 1 -8 0z M0 1 h3 M11 1 h3 M0 1 a3 3 0 0 0 3 4 M14 1 a3 3 0 0 1 -3 4 M7 8 v3 M4 12 h6"/>')
    ax = 44 if c.get("win") else 24
    body = f"""<rect class="frame" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10"/>
{win_mark}<text x="{ax}" y="33" class="aw">{escape(c['award'])}</text>
<text x="24" y="72" class="nm">{escape(c['name'])}</text>
<text x="24" y="102" class="ds">{escape(c['desc'][0])}</text>
<text x="24" y="122" class="ds">{escape(c['desc'][1])}</text>
<line class="sep" x1="24" y1="146" x2="{w - 24}" y2="146"/>
<text x="24" y="174" class="st">{escape(c['stack'])}</text>
<g transform="translate({w - 88} 14)">{GLYPHS[c['glyph']]}</g>"""
    return svg(w, h, f"{c['name']}: {' '.join(c['desc'])}", style, body)


# ---------------------------------------------------------------- toolbox
STACK = [
    ("Cloud security", ["Azure", "Bicep IaC", "GitHub Actions", "RBAC", "JWT auth", "Audit logging", "Firewall rules"]),
    ("Development", ["C", "Python", "TypeScript", "React", "React Native", "Node.js", "SQL"]),
]


def toolbox(t):
    row_h, x0 = 42, (132 if any(l for l, _ in STACK) else 8)
    h = row_h * len(STACK) + 8
    body, k = [], 0
    for r, (label, items) in enumerate(STACK):
        y = 8 + r * row_h
        body.append(f'<text x="8" y="{y + 21}" class="lb">{label}</text>')
        x = x0
        for it in items:
            cw = len(it) * 7.3 + 26
            body.append(f'<g class="chip" style="animation-delay:{k * .04:.2f}s">'
                        f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="30" rx="15"/>'
                        f'<text x="{x + cw / 2:.1f}" y="{y + 20}" text-anchor="middle">{escape(it)}</text></g>')
            x += cw + 8
            k += 1
    style = f"""
.lb {{ font-size: 14px; font-weight: 600; fill: {t['muted']}; }}
.chip rect {{ fill: {t['cell']}; stroke: {t['faint']}; stroke-width: 1; }}
.chip text {{ font-size: 13.5px; fill: {t['ink']}; }}
.chip {{ animation: in .5s ease-out backwards; }}
@keyframes in {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
""" + REDUCE.format(extra=".chip { opacity: 1; }")
    return svg(880, h, "Toolbox: " + ", ".join(x for _, i in STACK for x in i), style, "\n".join(body))


# ---------------------------------------------------------------- wins timeline
WINS = [
    # event, organiser, date, project, place
    ("Envisage", "IEEE CIS", "Jul 2025", "SwiftBytes", 2),
    ("DataNyx", "AWS Cloud Club", "Nov 2025", "Peso", 2),
    ("HackPrix Season 3", "Lords Institute (LIET)", "Jun 2026", "", 2),
    ("DATANYX'26", "MJCET", "Nov 2026", "Lavan Mitra", 3),
]


PLACE = {1: "Winner", 2: "2nd place", 3: "3rd place"}


def wins(t):
    """A podium: one block per hackathon, height by place, medal on top. A win, if any, is the tallest."""
    w, h, ground = 880, 290, 248
    n = len(WINS)
    gap = 18
    bw = (w - 16 - gap * (n - 1)) / n
    silver, silver_ink = ("#aab4bf", "#1f2328")
    body = []
    for i, (event, org, date, proj, place) in enumerate(WINS):
        win = place == 1
        bh = 176 if win else 124
        x = 8 + i * (bw + gap)
        top = ground - bh
        cx = x + bw / 2
        d = 0.25 + i * 0.3
        medal = t["gold"] if win else (silver if place == 2 else "#c08457")
        cls = "blk win" if win else "blk"
        body.append(f'<g class="rise" style="animation-delay:{d:.2f}s">'
                    f'<rect class="{cls}" x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="6"/>'
                    f'<text x="{x + 16:.1f}" y="{top + 32}" class="ev{" wev" if win else ""}">{escape(event)}</text>'
                    f'<text x="{x + 16:.1f}" y="{top + 52}" class="org">{escape(org)}</text>'
                    + (f'<text x="{x + 16:.1f}" y="{ground - 18}" class="pj">{escape(proj)}</text>' if proj else "")
                    + '</g>')
        my = top - 30
        ring = (f'<circle class="pulse" cx="{cx:.1f}" cy="{my}" r="19"/>' if win else "")
        body.append(f'<g class="drop" style="animation-delay:{d + .45:.2f}s">'
                    f'<path d="M{cx - 11:.1f} {my - 30} L{cx - 4:.1f} {my - 12} L{cx + 4:.1f} {my - 12} L{cx + 11:.1f} {my - 30}z" class="ribbon"/>'
                    f'{ring}<circle cx="{cx:.1f}" cy="{my}" r="19" fill="{medal}"/>'
                    f'<circle cx="{cx:.1f}" cy="{my}" r="14" fill="none" stroke="{t["card"]}" stroke-opacity=".55" stroke-width="1.5"/>'
                    f'<text x="{cx:.1f}" y="{my + 6.5}" text-anchor="middle" class="num" fill="{silver_ink if not win else "#1f2328"}">{place}</text>'
                    '</g>')
        body.append(f'<text x="{x + 2:.1f}" y="{ground + 26}" class="dt{" wdt" if win else ""}" style="animation-delay:{d:.2f}s">'
                    f'{PLACE[place]} · {date}</text>')
        if win:
            body.append(f'<path class="trophy" transform="translate({x + bw / 2 - 21:.1f} {top + 72}) scale(3)" '
                        'd="M3 0 h8 v4 a4 4 0 0 1 -8 0z M0 1 h3 M11 1 h3 M0 1 a3 3 0 0 0 3 4 M14 1 a3 3 0 0 1 -3 4 M7 8 v3 M4 12 h6"/>')
            # a little confetti over the winner, looping
            for k in range(9):
                fx = x + 18 + k * (bw - 36) / 8
                col = [t["gold"], t["accent"], silver][k % 3]
                body.append(f'<rect class="conf" style="animation-delay:{k * .37:.2f}s;animation-duration:{2.6 + (k % 4) * .35:.2f}s" '
                            f'x="{fx:.1f}" y="-10" width="5" height="9" rx="1" fill="{col}"/>')
    body.append(f'<line class="ground" x1="8" y1="{ground}" x2="{w - 8}" y2="{ground}"/>')
    style = f"""
.blk {{ fill: {t['cell']}; stroke: {t['faint']}; stroke-width: 1.2; }}
.blk.win {{ fill: {t['gold']}; fill-opacity: .14; stroke: {t['gold']}; }}
.ev  {{ font-size: 17px; font-weight: 700; fill: {t['ink']}; }}
.wev {{ fill: {t['gold']}; }}
.org {{ font-size: 13px; fill: {t['muted']}; }}
.pj  {{ font-size: 13.5px; font-weight: 600; fill: {t['ink']}; }}
.dt  {{ font-size: 13px; fill: {t['muted']}; animation: fade .6s ease-out backwards; }}
.num {{ font-size: 18px; font-weight: 800; }}
.trophy {{ fill: none; stroke: {t['gold']}; stroke-width: .8; stroke-linejoin: round; stroke-linecap: round; opacity: .9; }}
.wdt {{ fill: {t['gold']}; font-weight: 700; }}
.ribbon {{ fill: {t['accent']}; opacity: .85; }}
.ground {{ stroke: {t['faint']}; stroke-width: 2; }}
.rise {{ transform-box: fill-box; transform-origin: 50% 100%; animation: rise .7s cubic-bezier(.2,.8,.2,1) backwards; }}
.drop {{ animation: drop .7s cubic-bezier(.3,1.5,.5,1) backwards; }}
.pulse {{ fill: none; stroke: {t['gold']}; stroke-width: 2; transform-box: fill-box; transform-origin: center; animation: pulse 2.4s 2.4s ease-out infinite; opacity: 0; }}
.conf {{ opacity: 0; animation-name: fall; animation-timing-function: linear; animation-iteration-count: infinite; }}
@keyframes rise  {{ from {{ transform: scaleY(0); }} to {{ transform: scaleY(1); }} }}
@keyframes drop  {{ from {{ transform: translateY(-60px); opacity: 0; }} to {{ transform: none; opacity: 1; }} }}
@keyframes fade  {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@keyframes pulse {{ from {{ transform: scale(1); opacity: .9; }} to {{ transform: scale(1.9); opacity: 0; }} }}
@keyframes fall  {{ 0% {{ transform: translateY(0) rotate(0deg); opacity: 0; }} 10% {{ opacity: 1; }} 70% {{ opacity: 1; }} 100% {{ transform: translateY(66px) rotate(300deg); opacity: 0; }} }}
""" + REDUCE.format(extra="")
    label = "Hackathons: " + "; ".join(f"{PLACE[p]}, {e} ({o}), {d}" + (f", with {pj}" if pj else "") for e, o, d, pj, p in WINS)
    return svg(w, h, label, style, "\n".join(body))



EDU = dict(degree="B.E. Information Technology",
           college="Muffakham Jah College of Engineering and Technology",
           place="Hyderabad, India",
           grad="May 2027")


def education(t):
    w, h = 880, 132
    style = f"""
.frame {{ fill: {t['card']}; stroke: {t['faint']}; stroke-width: 1.2; }}
.dg  {{ font-size: 22px; font-weight: 700; fill: {t['ink']}; letter-spacing: -.3px; }}
.cl  {{ font-size: 15px; fill: {t['ink']}; opacity: .85; }}
.pl  {{ font-size: 13px; fill: {t['muted']}; }}
.lb  {{ font-size: 13px; fill: {t['muted']}; }}
.gr  {{ font-size: 24px; font-weight: 700; fill: {t['accent']}; }}
.sep {{ stroke: {t['faint']}; }}
.g   {{ fill: none; stroke: {t['accent']}; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
.tassel {{ transform-box: view-box; transform-origin: 66px 50px; animation: swing 3.2s ease-in-out infinite; }}
@keyframes swing {{ 0%, 100% {{ transform: rotate(-10deg); }} 50% {{ transform: rotate(12deg); }} }}
""" + REDUCE.format(extra="")
    body = f"""<rect class="frame" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10"/>
<g transform="translate(0 6)">
<path class="g" d="M20 50 L50 36 L80 50 L50 64 Z"/>
<path class="g" d="M32 56 V72 C40 80 60 80 68 72 V56"/>
<g class="tassel"><path class="g" d="M66 50 V72"/><circle cx="66" cy="75" r="3" fill="{t['accent']}"/></g>
</g>
<text x="108" y="50" class="dg">{escape(EDU['degree'])}</text>
<text x="108" y="76" class="cl">{escape(EDU['college'])}</text>
<text x="108" y="98" class="pl">{escape(EDU['place'])}</text>
<line class="sep" x1="{w - 210}" y1="28" x2="{w - 210}" y2="{h - 28}"/>
<text x="{w - 186}" y="56" class="lb">Expected graduation</text>
<text x="{w - 186}" y="88" class="gr">{escape(EDU['grad'])}</text>"""
    return svg(w, h, f"Education: {EDU['degree']}, {EDU['college']}, {EDU['place']}. Expected graduation {EDU['grad']}.", style, body)

for name, t in THEMES.items():
    (OUT / f"header-{name}.svg").write_text(header(t), encoding="utf-8")
    (OUT / f"toolbox-{name}.svg").write_text(toolbox(t), encoding="utf-8")
    (OUT / f"wins-{name}.svg").write_text(wins(t), encoding="utf-8")
    (OUT / f"education-{name}.svg").write_text(education(t), encoding="utf-8")
    for c in CARDS:
        (OUT / f"card-{c['slug']}-{name}.svg").write_text(card(c, t), encoding="utf-8")
for old in OUT.glob("staffly-flow-*.svg"):
    old.unlink()
print("ok", len(list(OUT.glob("*.svg"))), "svgs")
