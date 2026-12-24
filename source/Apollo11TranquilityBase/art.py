"""Everything drawn in Apollo 11: Tranquility Base. The photographs come from moon.py."""
import base64, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))

def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0', '0') if abs(v) < .05 else f'{v:.1f}'.rstrip('0').rstrip('.')
def pts(p): return ' '.join(f'{n(x)},{n(y)}' for x, y in p)
def poly(p, fill, extra=''): return f'<polygon points="{pts(p)}" fill="{fill}"{extra}/>'
def line(p, col, w, extra=''): return f'<polyline points="{pts(p)}" fill="none" stroke="{col}" stroke-width="{n(w)}"{extra}/>'
def rect(x, y, w, h, fill, extra=''): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"{extra}/>'
def disc(x, y, r, fill, extra=''): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}"{extra}/>'
def oval(x, y, a, b, fill, extra=''): return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(a)}" ry="{n(b)}" fill="{fill}"{extra}/>'
def grad(kind, id, stops, extra=''): return f'<{kind}Gradient id="{id}"{extra}>' + ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops) + f'</{kind}Gradient>'
def svg(w, h, body, defs='', extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}>' + (f'<defs>{defs}</defs>' if defs else '') + body + '</svg>'
def plate(name):
    with open(os.path.join(HERE, 'plates', name + '.jpg'), 'rb') as f: return 'data:image/jpeg;base64,' + base64.b64encode(f.read()).decode()

# --- Lettering: single strokes, as cut with a drafting template -------------------------
# Each letter sits on a grid 4 wide and 6 high.

L = dict(A='06 02 20 42 46|04 44', B='03 33 44 45 36 06 00 30 41 42 33', C='41 30 10 01 05 16 36 45', D='00 06 26 44 42 20 00', E='40 00 06 46|03 33', F='40 00 06|03 33', G='41 30 10 01 05 16 36 45 43 23', H='00 06|40 46|03 43', I='00 06',
         J='40 45 36 16 05', K='00 06|40 03 46', L='00 06 46', M='06 00 23 40 46', N='06 00 46 40', O='10 30 41 45 36 16 05 01 10', P='06 00 30 41 42 33 03', Q='10 30 41 45 36 16 05 01 10|34 46', R='06 00 30 41 42 33 03|23 46', S='41 30 10 01 02 13 33 44 45 36 16 05',
         T='00 40|20 26', U='00 05 16 36 45 40', V='00 26 40', W='00 16 23 36 40', X='00 46|40 06', Y='00 23 40|23 26', Z='00 40 06 46', **{'0': '10 30 41 45 36 16 05 01 10', '1': '01 10 16', '2': '01 10 30 41 42 06 46', '3': '00 40 22 33 44 45 36 16 05',
         '4': '36 30 04 44', '5': '40 00 02 32 43 45 36 06', '6': '30 03 05 16 36 45 44 33 03', '7': '00 40 16', '8': '13 02 01 10 30 41 42 33 13 04 05 16 36 45 44 33', '9': '43 13 02 01 10 30 41 43 16', '-': '03 43', '.': '16 26', ' ': ''})
def letter(text, x, y, size, col, w=None, extra=''):
    k = size / 6; d = ''
    for ch in text:
        for run in L[ch].split('|'):
            p = run.split()
            if p: d += 'M' + 'L'.join(f'{n(x + int(q[0]) * k)} {n(y + int(q[1]) * k)}' for q in p)
        x += k * (1.9 if ch == 'I' else 2.9 if ch == '1' else 5.9)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{n(w or size * .13)}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def wide(text, size): return sum(size / 6 * (1.9 if c == 'I' else 2.9 if c == '1' else 5.9) for c in text) - size / 6 * 1.9

# --- The lunar module, from the front. Ground is y = 0; the sun is on the left. ----------

FOIL = ['#4A2E0B', '#7A4E14', '#A9731F', '#D39B36', '#EFC567', '#FBE6A6']
def foil(p, rnd, lo, hi, step=15):
    """Crumpled gold film: a sheet of small triangles, no two at the same angle."""
    xs = [q[0] for q in p]; ys = [q[1] for q in p]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); g = {}
    nx, ny = max(1, round((x1 - x0) / step)), max(1, round((y1 - y0) / step)); o = poly(p, FOIL[(lo + hi) // 2])
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = p                                         # corners: top left, top right, bottom right, bottom left
    def at(i, j):
        if (i, j) not in g:
            u, v = i / nx, j / ny
            if 0 < i < nx: u += (rnd.random() - .5) * .8 / nx
            if 0 < j < ny: v += (rnd.random() - .5) * .8 / ny
            g[i, j] = ((ax * (1 - u) + bx * u) * (1 - v) + (dx * (1 - u) + cx * u) * v, (ay * (1 - u) + by * u) * (1 - v) + (dy * (1 - u) + cy * u) * v)
        return g[i, j]
    for i in range(nx):
        for j in range(ny):
            for t in ((at(i, j), at(i + 1, j), at(i, j + 1)), (at(i + 1, j), at(i + 1, j + 1), at(i, j + 1))): o += poly(t, FOIL[min(5, max(0, rnd.randint(lo, hi) - (rnd.random() < .16) * 2))])
    return o

def strut(a, b, w, light='#D8B25C', dark='#4A3310'):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy); nx, ny = -dy / d * w / 2, dx / d * w / 2
    if nx > 0: nx, ny = -nx, -ny
    return poly([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)], dark) + poly([(a[0] + nx, a[1] + ny), (b[0] + nx, b[1] + ny), b, a], light)

def quad(x, y, s):
    """One cluster of four small thrusters."""
    o = ''
    for dx, dy in ((0, -1), (0, 1), (s, 0)): o += poly([(x + dx * 4 - dy * 2, y + dy * 4 - dx * 2), (x + dx * 4 + dy * 2, y + dy * 4 + dx * 2), (x + dx * 15 + dy * 5.5, y + dy * 15 + dx * 5.5), (x + dx * 15 - dy * 5.5, y + dy * 15 - dx * 5.5)], '#C9C7C0' if s < 0 else '#5A5A58')
    return rect(x - 6, y - 6, 12, 12, '#8B8A86' if s < 0 else '#2C2C2C') + o

def lm(sil=False):
    r = random.Random(11); o = ''
    if True:                                                                             # far leg and engine
        o += strut((0, -84), (12, -20), 5, '#6B5222', '#2A1D09') + oval(12, -17, 20, 4.5, '#5F4A20') + poly([(-20, -78), (20, -78), (36, -40), (-36, -40)], '#191817') + poly([(-20, -78), (-6, -78), (-18, -40), (-36, -40)], '#4C4A46') + oval(0, -40, 36, 5, '#0A0A0A')
    for s in (-1, 1):                                                                    # side legs
        lo, hi = ('#E9C978', '#6B4A18') if s < 0 else ('#8A6A2C', '#2B1D08')
        o += strut((s * 84, -88), (s * 178, -46), 5, lo, hi) + strut((s * 104, -86), (s * 178, -46), 4, lo, hi) + strut((s * 112, -146), (s * 206, -10), 11, lo, hi) + strut((s * 176, -53), (s * 206, -10), 7, '#D9D7D0' if s < 0 else '#77756F', '#4b4a47')
        o += poly([(s * 206 - 27, -9), (s * 206 + 27, -9), (s * 206 + 16, 1), (s * 206 - 16, 1)], FOIL[1]) + oval(s * 206, -9, 27, 6, FOIL[4] if s < 0 else FOIL[2])
    o += foil([(-122, -146), (-76, -152), (-76, -78), (-122, -84)], r, 3, 5) + foil([(-76, -152), (76, -152), (76, -78), (-76, -78)], r, 1, 4) + foil([(76, -152), (122, -146), (122, -84), (76, -78)], r, 0, 1)
    o += rect(-122, -87, 244, 4, '#2A1D09', ' opacity=".6"') + rect(-62, -136, 26, 34, '#17140F') + rect(-62, -136, 26, 2, FOIL[4]) + rect(38, -138, 28, 40, '#D8D6CF') + rect(38, -138, 28, 40, '#000', ' opacity=".28"')
    o += poly([(-104, -152), (104, -152), (92, -160), (-92, -160)], '#201C15')
    # cabin: two unequal tanks at the sides, then the faceted front
    o += poly([(-66, -228), (-112, -226), (-140, -200), (-130, -168), (-66, -160)], '#D9D8D2') + poly([(-66, -228), (-88, -227), (-96, -196), (-90, -163), (-66, -160)], '#B9B8B2') + poly([(66, -226), (104, -224), (118, -198), (108, -166), (66, -160)], '#2F2F30') + poly([(66, -226), (82, -225), (90, -196), (84, -163), (66, -160)], '#474747')
    o += poly([(-62, -160), (-72, -214), (-54, -262), (-30, -286), (-12, -286), (-16, -160)], '#C8C7C1') + poly([(-16, -160), (-12, -286), (12, -286), (16, -160)], '#8E8E8B') + poly([(16, -160), (12, -286), (30, -286), (54, -262), (72, -214), (62, -160)], '#4B4B4C')
    o += poly([(-72, -214), (-62, -160), (-44, -160), (-50, -208)], '#E6E5DF') + poly([(-54, -262), (-30, -286), (-26, -256), (-48, -246)], '#DEDDD7') + poly([(54, -262), (30, -286), (26, -256), (48, -246)], '#3A3A3B') + poly([(72, -214), (62, -160), (46, -160), (52, -208)], '#29292A')
    o += rect(-20, -206, 40, 42, '#6C6C6A', ' rx="5"') + rect(-17, -203, 34, 36, '#A9A8A3', ' rx="4"') + disc(9, -186, 3, '#3a3a3a')
    for s in (-1, 1): o += poly([(s * 48, -243), (s * 15, -239), (s * 26, -212)], '#8B8A85' if s < 0 else '#2a2a2a') + poly([(s * 44, -240), (s * 19, -237), (s * 27, -217)], '#0B1016') + (poly([(-44, -240), (-34, -239), (-31, -225)], '#51606E') if s < 0 else '')
    o += poly([(-34, -286), (34, -286), (24, -304), (-24, -304)], '#7D7D7A') + poly([(-34, -286), (-8, -286), (-6, -304), (-24, -304)], '#D2D1CB') + rect(-22, -309, 44, 5, '#3c3c3c')
    o += strut((0, -304), (0, -322), 4, '#ccc', '#444') + oval(-2, -326, 18, 13, '#E3E2DC', ' transform="rotate(-14 -2 -326)"') + oval(1, -325, 13, 9, '#77766F', ' transform="rotate(-14 1 -325)"')
    o += strut((56, -262), (104, -300), 4, '#aaa', '#333') + disc(110, -308, 21, '#CFCEC8') + oval(113, -307, 16, 18, '#6A6963') + strut((110, -308), (124, -316), 2, '#eee', '#444')
    o += line([(-56, -262), (-86, -330)], '#DDDCD6', 1.6) + line([(60, -264), (70, -338)], '#8c8c88', 1.6)
    o += strut((-100, -226), (-128, -240), 4, '#bbb', '#333') + quad(-132, -243, -1) + strut((96, -224), (124, -240), 4, '#777', '#222') + quad(128, -243, 1)
    # porch and front leg, with its ladder
    o += poly([(-34, -160), (34, -160), (42, -150), (-42, -150)], '#C9A24B') + rect(-42, -150, 84, 4, '#5A3E12') + strut((-9, -146), (-14, -20), 6) + strut((9, -146), (14, -20), 6, '#9A7730', '#33230A')
    for k in range(9): y = -138 + k * 12.4; o += line([(-10 - k * .5, y), (10 + k * .5, y)], '#E7D8AE', 2.2)
    o += poly([(-28, 9), (28, 9), (17, 20), (-17, 20)], FOIL[1]) + oval(0, 9, 28, 6.5, FOIL[4]) + strut((0, -24), (0, 9), 9, '#E9C978', '#6B4A18')
    return o

def lm_shape():
    """Just its outline, for shadows."""
    o = ''.join(poly([(s * 112, -148), (s * 122, -140), (s * 214, -6), (s * 200, -6)], '#000') + rect(s * 206 - 27, -10, 54, 11, '#000') + poly([(s * 84, -90), (s * 178, -49), (s * 178, -43), (s * 84, -82)], '#000') for s in (-1, 1))
    return o + ''.join(poly(p, '#000') for p in ([(-122, -146), (-76, -152), (76, -152), (122, -146), (122, -84), (76, -78), (-76, -78), (-122, -84)], [(-20, -80), (20, -80), (36, -40), (-36, -40)], [(-140, -200), (-112, -226), (-72, -230), (-54, -262), (-30, -286), (-24, -309), (24, -309), (30, -286), (54, -262), (72, -228), (104, -224), (118, -198), (108, -150), (-130, -150)], [(-7, -150), (7, -150), (12, 10), (-12, 10)])) + disc(110, -308, 21, '#000') + oval(-2, -326, 18, 13, '#000') + rect(-146, -256, 22, 28, '#000') + rect(118, -256, 22, 28, '#000') + line([(56, -262), (110, -308)], '#000', 5) + line([(-56, -262), (-86, -330)], '#000', 3) + oval(0, 10, 28, 7, '#000')

def astronaut():
    """1.8 metres, against a lunar module of 7."""
    w, m, d = '#EDECE7', '#A6A5A0', '#4A4A49'
    o = poly([(-13, -36), (-3, -36), (-3, -4), (-15, -4)], w) + poly([(2, -36), (13, -36), (14, -4), (3, -4)], m) + poly([(-17, -6), (-2, -6), (-1, 1), (-19, 1)], d) + poly([(2, -6), (15, -6), (17, 1), (2, 1)], '#2b2b2b')
    o += rect(4, -72, 15, 34, m, ' rx="3"') + rect(12, -72, 7, 34, d, ' rx="2"') + f'<rect x="-15" y="-66" width="26" height="33" rx="7" fill="{w}"/>' + poly([(3, -65), (11, -60), (11, -36), (3, -34)], m) + rect(-9, -56, 11, 9, '#8d8c87') + line([(-13, -60), (-22, -48), (-19, -36)], w, 8, ' stroke-linecap="round" stroke-linejoin="round"') + line([(8, -60), (17, -51), (14, -38)], m, 7, ' stroke-linecap="round" stroke-linejoin="round"')
    return o + disc(-1, -75, 10.5, w) + oval(-3, -75, 8.2, 7.4, '#8A5F16') + oval(-5, -77, 5, 4, '#F2CF7E') + rect(-15, -38, 26, 3, '#77766f')

def flag():
    """Held out by a rod along the top, because nothing here will ever move it."""
    W, H = 92, 54; o = line([(0, 0), (0, -132)], '#E8E7E2', 2.6) + line([(0, -131), (W + 2, -131)], '#CFCEC9', 1.6)
    fold = lambda x, y: (x, -130 + y + 2.2 * math.sin(x / 7.5) * (y / H) + (x / W) * 1.5)
    strip = lambda x0, x1, y0, y1: [fold(x0 + (x1 - x0) * i / 12, y0) for i in range(13)] + [fold(x1 - (x1 - x0) * i / 12, y1) for i in range(13)]
    for k in range(13): o += poly(strip(0, W, H * k / 13, H * (k + 1) / 13), '#B3262E' if k % 2 == 0 else '#EFEEE9')
    o += poly(strip(0, W * .4, 0, H * 7 / 13), '#23356B')
    for j in range(5):
        for i in range(6): x, y = fold(3.6 + i * 6 + (j % 2) * 1.6, 3.4 + j * 5.6); o += disc(x, y, .95, '#fff')
    for x in range(4, W, 12): o += poly(strip(x, x + 5, 0, H), '#000', ' opacity=".16"')
    return o

def earth(x, y, r, id='e'):
    """The only blue for a quarter of a million miles."""
    o = disc(x, y, r * 1.5, f'url(#{id}h)') + f'<g clip-path="url(#{id}c)">' + disc(x, y, r, f'url(#{id})')
    for lx, ly, a, b, rot in ((-.35, -.3, .34, .2, 30), (-.1, .22, .22, .34, 10), (.3, -.45, .3, .13, -15)): o += oval(x + lx * r, y + ly * r, a * r, b * r, '#A08A55', f' opacity=".6" filter="url(#{id}l)" transform="rotate({rot} {n(x + lx * r)} {n(y + ly * r)})"')
    o += f'<g transform="rotate(-24 {n(x)} {n(y)})"><rect x="{n(x - r * 1.5)}" y="{n(y - r * 1.5)}" width="{n(r * 3)}" height="{n(r * 3)}" filter="url(#{id}w)"/></g>' + oval(x, y + r * .97, r * .6, r * .13, '#fff', ' opacity=".9"')
    o += f'<path d="M{n(x + r * .25)} {n(y - r * 1.05)}A{n(r * 1.25)} {n(r * 1.25)} 0 0 1 {n(x + r * .1)} {n(y + r * 1.05)}L{n(x + r * 1.3)} {n(y + r * 1.1)}V{n(y - r * 1.1)}Z" fill="#000" opacity=".86"/></g>'
    d = grad('radial', id, ((0, '#6FB2F2', 1), (.55, '#2467B8', 1), (1, '#0B2F6E', 1)), ' cx=".34" cy=".36" r=".8"') + grad('radial', id + 'h', ((.62, '#6FB2F2', .5), (1, '#6FB2F2', 0))) + f'<filter id="{id}l"><feGaussianBlur stdDeviation="{n(r * .05)}"/></filter><filter id="{id}w" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency="{1.1 / r:.4f} {2.7 / r:.4f}" numOctaves="5" seed="12"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 4.6 0 0 0 -2.15"/></filter>' + f'<clipPath id="{id}c"><circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/></clipPath>'
    return o, d

def cross(x, y, s, col, w=1.1): return f'<path d="M{n(x - s)} {n(y)}h{n(2 * s)}M{n(x)} {n(y - s)}v{n(2 * s)}" stroke="{col}" stroke-width="{n(w)}"/>'

def base():
    """New tab. The photograph, with everything that was left there."""
    k = 1.2; gx, gy = 560, 806; e, d = earth(1196, 150, 30)
    o = f'<image href="{plate("base")}" width="1600" height="1000"/>' + e
    o += f'<g opacity=".93"><g transform="matrix({k} 0 {-3.1 * k} {-.13 * k} {gx} {gy})">{lm_shape()}</g><g transform="matrix(1 0 -3.1 -.1 1012 858)"><rect x="-15" y="-86" width="30" height="86" rx="9"/></g><g transform="matrix(1 0 -3.1 -.1 908 842)"><path d="M-1 0V-132H92V-78H1V0Z"/></g></g>'
    o += f'<g transform="translate({gx} {gy}) scale({k})">{lm()}</g><g transform="translate(908 842)">{flag()}</g><g transform="translate(1012 858) scale(1.02)">{astronaut()}</g>'
    for i in range(1, 6):
        for j in range(1, 4): c = i == 3 and j == 2; o += cross(i * 1600 / 6, j * 250, 15 if c else 9, '#000' if j == 3 else '#3b3d40', 1.6)
    return svg(1600, 1000, o, d)

def reseau(col, s=190):
    """The crosses etched on the glass plate of the Hasselblads."""
    return svg(s, s, cross(s / 2, s / 2, 8, col, 1.3))

def shadow():
    """Seen from the window in the last hundred feet: our own shadow, and the dust starting to move."""
    r = random.Random(8); o = ''
    for i in range(150):
        a = r.uniform(-1, 1) * 1.15 + (math.pi if i % 2 else 0); d0 = r.uniform(360, 760); d1 = d0 + r.uniform(60, 260); w = r.uniform(.8, 5); q = lambda d, t: (800 + math.cos(a + t) * d, 560 + math.sin(a + t) * d * .7)
        o += poly([q(d0, 0), q((d0 + d1) / 2, w / d1), q(d1, 0), q((d0 + d1) / 2, -w / d1)], '#EDECE6', f' opacity="{r.uniform(.12, .5):.2f}"')
    return svg(1600, 1000, f'<g opacity=".88" transform="translate(1330 520) rotate(64) scale(.86 1.25)">{lm_shape()}</g>' + o)

# --- Page and instruments -------------------------------------------------------------------------

def ruler(c):
    """The timeline down the side of a flight plan sheet: ticks each minute, blocks each quarter hour."""
    o = rect(27, 0, 1.2, 240, c['rule'])
    for i in range(20): o += rect(27 - (13 if i % 10 == 0 else 9 if i % 5 == 0 else 5), i * 12 + .4, 13 if i % 10 == 0 else 9 if i % 5 == 0 else 5, 1.1, c['tick'])
    return svg(36, 240, o + rect(29.5, 60, 4, 60, c['tick']) + rect(29.5, 180, 4, 60, c['tick']))

def craft(flame=True):
    """Small enough for the status bar: 30 x 34, flame included."""
    o = poly([(9, 3), (12, 1), (18, 1), (21, 3), (22, 9), (8, 9)], '#F1F1EC') + poly([(16, 1), (18, 1), (21, 3), (22, 9), (16, 9)], '#A9AAAB') + poly([(10.5, 4), (13.6, 4.4), (12, 7)], '#111') + poly([(19.5, 4), (16.4, 4.4), (18, 7)], '#111') + rect(7, 10, 16, 6.5, '#D9A441') + rect(16, 10, 7, 6.5, '#8C6420')
    for s in (-1, 1): o += line([(15 + s * 7, 11), (15 + s * 12.4, 20.4)], '#D9A441', 1.5) + line([(15 + s * 6, 16), (15 + s * 11, 18)], '#8C6420', 1) + rect(15 + s * 12.4 - 2.6, 20.2, 5.2, 1.5, '#F1D28A')
    return svg(30, 34, o + poly([(13, 16.5), (17, 16.5), (18, 19), (12, 19)], '#77797c') + (poly([(12.6, 19.6), (17.4, 19.6), (15, 33)], '#8FC2FF', ' opacity=".85"') + poly([(13.8, 19.6), (16.2, 19.6), (15, 27)], '#fff') if flame else ''))

def scope():
    """The ground under it, end to end, 150 wide."""
    r = random.Random(4); p = [(0, 34)]; y = 29.5
    for x in range(0, 151, 5): y = min(32, max(27.5, y + r.uniform(-1.5, 1.5))) if x < 112 else 30; p.append((x, y))
    o = ''.join(rect(x, 4, .8, 27, '#7CF2A4', ' opacity=".16"') for x in range(15, 150, 15)) + ''.join(rect(0, y, 150, .8, '#7CF2A4', ' opacity=".16"') for y in (10, 20))
    return svg(150, 34, o + poly(p + [(150, 34)], '#7CF2A4', ' opacity=".28"') + line(p[1:], '#7CF2A4', 1.2))

def quindar(col):
    """The beep at each end of a transmission: silence, a burst of tone, silence."""
    p = [(x / 2, 12 - math.sin((x / 2 - 450) * 1.05) * 8.5 * min(1, max(0, (62 - abs(x / 2 - 450)) / 14))) for x in range(770, 1031)]
    return svg(900, 24, line([(0, 12), (385, 12)], col, 1.4) + line(p, col, 1.4) + line([(515, 12), (900, 12)], col, 1.4))

POLL = ['RETRO', 'FIDO', 'GUIDO', 'CONTROL', 'TELCOM', 'GNC', 'EECOM', 'SURGEON']
def poll(lit):
    """The round of the room before landing. Every desk answers in turn."""
    o = ''; w = 700 / len(POLL)
    for i, t in enumerate(POLL):
        x = i * w + 3; bg, ink = ('#8FE8AC', '#0A1A10') if lit else ('#23272B', '#8E959C')
        o += rect(x, 4, w - 6, 30, '#000', ' rx="2"') + rect(x + 1.5, 5.5, w - 9, 27, bg, ' rx="1.5"') + (rect(x + 1.5, 5.5, w - 9, 12, '#fff', ' opacity=".28" rx="1.5"') if lit else '')
        o += letter(t, x + (w - 6 - wide(t, 7.4)) / 2, 9.5, 7.4, ink, 1.15) + letter('GO' if lit else '- -', x + (w - 6 - wide('GO' if lit else '- -', 7)) / 2, 21.5, 7, ink, 1.3)
    return svg(700, 38, o)

def legend(w=106):
    """What the numbers are: program and altitude in feet."""
    return svg(w, 34, letter('PROG', 7, 4.5, 6, '#8FCBA4', 1) + letter('ALT FT', 42, 4.5, 6, '#8FCBA4', 1))
def lamp(text, bg, ink):
    """One small light on the panel."""
    w = wide(text, 7) + 10; return svg(round(w), 13, rect(0, 0, w, 13, bg, ' rx="1.5"') + letter(text, 5, 3, 7, ink, 1.35))
def bullet(): return svg(12, 12, cross(6, 6, 5, '#000', 1.9))
def check(): return svg(20, 20, line([(4, 10.6), (8.3, 15), (16.2, 5)], '#000', 2.7))

# --- Charts -----------------------------------------------------------------------------------------------

STARS = {   # right ascension (hours), declination (degrees), brightness
    'ORION': ([(5.92, 7.4, 3), (5.42, 6.35, 2), (5.53, -.3, 2), (5.6, -1.2, 2.3), (5.68, -1.94, 2), (5.8, -9.67, 2), (5.24, -8.2, 3.4)], '0-1-2-3-4-0 4-5-6-2', (6, 'RIGEL')),
    'CAS': ([(.15, 59.15, 2), (.675, 56.5, 2.2), (.945, 60.7, 2.4), (1.43, 60.2, 1.8), (1.91, 63.7, 1.5)], '0-1-2-3-4', (2, 'NAVI')),
    'SCO': ([(16.49, -26.4, 3.2), (16.09, -19.8, 2), (16, -22.6, 2.1), (15.98, -26.1, 1.8), (16.84, -34.3, 2), (16.86, -38, 1.7), (16.9, -42.4, 1.7), (17.2, -43.2, 1.7), (17.62, -43, 2), (17.79, -40.1, 1.6), (17.71, -39, 1.8), (17.56, -37.1, 2.7)], '1-2-3 2-0-4-5-6-7-8-9-10-11', (0, 'ANTARES'))}
def constellations(c, w=360, h=660):
    """Three the crew steered by. NAVI is Gus Grissom's middle name spelled backwards; it stayed on the chart for him."""
    o = ''
    for (name, (st, links, (li, lab))), (ox, oy, k) in zip(STARS.items(), ((235, 110, 5.4), (110, 330, 6.4), (235, 530, 4.4))):
        ra0, de0 = sum(s[0] for s in st) / len(st), sum(s[1] for s in st) / len(st); q = [(ox - (s[0] - ra0) * 15 * math.cos(math.radians(de0)) * k, oy - (s[1] - de0) * k) for s in st]
        for run in links.split():
            idx = [int(i) for i in run.split('-')]; o += ''.join(line([(q[a][0] + (q[b][0] - q[a][0]) * .1, q[a][1] + (q[b][1] - q[a][1]) * .1), (q[b][0] - (q[b][0] - q[a][0]) * .1, q[b][1] - (q[b][1] - q[a][1]) * .1)], c['link'], .8) for a, b in zip(idx, idx[1:]))
        o += ''.join(disc(x, y, s[2] * .62, c['star']) for (x, y), s in zip(q, st)) + letter(lab, q[li][0] + (-wide(lab, 6) - 8 if name == 'SCO' else 7), q[li][1] - (3 if name == 'SCO' else 9), 6, c['link'], .9)
    return svg(w, h, o)
def field(c, seed=6, count=95, w=360, h=720):
    r = random.Random(seed); return svg(w, h, ''.join(disc(r.uniform(4, w - 4), r.uniform(4, h - 4), .35 + .75 * r.random() ** 3, c['star'], f' opacity="{r.uniform(.25, .8):.2f}"') for _ in range(count)))

def trajectory(c):
    """Out and back: the figure of eight, with a tick for every ten hours."""
    ex, mx, y = 330, 1300, 500; e, d = earth(ex, y, 74, 't')
    def path(t):                                                                                    # 0..1: out, round the back, and home
        a = t * 2 * math.pi; c0 = math.cos(a); return (ex + mx) / 2 - c0 * (587 + 28 * c0), y + 150 * math.sin(2 * a) * (1.15 + .25 * c0)
    q = [path(i / 240) for i in range(241)]; o = ''
    for k in range(1, 6): o += f'<circle cx="{mx}" cy="{y}" r="{k * 74}" fill="none" stroke="{c["chart"]}" stroke-width="1" opacity="{.75 - k * .11:.2f}"' + (' stroke-dasharray="3 6"' if k > 2 else '') + '/>'
    o += ''.join(line([(mx + math.cos(a) * 82, y + math.sin(a) * 82), (mx + math.cos(a) * 370, y + math.sin(a) * 370)], c['chart'], 1, ' opacity=".28"') for a in (i * math.pi / 6 for i in range(12)))
    o += line(q[:121], c['path'], 1.8) + line(q[120:], c['path'], 1.5, ' stroke-dasharray="7 6"')
    for i in range(12, 240, 12): (x0, y0), (x1, y1) = q[i - 1], q[i + 1]; D = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / D * 6, (x1 - x0) / D * 6; o += line([(q[i][0] - nx, q[i][1] - ny), (q[i][0] + nx, q[i][1] + ny)], c['path'], 1.3)
    o += f'<g clip-path="url(#mc)"><image href="{plate("disc")}" x="{mx - 130}" y="{y - 70}" width="240" height="160" preserveAspectRatio="xMidYMid slice"/><circle cx="{mx + 34}" cy="{y + 8}" r="78" fill="none" stroke="#000" stroke-width="44" opacity=".45"/></g>'
    d += f'<clipPath id="mc"><circle cx="{mx}" cy="{y}" r="58"/></clipPath>'
    o += letter('TLI', ex + 150, y + 206, 11, c['path'], 1.2) + letter('LOI', mx - 30, y - 172, 11, c['path'], 1.2) + letter('TEI', mx - 30, y + 160, 11, c['path'], 1.2) + letter('SPLASHDOWN', ex + 110, y - 218, 11, c['path'], 1.2)
    return svg(1600, 1000, o + e, d)
