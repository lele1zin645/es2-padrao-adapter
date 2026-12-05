import math, os, sys

W, H = 1280, 720
CREAM = "#F6EBDD"
TILE = "#EADBC6"
TERRA = "#C4552D"
BROWN = "#3B2418"
RED = "#D8402F"
YEL = "#F2C14E"
GREEN = "#4E8B3A"
WOOD = "#A8703F"
WOOD_D = "#7E5130"
BLUE = "#2F5D8C"
PURPLE = "#6B4C9A"
CHAT = "#3FA34D"
SKIN = "#E3A878"
SKIN2 = "#B97B52"
PANTS = "#3A3A4A"


def svg(body, bg=CREAM):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{BROWN}"/></marker>
<marker id="ahw" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#ffffff"/></marker>
<radialGradient id="spot" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#FFF3D6"/><stop offset="0.55" stop-color="#E9C896"/><stop offset="1" stop-color="#3B2418"/></radialGradient>
<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16203A"/><stop offset="1" stop-color="#3A3F66"/></linearGradient>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7A3" stop-opacity="0.9"/><stop offset="1" stop-color="#FFE7A3" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="{bg}"/>
{body}
</svg>'''


def word(t, x=70, y=692, size=58, color=BROWN, anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="Poppins" font-weight="700" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>'


def g(content, x=0, y=0, s=1, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{content}</g>'


# ---------- cenário ----------
def kitchen_bg(floor=600):
    out = [f'<rect x="0" y="0" width="{W}" height="{floor}" fill="{CREAM}"/>']
    for yy in range(40, 380, 48):
        out.append(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="{TILE}" stroke-width="3"/>')
    for i, yy in enumerate(range(40, 380, 48)):
        off = 0 if i % 2 == 0 else 48
        for xx in range(off, W, 96):
            out.append(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{yy+48}" stroke="{TILE}" stroke-width="3"/>')
    out.append(f'<rect x="0" y="{floor}" width="{W}" height="{H-floor}" fill="#D9C2A3"/>')
    out.append(f'<rect x="0" y="{floor}" width="{W}" height="8" fill="#C7AD8B"/>')
    return "".join(out)


def oven(x, y, s=1, fire=True):
    c = f'''<path d="M-150,0 L-150,-120 Q-150,-260 0,-260 Q150,-260 150,-120 L150,0 Z" fill="#B5563A"/>
<g stroke="#9A4630" stroke-width="3" fill="none">
<path d="M-150,-60 L150,-60"/><path d="M-150,-120 L150,-120"/><path d="M-140,-180 L140,-180"/>
<path d="M-60,0 L-60,-60"/><path d="M60,0 L60,-60"/><path d="M0,-60 L0,-120"/><path d="M-100,-120 L-100,-180"/><path d="M100,-120 L100,-180"/>
</g>
<path d="M-80,0 L-80,-70 Q-80,-150 0,-150 Q80,-150 80,-70 L80,0 Z" fill="#2A1A12"/>'''
    if fire:
        c += f'''<path d="M-50,0 Q-55,-40 -30,-60 Q-35,-30 -15,-25 Q-20,-70 10,-95 Q5,-50 30,-40 Q35,-65 50,-70 Q60,-30 50,0 Z" fill="#F08A24"/>
<path d="M-30,0 Q-30,-25 -10,-40 Q-10,-20 5,-18 Q5,-45 22,-55 Q30,-25 30,0 Z" fill="{YEL}"/>'''
    c += '<rect x="-170" y="0" width="340" height="18" rx="4" fill="#8A3E28"/>'
    return g(c, x, y, s)


def counter(x, y, w, h=150, color=WOOD):
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>
<rect x="{x-10}" y="{y-16}" width="{w+20}" height="20" rx="4" fill="{WOOD_D}"/>
<line x1="{x+w/3}" y1="{y+20}" x2="{x+w/3}" y2="{y+h}" stroke="{WOOD_D}" stroke-width="3"/>
<line x1="{x+2*w/3}" y1="{y+20}" x2="{x+2*w/3}" y2="{y+h}" stroke="{WOOD_D}" stroke-width="3"/>'''


def pizza(x, y, r=60, burnt=False):
    if burnt:
        c = f'<circle r="{r}" fill="#3A2416"/><circle r="{r*0.78}" fill="#251710"/>'
        for a in range(0, 360, 70):
            c += f'<circle cx="{r*0.45*math.cos(math.radians(a))}" cy="{r*0.45*math.sin(math.radians(a))}" r="{r*0.12}" fill="#120B07"/>'
        c += f'<path d="M-15,{-r-5} q-20,-25 0,-50 q20,-25 0,-50" stroke="#8E8E8E" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.8"/>'
        c += f'<path d="M20,{-r} q-18,-22 0,-44 q18,-22 0,-44" stroke="#AAAAAA" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.7"/>'
        return g(c, x, y)
    c = f'<circle r="{r}" fill="#E8B86B"/><circle r="{r*0.82}" fill="{RED}"/>'
    for (a, d) in [(10, .5), (100, .55), (200, .45), (290, .5), (150, .15)]:
        c += f'<circle cx="{r*d*math.cos(math.radians(a))}" cy="{r*d*math.sin(math.radians(a))}" r="{r*0.13}" fill="#9E2A1E"/>'
    for (a, d) in [(50, .6), (240, .65), (330, .3), (170, .7), (260, .2)]:
        c += f'<ellipse cx="{r*d*math.cos(math.radians(a))}" cy="{r*d*math.sin(math.radians(a))}" rx="{r*0.14}" ry="{r*0.09}" fill="{YEL}"/>'
    c += f'<path d="M{r*0.2},{-r*0.3} q8,-8 16,0 q-8,8 -16,0" fill="{GREEN}"/>'
    return g(c, x, y)


# ---------- objetos ----------
def comanda(x, y, s=1, rot=0):
    """Formato da casa: sempre igual. Faixa terracota + 3 campos com ícones."""
    c = f'''<rect x="-45" y="-60" width="90" height="120" rx="4" fill="#FFFDF8" stroke="#D8C9B4" stroke-width="2"/>
<rect x="-45" y="-60" width="90" height="16" rx="4" fill="{TERRA}"/>
<circle cx="-30" cy="-28" r="4" fill="none" stroke="{BROWN}" stroke-width="2"/>
<circle cx="-18" cy="-28" r="6" fill="none" stroke="{BROWN}" stroke-width="2"/>
<circle cx="-2" cy="-28" r="8" fill="{BROWN}"/>
<line x1="-45" y1="-14" x2="45" y2="-14" stroke="#E4D7C4" stroke-width="2"/>
<path d="M-34,0 L-14,-6 L-14,6 Z" fill="{YEL}" stroke="{TERRA}" stroke-width="2"/>
<rect x="-4" y="-3" width="36" height="6" rx="3" fill="#BFAE98"/>
<line x1="-45" y1="16" x2="45" y2="16" stroke="#E4D7C4" stroke-width="2"/>
<circle cx="-24" cy="34" r="9" fill="none" stroke="#E8B86B" stroke-width="5"/>
<rect x="-4" y="31" width="26" height="6" rx="3" fill="#BFAE98"/>'''
    return g(c, x, y, s, rot)


def espeto(x, y, s=1, n=4):
    c = f'<rect x="-40" y="0" width="80" height="16" rx="4" fill="{BROWN}"/><line x1="0" y1="0" x2="0" y2="-190" stroke="#8C8C8C" stroke-width="6" stroke-linecap="round"/>'
    for i in range(n):
        c += comanda(0, -40 - i * 30, 0.8, (-8, 6, -3, 9, -5)[i % 5])
    c += '<circle cx="0" cy="-192" r="5" fill="#8C8C8C"/>'
    return g(c, x, y, s)


def phone(x, y, s=1, rot=0, layout=0, notif=False):
    c = f'<rect x="-70" y="-130" width="140" height="260" rx="20" fill="#1C1C24"/><rect x="-60" y="-112" width="120" height="224" rx="8" fill="#F4F7FB"/>'
    c += f'<rect x="-60" y="-112" width="120" height="34" rx="8" fill="{BLUE}"/><rect x="-60" y="-90" width="120" height="12" fill="{BLUE}"/><circle cx="-40" cy="-95" r="9" fill="#ffffff"/>'
    if layout == 0:
        rows = [(-62, [(-50, 18, BLUE), (-28, 18, "#9DB3CC"), (-6, 50, "#C7D3E1")]),
                (-36, [(-50, 30, "#E0A23B"), (-16, 66, "#C7D3E1")]),
                (-10, [(-50, 18, BLUE), (-28, 18, BLUE), (-6, 18, "#9DB3CC"), (16, 34, "#C7D3E1")]),
                (16, [(-50, 100, "#C7D3E1")]),
                (42, [(-50, 44, "#E0A23B"), (0, 50, "#9DB3CC")]),
                (68, [(-50, 18, BLUE), (-28, 78, "#C7D3E1")])]
    else:
        rows = [(-62, [(-50, 100, "#E0A23B")]),
                (-36, [(-50, 46, "#C7D3E1"), (0, 18, BLUE), (22, 28, BLUE)]),
                (-10, [(-50, 18, "#9DB3CC"), (-28, 72, "#C7D3E1")]),
                (16, [(-50, 64, BLUE), (18, 32, "#E0A23B")]),
                (42, [(-50, 100, "#9DB3CC")]),
                (68, [(-50, 30, "#C7D3E1"), (-16, 18, BLUE), (6, 44, "#C7D3E1")])]
    for (yy, blocks) in rows:
        for (xx, ww, col) in blocks:
            c += f'<rect x="{xx}" y="{yy}" width="{ww}" height="14" rx="3" fill="{col}"/>'
    c += '<rect x="-20" y="118" width="40" height="5" rx="2.5" fill="#55555F"/>'
    if notif:
        c += f'<circle cx="62" cy="-122" r="24" fill="{RED}"/><circle cx="62" cy="-122" r="9" fill="#ffffff"/>'
        c += f'<path d="M95,-150 q16,-14 30,0 M100,-170 q26,-24 50,0" stroke="{RED}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return g(c, x, y, s, rot)


def tablet(x, y, s=1, rot=0):
    c = f'<rect x="-120" y="-80" width="240" height="160" rx="14" fill="#2A2A33"/><rect x="-108" y="-68" width="216" height="136" rx="6" fill="#FAF7FD"/>'
    c += f'<rect x="-108" y="-68" width="216" height="26" rx="6" fill="{PURPLE}"/><rect x="-108" y="-50" width="216" height="8" fill="{PURPLE}"/>'
    for i, (xx, yy, ww) in enumerate([(-96, -30, 60), (-28, -30, 110), (-96, -6, 140), (52, -6, 40), (-96, 18, 30), (-58, 18, 150), (-96, 42, 90)]):
        c += f'<rect x="{xx}" y="{yy}" width="{ww}" height="14" rx="4" fill="{"#C9B8E3" if i%2 else "#A58BCB"}"/>'
    c += '<g fill="#FFFFFF" opacity="0.85"><circle cx="70" cy="40" r="9"/><circle cx="84" cy="30" r="6"/><circle cx="-20" cy="50" r="5"/></g>'
    return g(c, x, y, s, rot)


def receipt(x, y, s=1, rot=0):
    pts = "M-40,-150 L40,-150 L40,140 " + " ".join(f"L{40-i*10},{140+(8 if i%2==0 else 0)}" for i in range(1, 9)) + " Z"
    c = f'<path d="{pts}" fill="#FFFFFF" stroke="#D5D5D5" stroke-width="2"/>'
    for i, yy in enumerate(range(-135, 130, 14)):
        ww = [60, 40, 66, 30, 52, 66, 24, 58, 44, 66, 36, 50, 62, 28, 56, 40, 66, 30, 48][i % 19]
        c += f'<rect x="-32" y="{yy}" width="{ww}" height="6" rx="2" fill="#9A9A9A"/>'
    return g(c, x, y, s, rot)


def audio(x, y, s=1, rot=0, color=CHAT):
    c = f'<rect x="-120" y="-40" width="240" height="80" rx="40" fill="{color}"/><path d="M-60,40 L-90,70 L-40,38 Z" fill="{color}"/>'
    c += '<path d="M-92,-16 L-66,0 L-92,16 Z" fill="#FFFFFF"/>'
    for i, h in enumerate([10, 22, 34, 18, 40, 26, 14, 30, 38, 20, 12, 28, 16]):
        c += f'<rect x="{-50+i*12}" y="{-h/2}" width="6" height="{h}" rx="3" fill="#FFFFFF"/>'
    return g(c, x, y, s, rot)


def book(x, y, s=1, rot=0):
    c = f'''<rect x="-90" y="-60" width="180" height="120" rx="6" fill="{BLUE}"/>
<rect x="-80" y="-74" width="170" height="120" rx="4" fill="#FFFFFF" stroke="#CCCCCC" stroke-width="2"/>
<rect x="-90" y="-60" width="180" height="120" rx="6" fill="{BLUE}"/>
<rect x="-90" y="34" width="180" height="40" fill="#F2F2F2" stroke="#CCCCCC" stroke-width="2"/>
<g stroke="#CCCCCC" stroke-width="2"><line x1="-90" y1="44" x2="90" y2="44"/><line x1="-90" y1="54" x2="90" y2="54"/><line x1="-90" y1="64" x2="90" y2="64"/></g>
<rect x="60" y="-80" width="12" height="30" fill="{RED}"/><rect x="30" y="-78" width="12" height="26" fill="{YEL}"/><rect x="0" y="-80" width="12" height="30" fill="{CHAT}"/><rect x="-30" y="-78" width="12" height="26" fill="{PURPLE}"/>
<circle cx="0" cy="-10" r="22" fill="none" stroke="#FFFFFF" stroke-width="6"/><rect x="-6" y="-38" width="12" height="16" fill="#FFFFFF"/>'''
    return g(c, x, y, s, rot)


def box(x, y, s=1, rot=0, x_mark=False):
    c = f'<rect x="-80" y="-18" width="160" height="36" fill="#D9A766" stroke="#B07D3F" stroke-width="3"/><circle cx="0" cy="0" r="10" fill="{RED}"/>'
    if x_mark:
        c += f'<path d="M40,-10 L60,10 M60,-10 L40,10" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    return g(c, x, y, s, rot)


def arrow(x1, y1, x2, y2, color=BROWN, w=8, dash=False, curve=0, marker="ah"):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - curve
    d = f'M{x1},{y1} Q{mx},{my} {x2},{y2}'
    da = ' stroke-dasharray="4 18"' if dash else ''
    return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="none" stroke-linecap="round" marker-end="url(#{marker})"{da}/>'


# ---------- personagens ----------
def person(x, y, s=1, shirt=TERRA, skin=SKIN, hat=None, hair="#2B1B12", mood="ok",
           lh=(-70, -110), rh=(70, -110), apron=False, mustache=False, sweat=False, headphones=False, bun=False):
    c = ''
    c += f'<rect x="-28" y="-95" width="24" height="95" rx="8" fill="{PANTS}"/><rect x="4" y="-95" width="24" height="95" rx="8" fill="{PANTS}"/>'
    c += '<ellipse cx="-18" cy="0" rx="20" ry="9" fill="#1E1E1E"/><ellipse cx="18" cy="0" rx="20" ry="9" fill="#1E1E1E"/>'
    for (sx, (hx, hy)) in [(-42, lh), (42, rh)]:
        c += f'<path d="M{sx},-188 Q{(sx+hx)/2+ (sx/abs(sx))*18},{(-188+hy)/2} {hx},{hy}" stroke="{shirt}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    c += f'<rect x="-48" y="-205" width="96" height="120" rx="26" fill="{shirt}"/>'
    if apron:
        c += '<path d="M-34,-178 L34,-178 L38,-88 L-38,-88 Z" fill="#FFFFFF"/><path d="M-34,-178 Q0,-200 34,-178" stroke="#FFFFFF" stroke-width="5" fill="none"/>'
    for (hx, hy) in [lh, rh]:
        c += f'<circle cx="{hx}" cy="{hy}" r="12" fill="{skin}"/>'
    c += f'<rect x="-10" y="-220" width="20" height="20" fill="{skin}"/>'
    if bun:
        c += f'<circle cx="0" cy="-300" r="20" fill="{hair}"/><path d="M-36,-245 Q-46,-200 -30,-190 L-30,-240 Z" fill="{hair}"/><path d="M36,-245 Q46,-200 30,-190 L30,-240 Z" fill="{hair}"/>'
    c += f'<circle cx="0" cy="-250" r="40" fill="{skin}"/>'
    if hat == "chef":
        c += '<rect x="-34" y="-296" width="68" height="22" rx="4" fill="#FFFFFF" stroke="#E2E2E2" stroke-width="2"/>'
        c += '<circle cx="-24" cy="-312" r="20" fill="#FFFFFF"/><circle cx="0" cy="-322" r="24" fill="#FFFFFF"/><circle cx="24" cy="-312" r="20" fill="#FFFFFF"/>'
    elif hat == "cap":
        c += f'<path d="M-40,-262 Q-40,-298 0,-298 Q40,-298 40,-262 Z" fill="{GREEN}"/><path d="M30,-266 L68,-262 Q70,-256 40,-256 Z" fill="#2E5E22"/>'
    elif hair:
        c += f'<path d="M-40,-255 Q-42,-296 0,-294 Q42,-296 40,-255 Q30,-280 0,-278 Q-30,-280 -40,-255 Z" fill="{hair}"/>'
    if headphones:
        c += f'<path d="M-44,-250 Q-44,-306 0,-306 Q44,-306 44,-250" stroke="#222" stroke-width="8" fill="none"/><rect x="-54" y="-266" width="16" height="32" rx="6" fill="#222"/><rect x="38" y="-266" width="16" height="32" rx="6" fill="#222"/>'
    # olhos e boca
    if mood == "tired":
        c += f'<path d="M-22,-252 L-8,-252 M8,-252 L22,-252" stroke="{BROWN}" stroke-width="4" stroke-linecap="round"/>'
    else:
        c += f'<circle cx="-14" cy="-254" r="5" fill="{BROWN}"/><circle cx="14" cy="-254" r="5" fill="{BROWN}"/>'
    if mood in ("worried", "panic", "tired"):
        c += f'<path d="M-24,-272 L-6,-266 M24,-272 L6,-266" stroke="{BROWN}" stroke-width="4" stroke-linecap="round"/>'
    if mood == "focus":
        c += f'<path d="M-24,-266 L-6,-268 M24,-266 L6,-268" stroke="{BROWN}" stroke-width="4" stroke-linecap="round"/>'
    mouth = {"ok": "M-12,-232 Q0,-226 12,-232", "happy": "M-16,-234 Q0,-216 16,-234",
             "worried": "M-12,-226 Q0,-234 12,-226", "panic": None, "tired": "M-12,-228 L12,-228", "focus": "M-8,-230 L8,-230"}[mood]
    if mood == "panic":
        c += f'<ellipse cx="0" cy="-228" rx="10" ry="12" fill="{BROWN}"/>'
    elif mood == "happy":
        c += f'<path d="{mouth} Z" fill="{BROWN}"/>'
    else:
        c += f'<path d="{mouth}" stroke="{BROWN}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    if mustache:
        c += f'<path d="M-22,-238 Q-12,-246 0,-240 Q12,-246 22,-238 Q12,-232 0,-236 Q-12,-232 -22,-238 Z" fill="#4A3020"/>'
    if sweat:
        c += '<path d="M46,-270 q-8,14 0,18 q8,-4 0,-18 Z" fill="#7FC4F0"/><path d="M-50,-250 q-7,12 0,16 q7,-4 0,-16 Z" fill="#7FC4F0"/>'
    return g(c, x, y, s)


def tonho(x, y, s=1, **kw):
    return person(x, y, s, shirt=TERRA, hat="chef", apron=True, mustache=True, **kw)


def caio(x, y, s=1, **kw):
    return person(x, y, s, shirt="#2F7D6D", skin=SKIN2, hat="cap", **kw)


def bia(x, y, s=1, **kw):
    return person(x, y, s, shirt=PURPLE, skin=SKIN, hair="#5A2E1A", bun=True, **kw)


def pen(x, y, s=1, rot=0):
    return g(f'<rect x="-4" y="-34" width="8" height="40" rx="2" fill="{BLUE}"/><path d="M-4,6 L0,16 L4,6 Z" fill="#333"/>', x, y, s, rot)


# ---------- slides ----------
S = []

# 1 Personagem e cenário: a pizzaria
b = '<rect width="1280" height="720" fill="url(#night)"/>'
b += '<circle cx="1110" cy="110" r="46" fill="#F5E6B8"/><circle cx="1130" cy="96" r="44" fill="#22294A"/>'
for (sx, sy, r) in [(120, 80, 3), (260, 150, 2), (420, 60, 3), (600, 120, 2), (760, 50, 3), (900, 160, 2), (1000, 60, 2), (180, 220, 2), (1220, 220, 3), (680, 200, 2)]:
    b += f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="#FFFFFF" opacity="0.9"/>'
b += '<rect x="0" y="600" width="1280" height="120" fill="#2A2A35"/><rect x="0" y="600" width="1280" height="10" fill="#4A4A58"/>'
b += '<rect x="360" y="230" width="560" height="370" fill="#B5563A"/>'
for yy in range(250, 600, 30):
    b += f'<line x1="360" y1="{yy}" x2="920" y2="{yy}" stroke="#9A4630" stroke-width="2"/>'
b += '<rect x="420" y="150" width="440" height="80" rx="10" fill="#2A1A12"/>'
b += pizza(640, 190, 30)
b += '<circle cx="560" cy="190" r="8" fill="#F2C14E"/><circle cx="720" cy="190" r="8" fill="#F2C14E"/>'
b += '<rect x="340" y="300" width="600" height="20" fill="#7E2E1C"/>'
for i in range(10):
    col = RED if i % 2 == 0 else "#FFF4E2"
    b += f'<path d="M{340+i*60},320 L{400+i*60},320 L{400+i*60},350 Q{370+i*60},375 {340+i*60},350 Z" fill="{col}"/>'
for wx in (400, 760):
    b += f'<rect x="{wx}" y="390" width="120" height="110" rx="6" fill="#FFD989"/><circle cx="{wx+60}" cy="445" r="90" fill="url(#glow)"/>'
    b += f'<line x1="{wx+60}" y1="390" x2="{wx+60}" y2="500" stroke="#7E2E1C" stroke-width="6"/><line x1="{wx}" y1="445" x2="{wx+120}" y2="445" stroke="#7E2E1C" stroke-width="6"/>'
b += '<rect x="580" y="400" width="120" height="200" rx="6" fill="#FFD989"/>'
b += tonho(640, 595, 0.55, mood="happy", lh=(-60, -150), rh=(60, -120))
b += '<rect x="1060" y="300" width="10" height="300" fill="#555"/><circle cx="1065" cy="300" r="22" fill="#FFE7A3"/><circle cx="1065" cy="300" r="70" fill="url(#glow)"/>'
b += '<path d="M120,600 L120,520 Q150,500 180,520 L180,600 Z" fill="#3E5B33"/><circle cx="150" cy="500" r="40" fill="#4E8B3A"/>'
S.append(svg(b))

# 2 Comanda: o sistema da casa
b = kitchen_bg()
b += oven(230, 600, 1.0)
b += tonho(500, 600, 1.0, mood="happy", lh=(-75, -130), rh=(90, -150))
b += counter(620, 450, 380)
b += espeto(720, 434, 1.0, n=4)
b += pizza(880, 405, 46)
b += '<circle cx="1110" cy="250" r="150" fill="#FFFFFF" stroke="#D8C9B4" stroke-width="4"/>'
b += comanda(1110, 250, 2.0, 0)
b += '<path d="M760,250 L960,250" stroke="#D8C9B4" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>'
b += word("Comanda")
S.append(svg(b))

# 3 App: o problema começa
b = kitchen_bg()
b += oven(160, 600, 0.8)
b += tonho(420, 600, 1.0, mood="worried", lh=(-70, -100), rh=(60, -170))
b += f'<circle cx="840" cy="320" r="230" fill="{BLUE}" opacity="0.10"/>'
b += phone(840, 320, 1.5, rot=8, layout=0, notif=True)
b += comanda(560, 300, 1.0, -10)
b += '<path d="M610,300 Q660,260 690,300" stroke="#BBA88E" stroke-width="5" fill="none" stroke-dasharray="2 12" stroke-linecap="round"/>'
b += word("App")
S.append(svg(b))

# 4 O problema piora: caos
b = kitchen_bg()
b += oven(1120, 600, 0.7)
b += phone(200, 200, 0.9, rot=-14, layout=0, notif=True)
b += tablet(1010, 170, 0.9, rot=10)
b += receipt(330, 450, 0.9, rot=12)
b += audio(1020, 400, 0.85, rot=-6)
b += tonho(640, 600, 1.0, mood="panic", sweat=True, lh=(-90, -260), rh=(90, -260))
b += comanda(460, 640, 0.7, -40) + comanda(830, 650, 0.7, 30) + comanda(560, 120, 0.6, 20)
b += pizza(830, 560, 42, burnt=True)
b += '<g fill="#FFFFFF"><circle cx="760" cy="140" r="4"/><circle cx="520" cy="200" r="3"/></g>'
S.append(svg(b))

# 5 Tentativa ingênua: muda a cozinha inteira
b = kitchen_bg()
b += '<rect x="300" y="60" width="680" height="14" fill="#6E6E6E"/>'
b += '<line x1="400" y1="74" x2="400" y2="110" stroke="#6E6E6E" stroke-width="6"/><line x1="880" y1="74" x2="880" y2="110" stroke="#6E6E6E" stroke-width="6"/>'
b += tablet(400, 180, 0.6, 0)
b += phone(640, 190, 0.55, 0, layout=0)
b += audio(880, 170, 0.55, 0)
b += '<path d="M400,228 Q420,300 560,330" stroke="#222" stroke-width="4" fill="none"/><path d="M640,262 Q640,300 610,330" stroke="#222" stroke-width="4" fill="none"/><path d="M880,200 Q850,300 680,330" stroke="#222" stroke-width="4" fill="none"/>'
b += tonho(640, 600, 1.0, mood="focus", headphones=True, lh=(-90, -120), rh=(90, -120))
b += counter(380, 470, 520, 130)
b += book(820, 430, 0.75, 8)
b += receipt(980, 440, 0.6, 18)
b += receipt(250, 430, 0.6, -14)
b += oven(140, 600, 0.55, fire=True)
S.append(svg(b))

# 6 Tentativa ingênua não se sustenta: cada mudança lá fora quebra a cozinha
b = kitchen_bg()
b += phone(250, 300, 1.2, rot=-6, layout=1)
b += f'<g transform="translate(250,300)"><circle r="70" fill="#FFFFFF" opacity="0.92"/><path d="M-36,-8 A38,38 0 1 1 -8,34" stroke="{BLUE}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-56,-12 L-36,-34 L-18,-10 Z" fill="{BLUE}"/></g>'
b += book(560, 560, 0.8, -10)
b += f'<path d="M500,500 L620,620 M620,500 L500,620" stroke="{RED}" stroke-width="14" stroke-linecap="round"/>'
b += tonho(800, 600, 1.0, mood="tired", lh=(-30, -280), rh=(30, -280))
for i in range(5):
    b += box(1080, 580 - i * 38, 0.9, (-3, 4, -2, 5, -4)[i], x_mark=(i % 2 == 0))
b += pizza(1080, 330, 44, burnt=True)
b += word("3")
S.append(svg(b))

# 7 Virada: alguém no balcão
b = '<rect width="1280" height="720" fill="#DCE6F1"/>'
b += '<rect x="0" y="600" width="1280" height="120" fill="#B8C7D9"/>'
b += '<rect x="640" y="0" width="640" height="720" fill="' + CREAM + '"/>'
for yy in range(40, 380, 48):
    b += f'<line x1="640" y1="{yy}" x2="1280" y2="{yy}" stroke="{TILE}" stroke-width="3"/>'
b += '<rect x="640" y="600" width="640" height="120" fill="#D9C2A3"/>'
b += phone(220, 330, 1.1, rot=-8, layout=0, notif=True)
b += audio(250, 120, 0.6, rot=0)
b += caio(640, 600, 1.05, mood="focus", lh=(-80, -170), rh=(80, -140))
b += phone(560, 430, 0.42, rot=-10, layout=0)
b += comanda(722, 456, 0.75, 6)
b += pen(760, 460, 1.0, 30)
b += counter(450, 470, 380, 130, color="#8F5C33")
b += counter(900, 480, 200, 120)
b += espeto(1000, 464, 1.0, n=3)
b += oven(1205, 600, 0.4)
b += word("Balcão")
S.append(svg(b))

# 8 Virada em funcionamento: o fluxo
b = kitchen_bg()
b += phone(140, 330, 0.9, rot=-6, layout=0)
b += caio(440, 600, 0.9, mood="ok", lh=(-70, -150), rh=(70, -150))
b += comanda(510, 450, 0.7, 4)
b += counter(320, 480, 240, 120, color="#8F5C33")
b += counter(650, 490, 140, 110)
b += espeto(720, 474, 1.0, n=4)
b += tonho(940, 600, 1.0, mood="happy", lh=(-80, -150), rh=(110, -140))
b += pizza(1060, 440, 48)
b += oven(1180, 600, 0.5)
b += arrow(230, 320, 360, 320, curve=40)
b += arrow(560, 330, 660, 330, curve=40)
b += arrow(860, 150, 520, 150, curve=-60, dash=True, w=8)
b += arrow(320, 120, 190, 180, curve=-40, dash=True, w=8)
S.append(svg(b))

# 9 Novo canal: mais um no balcão, cozinha igual
b = kitchen_bg()
b += phone(110, 230, 0.7, rot=-6, layout=1)
b += audio(140, 470, 0.6, rot=0, color=CHAT)
b += caio(330, 600, 0.8, mood="ok", lh=(-60, -140), rh=(60, -140))
b += bia(520, 600, 0.8, mood="happy", lh=(-60, -140), rh=(60, -140))
b += f'<circle cx="560" cy="300" r="26" fill="{YEL}"/><path d="M548,300 l8,8 l14,-16" stroke="{BROWN}" stroke-width="5" fill="none" stroke-linecap="round"/>'
b += counter(240, 490, 380, 110, color="#8F5C33")
b += comanda(380, 470, 0.6, -6) + comanda(570, 470, 0.6, 6)
b += arrow(640, 380, 740, 380, curve=30)
b += counter(730, 490, 140, 110)
b += espeto(800, 474, 1.0, n=5)
b += tonho(1020, 600, 1.0, mood="happy", lh=(-80, -150), rh=(80, -150))
b += oven(1190, 600, 0.45)
b += word("Novo")
S.append(svg(b))

# 10 Revelação
b = '<rect width="1280" height="720" fill="url(#spot)"/>'
b += '<ellipse cx="640" cy="560" rx="260" ry="40" fill="#000000" opacity="0.18"/>'
b += caio(640, 560, 1.25, mood="happy", lh=(-120, -200), rh=(120, -200))
b += phone(470, 300, 0.75, rot=-12, layout=0)
b += comanda(810, 300, 1.35, 10)
b += f'<g transform="translate(220,300)"><path d="M0,-70 L60,-35 L60,35 L0,70 L-60,35 L-60,-35 Z" fill="{BLUE}"/></g>'
b += f'<g transform="translate(1060,300)"><circle r="62" fill="{TERRA}"/></g>'
b += word("Adapter", x=640, y=670, size=80, anchor="middle")
S.append(svg(b))

# 11 Software de verdade: integrações
b = '<rect width="1280" height="720" fill="#EEF1F5"/>'
b += f'<rect x="90" y="170" width="330" height="360" rx="28" fill="{BROWN}"/>'
b += '<rect x="140" y="220" width="230" height="150" rx="10" fill="#F6EBDD"/>'
b += f'<path d="M190,300 L220,300 L240,340 L320,340 L335,300 L230,300" stroke="{TERRA}" stroke-width="8" fill="none" stroke-linejoin="round"/><circle cx="250" cy="355" r="9" fill="{TERRA}"/><circle cx="310" cy="355" r="9" fill="{TERRA}"/>'
ys = [230, 350, 470]
shapes = [
    (BLUE, lambda cx, cy, r: f'<path d="M{cx},{cy-r} L{cx+r},{cy+r*0.8} L{cx-r},{cy+r*0.8} Z" fill="{BLUE}"/>'),
    (PURPLE, lambda cx, cy, r: f'<path d="M{cx-r},{cy} L{cx-r/2},{cy-r} L{cx+r/2},{cy-r} L{cx+r},{cy} L{cx+r/2},{cy+r} L{cx-r/2},{cy+r} Z" fill="{PURPLE}"/>'),
    (CHAT, lambda cx, cy, r: f'<rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" rx="6" fill="{CHAT}" transform="rotate(45 {cx} {cy})"/>'),
]
for yy, (col, fn) in zip(ys, shapes):
    b += f'<rect x="420" y="{yy-26}" width="40" height="52" fill="{BROWN}"/><path d="M460,{yy-26} q26,26 0,52 Z" fill="{BROWN}"/>'
    b += f'<rect x="462" y="{yy-34}" width="160" height="68" rx="14" fill="{TERRA}"/>'
    b += f'<path d="M462,{yy-26} q26,26 0,52" fill="#EEF1F5"/>'
    b += fn(662, yy, 26)
    b += f'<line x1="622" y1="{yy}" x2="642" y2="{yy}" stroke="{TERRA}" stroke-width="12"/>'
    b += f'<rect x="880" y="{yy-50}" width="300" height="100" rx="18" fill="{col}" opacity="0.18"/>'
    b += fn(950, yy, 30)
    b += f'<rect x="1000" y="{yy-12}" width="140" height="24" rx="12" fill="{col}" opacity="0.6"/>'
    b += f'<line x1="700" y1="{yy}" x2="915" y2="{yy}" stroke="{col}" stroke-width="6" stroke-dasharray="2 12" stroke-linecap="round"/>'
b += word("Integrações")
S.append(svg(b))

# 12 Moral: quando usar e quando atrapalha
b = '<rect width="1280" height="720" fill="#DCEBDD"/>'
b += '<rect x="0" y="420" width="1280" height="300" fill="#9CC48E"/>'
b += '<path d="M560,720 L600,520 Q640,440 520,330 L470,330 Q560,440 520,520 L440,720 Z" fill="#E7D7B8"/>'
b += '<path d="M720,720 L680,520 Q640,440 780,330 L830,330 Q720,440 780,520 L840,720 Z" fill="#E7D7B8"/>'
b += '<rect x="632" y="300" width="16" height="300" fill="#7E5130"/>'
b += f'<path d="M520,330 L630,330 L630,380 L520,380 L495,355 Z" fill="{WOOD}"/><path d="M650,350 L770,350 L795,375 L770,400 L650,400 Z" fill="{WOOD}"/>'
b += caio(330, 420, 0.55, mood="happy", lh=(-50, -120), rh=(50, -120))
b += f'<rect x="210" y="400" width="240" height="60" fill="#8F5C33"/>'
b += phone(230, 360, 0.35, 0) + comanda(430, 360, 0.6, 0)
for i in range(6):
    b += f'<rect x="{900+(-1)**i*8}" y="{340-i*40}" width="220" height="34" rx="6" fill="{["#8F5C33", TERRA, BLUE, PURPLE, CHAT, "#8F5C33"][i]}" transform="rotate({(-1)**i*4} 1010 {357-i*40})"/>'
b += '<path d="M880,330 C840,280 1180,250 1140,180 C1110,120 880,160 900,90 M1150,330 C1200,260 860,230 900,140" stroke="#333" stroke-width="5" fill="none"/>'
b += word("Quando?")
S.append(svg(b))

# 13 Créditos
b = f'<rect width="1280" height="720" fill="{BROWN}"/>'
b += comanda(1080, 250, 2.2, 8)
b += f'<text x="100" y="250" font-family="Poppins" font-weight="700" font-size="58" fill="#F6EBDD">Leandro Drago Lemes</text>'
b += f'<text x="100" y="320" font-family="Poppins" font-size="30" fill="#E8B86B">Engenharia de Software II · Padrão Adapter</text>'
b += f'<text x="100" y="370" font-family="Poppins" font-size="26" fill="#CDB9A2">UniSenac Pelotas · 2026</text>'
b += f'<text x="100" y="500" font-family="Poppins" font-size="28" fill="#F6EBDD">github.com/lele1zin645/es2-padrao-adapter</text>'
S.append(svg(b))

os.makedirs("out", exist_ok=True)
for i, s in enumerate(S, 1):
    with open(f"out/slide{i:02d}.svg", "w") as f:
        f.write(s)
print(len(S))
