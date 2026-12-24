"""Everything drawn in Abyssal Span. All of it is cut with burin.py: no outlines, only strokes."""
import math
from burin import lerp, clamp, smooth, noise, wave, spline, limb, path, stroke, Form, engrave

DARK = dict(night=False, ink=True, void='#08070A', mid='#150D0D', glow='#FF6A1F', cuts=['#353B43', '#424850', '#5E5049', '#8A4C2E', '#BE5A22', '#E98038'], beam='#0C0B0E', steel='#AEBBC8')
LIGHT = dict(ink=False, void='#D3D8DC', mid='#EBDDD0', glow='#F58A3C', cuts=['#7F8991', '#838A90', '#968475', '#AC7556', '#C36C3A', '#C05518'], beam='#C6CDD2', steel='#333B44')

def svg(w, h, body, defs='', fit=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{fit}>' + (f'<defs>{defs}</defs>' if defs else '') + body + '</svg>'
def cut(d, fill, extra=''): return f'<path transform="scale(.1)" fill="{fill}"{extra} d="{d}"/>' if d else ''
def stops(*s): return ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in s)

# --- The abyss, looking straight down ------------------------------------------------
# A shaft of ruined arcades. s is distance from the point where every wall meets, which
# always sits behind the middle of the note; 1 is the rim nearest the reader.

VX, VY = 800, 560
TIERS = [1.34, 1.05, .84, .67, .54, .43, .34]

def rim(count):
    q = spline([(-800, -430), (-690, -600), (0, -640), (690, -600), (800, -430), (820, 0), (800, 430), (690, 600), (0, 640), (-690, 600), (-800, 430), (-820, 0)], True, 6)
    L = [0]
    for a, b in zip(q, q[1:] + q[:1]): L.append(L[-1] + math.dist(a, b))
    out, j = [], 0
    for i in range(count):
        t = L[-1] * i / count
        while L[j + 1] < t: j += 1
        a, b = q[j], q[(j + 1) % len(q)]; f = (t - L[j]) / (L[j + 1] - L[j]); out.append((lerp(a[0], b[0], f), lerp(a[1], b[1], f)))
    return out

def masonry(t, s, bays=46):
    """Light on the wall at bay-position t and distance s: (brightness, is it a lit window)."""
    for k in range(len(TIERS) - 1):
        if s > TIERS[k + 1]: break
    v = (TIERS[k] - s) / (TIERS[k] - TIERS[k + 1]); b = t * bays + k * .5; bay = math.floor(b); u = b - bay - .5
    ruin = wave(t * 19, 40 + k); low = lerp(.25, 1, smooth(1.2, .5, s))
    if v < .07 + ruin * .05: return (1.0 * low + .12) * (1 if ruin < .8 else .3), False     # the walkway's edge
    if v < .19: return .05, False                                                      # its shadow
    if ruin > .73: return low * .6 * wave(b * 5 + v * 7, k) * (1 - v * .5), False              # fallen in
    top = .36 + 2.6 * u * u
    if abs(u) < .29 and v > top:
        if noise(bay, k, 7) > .86 and abs(u) < .2: return smooth(top + .12, 1, v) * lerp(.55, .95, smooth(1.1, .6, s)), True
        return (.75 * low if u > .22 else 0), False                                      # the arch, with one lit reveal
    if abs(u) < .33 and v > top - .06: return low * .95, False
    course = (v * 9) % 1
    return low * (.5 + .22 * noise(int(v * 9), int(b * 5), k)) * (.45 if course < .16 else 1) * lerp(.75, 1.1, u + .5), False

def abyss(c):
    N = 1500; Q = rim(N); lines = [''] * 6; warm = ''
    s = 1.3
    while s > .36:
        P, W, X = [], [], []
        k = int(clamp((1.02 - s) / .1, 0, 5))
        for i in range(N + 1):
            t = i / N; q = Q[i % N]
            tier = next((j for j in range(len(TIERS) - 1) if s > TIERS[j + 1]), 5)
            e = s * (1 + .05 * (wave(t * 26, tier) - .5) + .012 * (wave(t * 160, tier + 9) - .5))
            x, y = VX + q[0] * s, VY + q[1] * s; P.append((x, y))
            if not (-10 < x < 1610 and -10 < y < 1010) or abs(x - VX) < 300: W.append(0); X.append(0); continue
            m, w = masonry(t, e)
            g = 7.2 * math.sqrt(s) * .5
            if c['ink']: W.append(0 if w else m * g * .78); X.append(m * g * .95 if w else 0)
            else:
                shade = 1 - m if m > .02 else 1.0
                W.append(0 if w else clamp(shade, 0, 1) ** 1.5 * g * lerp(.86, .62, smooth(1, .5, s))); X.append(m * g * .8 if w else 0)
        lines[k] += stroke(P, W, .22, .5); warm += stroke(P, X, .22, .5); s -= .0088 * math.sqrt(s)
    body = '<rect width="1600" height="1000" fill="url(#d)"/>' + ''.join(cut(l, c['cuts'][i]) for i, l in enumerate(lines)) + cut(warm, c['cuts'][5])
    for a, b, w, seed in (((-40, 905), (1640, 742), 17, 3), ((-40, 240), (1640, 432), 11, 8)): body += crossing(a, b, w, seed, c)
    body += '<rect width="1600" height="1000" fill="url(#g)"/>'
    d = f'<radialGradient id="d" gradientUnits="userSpaceOnUse" cx="{VX}" cy="{VY}" r="900">' + stops((0, c['mid'], 1), (.5, c['mid'], 1), (1, c['void'], 1)) + '</radialGradient>'
    a = .42 if c['ink'] else .34
    d += f'<radialGradient id="g" gradientUnits="userSpaceOnUse" cx="{VX}" cy="{VY}" r="760" gradientTransform="translate(0 -110) scale(1 1.2)">' + stops((0, c['glow'], a), (.42, c['glow'], a * .8), (.68, c['glow'], a * .22), (1, c['glow'], 0)) + '</radialGradient>'
    return svg(1600, 1000, body, d)

def crossing(a, b, w, seed, c):
    """Another causeway, a long way down. It gives the drop its scale."""
    n = 90; L, R = [], []
    for i in range(n + 1):
        t = i / n; x, y = lerp(a[0], b[0], t), lerp(a[1], b[1], t) + math.sin(t * math.pi) * 14; h = w * (.82 + .3 * wave(t * 40, seed))
        L.append((x, y - h)); R.append((x, y + w * (.82 + .3 * wave(t * 37, seed + 1))))
    o = cut(path([(x, y + 13) for x, y in L] + [(x, y + 16) for x, y in R[::-1]]), '#000' if c['ink'] else '#59616A', ' opacity=".55"') + cut(path(L + R[::-1]), c['beam'])
    d = ''
    for j in range(5):
        f = (j + .5) / 5; P = [(lerp(p[0], q[0], f), lerp(p[1], q[1], f)) for p, q in zip(L, R)]
        d += stroke(P, [w * (.16 if j in (0, 4) else .07) * (.35 + wave(i * .8, seed + j)) * (1.5 if j == 0 else 1) for i in range(n + 1)], .2, .3)
    return o + cut(d, c['steel'], ' opacity=".7"')

# --- The demon ---------------------------------------------------------------------------
# Built back to front from separate forms, each cut in its own direction. The fire is
# inside it and below it, so the light always comes from underneath.

COAL, EMBER, HOT, WHITE = '#0A0708', '#D9551A', '#FF9A4D', '#FFE0B0'

def flip(p, cx=400): return [(2 * cx - q[0],) + tuple(q[1:]) for q in p]

def tatter(p, seed, bite=26, step=26):
    """Tear the edge of a wing."""
    out = []
    for i, (x, y) in enumerate(p):
        out.append((x, y))
    q = []; acc = 0
    for (ax, ay), (bx, by) in zip(out, out[1:]):
        L = math.dist((ax, ay), (bx, by)); m = max(1, int(L / step)); nx, ny = -(by - ay) / (L or 1), (bx - ax) / (L or 1)
        for j in range(m):
            f = j / m; acc += 1; d = bite * noise(acc, seed) * (1 if acc % 2 else -.25); q.append((lerp(ax, bx, f) + nx * d, lerp(ay, by, f) + ny * d))
    return q + [out[-1]]

def demon():
    """(silhouette parts, front to back order reversed). Canvas 800 x 900, chest at 400,400."""
    parts = []
    def add(poly, angle, gap, light=(0, 1), soft=20, col=EMBER, amb=.0, width=None, bend=0): parts.append((poly, angle, gap, light, soft, col, amb, width or gap * .46, bend))
    # wings: arm bone, then torn membrane hung from it
    for side in (0, 1):
        f = (lambda p: flip(p)) if side else (lambda p: p)
        top = spline([(372, 340), (300, 250), (215, 170), (120, 60), (62, 8)], step=20)
        low = tatter(spline([(62, 8), (28, 130), (12, 250), (2, 372)], step=24), 3 + side, 18) + tatter(spline([(2, 372), (58, 330), (88, 352), (92, 470)], step=20), 5 + side, 20) + tatter(spline([(92, 470), (142, 408), (182, 420), (196, 545)], step=20), 9 + side, 22) + tatter(spline([(196, 545), (240, 470), (300, 460), (372, 470)], step=20), 12 + side, 18)
        add(f(top + low), .95 if not side else math.pi - .95, 7.5, (0, 1), 90, '#A8431A', .24, 2.6, 30)
        for tip, w in (((2, 372), 6), ((92, 470), 6), ((196, 545), 6)): add(f(limb([(215, 170, 9), (lerp(215, tip[0], .5) - 16, lerp(170, tip[1], .5) - 10, w), (tip[0], tip[1], .5)])), .2, 5, (.6 if not side else -.6, .8), 9, EMBER)
        add(f(limb([(372, 350, 22), (300, 252, 17), (215, 168, 15), (120, 60, 9), (56, -6, 1)])), -.7 if not side else math.pi + .7, 5, (0, 1), 16, HOT)
    # tail
    add(limb([(400, 560, 24), (420, 660, 20), (505, 735, 15), (575, 700, 10), (590, 625, 6), (560, 585, 1)]), .3, 5, (0, 1), 14)
    # legs, thrown up and apart
    add(limb([(368, 540, 44), (285, 610, 40), (238, 690, 27), (268, 770, 18), (250, 830, 21), (240, 850, 20)]), .25, 6, (.3, 1), 26)
    add([(222, 838), (262, 846), (268, 890), (240, 880), (206, 892)], .1, 4.5, (0, 1), 26, HOT, .1)
    add(limb([(432, 540, 44), (505, 590, 41), (548, 660, 28), (520, 745, 18), (548, 800, 21), (560, 822, 20)]), -.35, 6, (-.3, 1), 26)
    add([(540, 820), (580, 808), (602, 856), (570, 852), (546, 870)], -.3, 4.5, (0, 1), 26, HOT, .1)
    # trunk
    add(spline([(400, 292), (470, 300), (520, 345), (508, 420), (468, 490), (462, 555), (400, 590), (338, 555), (332, 490), (292, 420), (280, 345), (330, 300)], True), 0, 6.5, (0, 1), 44, EMBER, .0, 3.2, -26)
    # pectorals and ribs, as raised plates
    for sx in (1, -1):
        X = lambda p: [(400 + sx * (x - 400), y) for x, y in p]
        add(spline(X([(396, 335), (350, 328), (306, 352), (308, 398), (350, 416), (394, 396)]), True, 5), .12 * sx, 5, (.2 * -sx, 1), 22, HOT, .06)
        for k in range(3): add(spline(X([(392, 428 + k * 34), (350, 426 + k * 33), (328 + k * 5, 440 + k * 33), (350, 450 + k * 33), (392, 452 + k * 34)]), True, 5), .1 * sx, 4.5, (0, 1), 12, EMBER, .04)
    # arms, reaching back up for the edge
    def arm(p, hand, ang, palm, fingers):
        add(limb(p), ang, 5.5, (0, 1), 24, EMBER, .07)
        add(limb([(hand[0] + a, hand[1] + b, w) for a, b, w in palm], 4), ang, 4, (0, 1), 13, HOT, .06)
        for f in fingers: add(limb([(hand[0] + a, hand[1] + b, w) for (a, b), w in zip(f, (8, 7, 5, .4))], 4), ang + 1.3, 3.6, (.2, 1), 6, HOT, .1)
    arm([(312, 352, 42), (232, 392, 34), (166, 392, 27), (128, 318, 22), (112, 250, 17), (106, 226, 15)], (106, 222), .5, [(4, 16, 15), (0, -6, 21), (-4, -24, 17)], [[(-14, -18), (-40, -40), (-46, -72), (-26, -98)], [(-6, -28), (-18, -62), (-14, -96), (10, -116)], [(6, -28), (14, -62), (24, -92), (50, -104)], [(14, -16), (38, -36), (54, -60), (78, -66)], [(12, 4), (40, 2), (58, -12), (66, -34)]])
    arm([(488, 352, 42), (574, 366, 34), (640, 338, 27), (668, 258, 22), (690, 190, 17), (696, 168, 15)], (697, 164), -.5, [(-2, 16, 15), (0, -6, 21), (4, -24, 17)], [[(14, -18), (42, -36), (52, -66), (36, -94)], [(6, -28), (22, -60), (20, -94), (-2, -116)], [(-6, -28), (-10, -64), (-18, -94), (-44, -108)], [(-14, -16), (-36, -38), (-50, -64), (-74, -72)], [(-12, 4), (-40, 4), (-60, -8), (-70, -30)]])
    # neck, mane, horns, head
    add(spline([(330, 318), (346, 262), (400, 240), (454, 262), (470, 318), (400, 352)], True), 0, 5, (0, 1), 20)
    for sx in (1, -1):
        X = lambda p: [(400 + sx * (x - 400), y, w) for x, y, w in p]
        add(limb(X([(372, 212, 21), (322, 196, 21), (266, 158, 18), (236, 96, 14), (252, 34, 9), (300, 2, 1)])), 1.2 * sx, 5, (.35 * -sx, 1), 13, HOT, .05)
    add(spline([(400, 176), (446, 188), (458, 224), (444, 262), (424, 292), (414, 326), (400, 336), (386, 326), (376, 292), (356, 262), (342, 224), (354, 188)], True, 5), .0, 4.5, (0, 1), 20, HOT, .05, 2.2, -10)
    return parts

def demon_body(fissures=True):
    o = ''
    for poly, ang, gap, light, soft, col, amb, width, bend in demon():
        F = Form(poly); o += cut(path(poly, tol=.4), COAL)
        o += cut(engrave(F, ang, gap, lambda x, y: amb + max(0, F.lit(x, y, light, soft)) ** 1.1, width, bend), col)
    if fissures:                                              # where the fire shows through
        for p, w in (([(400, 352), (394, 384), (406, 418), (396, 452), (404, 492), (398, 540)], 4.2), ([(394, 384), (366, 372), (338, 384), (318, 372)], 2.6), ([(400, 390), (432, 374), (458, 388), (486, 372)], 2.6), ([(406, 418), (436, 436), (452, 430)], 1.8), ([(396, 452), (366, 470), (350, 464)], 1.8), ([(404, 492), (430, 506), (440, 524)], 1.6)):
            q = spline(p, step=5); n = len(q); W = [w * math.sin(math.pi * (.12 + .86 * i / (n - 1))) * (.6 + .8 * wave(i * .9, int(w * 10))) for i in range(n)]
            o += cut(stroke(q, [x * 2.1 for x in W], .1), EMBER) + cut(stroke(q, W, .1), WHITE)
        for sx in (1, -1):
            X = lambda p: [(400 + sx * (x - 400), y) for x, y in p]
            o += cut(path(X([(390, 246), (374, 226), (356, 218), (360, 234), (374, 246)])), HOT) + cut(path(X([(384, 241), (373, 230), (363, 225), (367, 235), (375, 241)])), WHITE)
            o += cut(path(X([(392, 270), (386, 262), (388, 280)])), EMBER)
        o += cut(path([(380, 296), (388, 300), (394, 293), (400, 302), (406, 293), (412, 300), (420, 296), (412, 318), (400, 326), (388, 318)]), HOT) + cut(path([(388, 304), (400, 308), (412, 304), (406, 316), (400, 320), (394, 316)]), WHITE)
    return o

def flames(seed, cx, base, spread, height, count, lean=0):
    """Ragged tongues, cut as single swelling strokes."""
    a = b = ''
    for i in range(count):
        x = cx + (i / (count - 1) - .5) * spread; low = base - 150 * noise(i, seed, 8); h = height * (.45 + .75 * noise(i, seed)) * (1 - .5 * abs(i / (count - 1) - .5) * 2)
        p = spline([(x + 14 * (noise(i, seed, 9) - .5), low), (x + 16 * (noise(i, seed, 1) - .5) * 2, low - h * .35), (x + 26 * (noise(i, seed, 2) - .5) * 2 + lean * .4, low - h * .7), (x + 20 * (noise(i, seed, 3) - .5) * 2 + lean, low - h)], step=9)
        W = [(3.2 + 4 * noise(i, seed, 4)) * math.sin(math.pi * (j / (len(p) - 1)) ** .8) for j in range(len(p))]
        if noise(i, seed, 5) > .55: b += stroke(p, W, .1)
        else: a += stroke(p, W, .1)
    return cut(a, EMBER) + cut(b, HOT)

def falling():
    """Seen from the bridge as it goes: fire streams up off its back."""
    g = '<radialGradient id="h">' + stops((0, '#FF7A2A', .5), (.5, '#E5500F', .2), (1, '#E5500F', 0)) + '</radialGradient>'
    return svg(900, 1100, '<ellipse cx="450" cy="640" rx="450" ry="450" fill="url(#h)"/><g transform="translate(50 200)">' + flames(5, 400, 470, 700, 560, 52, 0) + demon_body() + '</g>', g)

# --- New tab: someone is holding the bridge -------------------------------------------------

def scene(c):
    ink = c['ink']; cx = 800; o = ''
    pal = ('#3E454E', '#77492F', '#C75F25') if ink else ('#7E8891', '#A77F68', '#C2703C')
    def rows(z):                                             # a pillar, its capital and the arch to the next one back
        return 700 / z, 132 / z, 455 - 560 / z
    Z = [4.6, 3.5, 2.7, 2.05, 1.5, 1.08]
    for i, z in enumerate(Z):
        X, w, cap = rows(z); far = i < 3; body = ('#120C0D', '#110D0F', '#0F0D10', '#0D0C0F', '#0B0A0D', '#09080B')[i] if ink else ('#E9D9CC', '#E4D9D0', '#DDD8D4', '#D3D6D8', '#C9CFD3', '#BFC7CD')[i]
        for sx in (-1, 1):
            x = cx + sx * X; col = d = ''
            arch = spline([(x, cap - 6), (x + sx * w * .3, cap - 190 / z), (x + sx * w * 1.6, cap - 330 / z), (x + sx * w * 3.6, cap - 400 / z)], step=12)
            o += cut(path(limb([(p[0], p[1], w * .34) for p in arch[::3]], 12)), body)
            o += cut(path([(x - w / 2, cap), (x + w / 2, cap), (x + w / 2, 1010), (x - w / 2, 1010)]) + path([(x - w * .74, cap - 26 / z), (x + w * .74, cap - 26 / z), (x + w * .5, cap + 34 / z), (x - w * .5, cap + 34 / z)]), body)
            gap = 9.5 / z ** .55; y = max(cap - 22 / z, -10)
            while y < 1006:
                P, W = [], []; half = w * (.74 if y < cap + 4 / z else .5)
                for k in range(29):
                    u = k / 14 - 1; t = clamp(.5 + .5 * -sx * u) ** 2.6 * lerp(.55, 1, smooth(200, 640, y))     # fire lights the side that faces it
                    t *= .3 if int(y * z / 74) != int((y - gap) * z / 74) else (.7 + .4 * noise(int(y * z / 74), i, sx)) * (.45 + .75 * abs(math.sin(math.asin(clamp(u, -1, 1)) * 5)))
                    if ink: h = t * gap * .42
                    else: h = clamp(1 - t * 1.25) * gap * (.3 if u * -sx < .75 else .12) * (.55 + .6 * abs(math.cos(math.asin(clamp(u, -1, 1)) * 5)))
                    P.append((x + u * half, y + (1 - u * u) * w * .09)); W.append(h)
                d += stroke(P, W, .16, .3); y += gap
            for k in (0, 1):
                L = [(p[0] + sx * k * w * .12, p[1] - k * w * .15) for p in arch]; col += stroke(L, [gap * (.36 - k * .16) * (1 if ink else .8)] * len(L), .1, .3)
            o += cut(d + col, pal[2] if i < 2 else pal[1] if i < 4 else pal[0])
    # the thing at the far end
    o += '<ellipse cx="800" cy="360" rx="560" ry="420" fill="url(#f)"/>'
    o += f'<g transform="translate(560 58) scale(.6)">' + flames(11, 400, 640, 820, 640, 60) + demon_body() + '</g>'
    # the deck, running to its feet
    def half(y): return 62 + (y - 520) * .86
    def rag(y, k): return (wave(y / 17, k) - .5) * (4 + (y - 520) * .05) - (14 + (y - 520) * .09) * smooth(.74, .82, wave(y / 34, k + 5))
    ys = [520 + 490 * (j / 90) ** 1.25 for j in range(91)]
    L = [(cx - half(y) - rag(y, 1), y) for y in ys]; R = [(cx + half(y) + rag(y, 2), y) for y in ys]
    o += cut(path(L + R[::-1], tol=.2), '#111013' if ink else '#DFE2E4')
    fire = cold = ''; j = 0; y = 523
    course = lambda y: math.log(1 + (y - 500) / 60) * 6.2
    while y < 1006:
        gap = 3 + (y - 520) * .013; hw = half(y); P, A, B = [], [], []; n = 80; row = int(course(y)); seam = int(course(y + gap)) != row
        for k in range(n + 1):
            x = cx - hw - rag(y, 1) + (2 * hw + rag(y, 1) + rag(y, 2)) * k / n; u = (x - cx) / hw; b = u * 2.5 + (row % 2) * .5; near = abs(b - round(b)) * hw / 2.5
            stone = 0 if seam or near < 1 + gap * .25 else .62 + .5 * noise(round(b - .5), row, 3)
            e = math.exp(-((y - 520) / 74) ** 2) * (1 - .5 * u * u); s = math.exp(-(((x - 846) / (150 + (y - 600) * .3)) ** 2 + ((y - 636) / 92) ** 2)); edge = .34 * smooth(.88, .985, abs(u)) * smooth(1040, 700, y)
            P.append((x, y))
            if ink: A.append(stone * e * gap * .42); B.append((stone * s + edge + .05 * stone) * gap * .42)
            else: A.append(stone * e * gap * .4); B.append((clamp(.55 - s * .8 - e * .5) * (1.4 if stone == 0 else .52 * stone) + edge * .5) * gap * .42)
        fire += stroke(P, A, .16, .25); cold += stroke(P, B, .16, .25); y += gap; j += 1
    o += cut(cold, c['steel'] if ink else '#929CA5') + cut(fire, EMBER)
    # the one who is holding it
    o += '<ellipse cx="849" cy="520" rx="210" ry="210" fill="url(#s)"/>'
    cloak = spline([(803, 520), (815, 530), (818, 548), (833, 562), (838, 600), (846, 650), (832, 655), (806, 651), (780, 657), (762, 651), (770, 606), (774, 566), (788, 550), (791, 530)], True, 4)
    arm = limb([(822, 560, 9), (838, 566, 7), (849, 556, 4.5)], 4); F = Form(cloak, 1.5)
    o += cut(path(cloak + cloak[:1], tol=.1) + path(arm, tol=.1), '#050506' if ink else '#23292F')
    o += cut(engrave(F, 1.45, 3.4, lambda x, y: max(0, F.lit(x, y, (.9, -.45), 13)) + .05, 1.3, 8, 3, .14), '#E9F2FA') + cut(engrave(F, 1.45, 3.4, lambda x, y: max(0, F.lit(x, y, (-.75, -.5), 6)) * .7, 1.0, 8, 3, .14), EMBER)
    o += cut(stroke(spline([(853, 660), (850, 600), (851, 560), (848, 512)], step=6), [2.3] * 30, .1), '#050506' if ink else '#23292F') + cut(stroke(spline([(855, 658), (852, 600), (853, 560), (850, 514)], step=6), [.7] * 30, .1), '#DCE8F2')
    o += cut(path([(849, 488), (855, 499), (849, 513), (843, 499)], tol=0), '#FFFFFF') + cut(stroke([(840, 518), (838, 503), (843, 490)], [1.6, 1.8, .2], .05, 0) + stroke([(858, 518), (860, 503), (855, 490)], [1.6, 1.8, .2], .05, 0), '#8996A3')
    d = '<linearGradient id="b" x1="0" y1="0" x2="0" y2="1">' + (stops((0, '#070609', 1), (.5, '#1C0F0C', 1), (1, '#070609', 1)) if ink else stops((0, '#CDD4D9', 1), (.5, '#F2E3D6', 1), (1, '#CBD2D7', 1))) + '</linearGradient>'
    d += '<radialGradient id="f">' + stops((0, '#FF7A2A', .62 if ink else .5), (.45, '#D9480E' if ink else '#F59A55', .3), (1, '#D9480E' if ink else '#F59A55', 0)) + '</radialGradient>'
    d += '<radialGradient id="s">' + stops((0, '#FFFFFF', .85), (.12, '#DCEBF7', .42 if ink else .8), (.5, '#C9DDEE' if ink else '#FFFFFF', .12 if ink else .4), (1, '#C9DDEE' if ink else '#FFFFFF', 0)) + '</radialGradient>'
    return svg(1600, 1000, '<rect width="1600" height="1000" fill="url(#b)"/>' + o, d)

def glow(kind):
    """The parts of that scene that flicker, laid over it."""
    if kind == 'staff': return svg(1600, 1000, '<ellipse cx="849" cy="500" rx="230" ry="230" fill="url(#s)"/>', '<radialGradient id="s">' + stops((0, '#FFFFFF', .7), (.2, '#DCEBF7', .28), (1, '#DCEBF7', 0)) + '</radialGradient>')
    return svg(1600, 1000, '<ellipse cx="800" cy="330" rx="430" ry="360" fill="url(#f)"/>', '<radialGradient id="f">' + stops((0, '#FF8A3A', .5), (.5, '#E5500F', .18), (1, '#E5500F', 0)) + '</radialGradient>')

# --- The causeway under a note -----------------------------------------------------------------

def verge(c, flipped=False):
    """One edge of the deck: broken slabs, shaded with short cuts. Repeats every 960 units."""
    H, W0 = 960, 64; o = d = e = ''; per = lambda v, k: lerp(wave(v / 8, k), wave((v - H) / 8, k), smooth(H - 60, H, v))
    cuts = [0]
    while cuts[-1] < H - 90: cuts.append(cuts[-1] + 58 + int(70 * noise(len(cuts), 21 + flipped)))
    cuts.append(H); off = [5 + 15 * noise(i, 33 + flipped) for i in range(len(cuts))]; off[-1] = off[0]
    edge = []
    for y in range(0, H + 1, 3):
        i = next(k for k in range(len(cuts) - 1) if y <= cuts[k + 1]); near = min(y - cuts[i], cuts[i + 1] - y)
        edge.append((off[i] + 5 * per(y, 3 + flipped) + max(0, 7 - near) * .9, y))
    edge[-1] = (edge[0][0], H)
    o = cut(path(edge + [(W0 + 1, H), (W0 + 1, 0)], tol=.15), c['stone'])
    y = 2.5; n = 0
    while y < H:
        i = next(k for k in range(len(cuts) - 1) if y <= cuts[k + 1]); x0 = edge[min(int(y / 3), len(edge) - 1)][0]; at = min(abs(y - cuts[i]), abs(cuts[i + 1] - y))
        L = (9 + 30 * noise(n, 8) * (.5 + .5 * noise(i, 4))) if at > 3 else 46; m = 8
        P = [(x0 + 1 + L * k / m, y + .8 * math.sin(k + n)) for k in range(m + 1)]; d += stroke(P, [1.15 * (1 - k / m) ** 1.2 * (1.25 if at <= 3 else 1) for k in range(m + 1)], .12, .1); y += 4.8; n += 1
    e = stroke([(x + .8, y) for x, y in edge], [.75 + .6 * wave(y / 11, 6) for x, y in edge], .1, .1)
    o += cut(d, c['cutmark']) + cut(e, c['lip'])
    if flipped: o = f'<g transform="translate({W0} 0) scale(-1 1)">{o}</g>'
    return svg(W0, H, o)
DARK.update(stone='#1B1B1F', cutmark='#4D545D', lip='#E0702E'); LIGHT.update(stone='#EDEEEE', cutmark='#9BA5AD', lip='#C2622A')

def fissure(c, seed=2, w=900, h=44):
    """The bridge has cracked, and the fire below shows through."""
    P = [(6, h / 2)]
    while P[-1][0] < w - 34: P.append((P[-1][0] + 12 + 26 * noise(len(P), seed), h / 2 + (noise(len(P), seed, 1) - .5) * 22))
    P.append((w - 6, h / 2)); n = len(P); swell = [math.sin(math.pi * i / (n - 1)) ** .6 * (.45 + noise(i, seed, 2)) for i in range(n)]
    a = stroke(P, [4.6 * s for s in swell], .05, .1); b = stroke(P, [2.5 * s for s in swell], .05, .1); k = stroke(P, [1.05 * s for s in swell], .05, .1)
    for i in range(2, n - 2):
        if noise(i, seed, 3) > .52:
            s = 1 if noise(i, seed, 4) > .5 else -1; x, y = P[i]; Q = [(x, y), (x + 8 * (noise(i, 5) - .3), y + s * 7), (x + 22 * (noise(i, 6) - .3), y + s * 15)]
            a += stroke(Q, [2.2, 1.5, .1], .05, .1); b += stroke(Q[:2] + [Q[2]], [1.1, .7, .05], .04, .1)
    return svg(w, h, cut(a, '#050405' if c['ink'] else '#4A2A1C') + cut(b, '#D9551A' if c['ink'] else '#D9551A') + cut(k, '#FFD79C' if c['ink'] else '#FFB067'), fit=' preserveAspectRatio="none"')

# --- Small things ---------------------------------------------------------------------------------

def staff(c):
    """Full height of the tab strip, crystal at the top."""
    wood, edge, gem = ('#7E8A96', '#DCE6EF', '#FFFFFF') if c['ink'] else ('#4A545E', '#2A3239', '#FFFFFF')
    s = spline([(17, 80), (15.6, 60), (17.4, 44), (16, 30)], step=2); n = len(s); o = cut(stroke(s, [2.1 + .7 * wave(i * .5, 3) for i in range(n)], .1, .05), wood) + cut(stroke([(x + .9, y) for x, y in s], [.5] * n, .1, .05), edge)
    for sx in (1, -1):
        q = spline([(16, 32), (16 + 7 * sx, 26), (16 + 7.6 * sx, 15), (16 + 3.4 * sx, 6)], step=2); o += cut(stroke(q, [2.3 * (1 - i / len(q)) + .25 for i in range(len(q))], .1, .05), wood)
    o += cut(path([(16, 6), (20.2, 16), (16, 27), (11.8, 16)], tol=0), gem) + cut(path([(16, 6), (16, 27), (11.8, 16)], tol=0), '#B9D3E8' if c['ink'] else '#7FA3C0')
    return svg(32, 80, o)

def embers(seed, count, size, w=320, h=480):
    """Some are glowing points, some are streaks caught turning over."""
    streak = core = halo = ''
    for i in range(count):
        x, y = 14 + (w - 28) * noise(i, seed), 16 + (h - 32) * (i + noise(i, seed, 1)) / count; r = size * (.4 + .8 * noise(i, seed, 2)); a = noise(i, seed, 3) * math.pi; L = r * (2.2 + 3 * noise(i, seed, 4))
        halo += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 3.6:.1f}" fill="url(#e)"/>'
        if noise(i, seed, 5) > .5: core += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .55:.2f}"/>'
        else:
            dx, dy = math.cos(a) * L, math.sin(a) * L; k = (noise(i, seed, 6) - .5) * .7; q = spline([(x - dx, y - dy), (x - dy * k, y + dx * k), (x + dx, y + dy)], step=.7)
            streak += stroke(q, [r * .3 * math.sin(math.pi * m / (len(q) - 1)) for m in range(len(q))], .02, .02)
    return svg(w, h, halo + cut(streak, '#FF9450') + f'<g fill="#FFB673">{core}</g>', '<radialGradient id="e">' + stops((0, '#FF7A2A', .34), (1, '#FF7A2A', 0)) + '</radialGradient>')

def gem(c):
    """The staff's crystal, for the head of a quotation."""
    a, b = ('#FFFFFF', '#A9C6DE') if c['ink'] else ('#4F5D69', '#1A2026')
    return svg(10, 20, cut(path([(5, 0), (9.6, 9), (5, 20), (.4, 9)], tol=0), a) + cut(path([(5, 0), (5, 20), (.4, 9)], tol=0), b))

def eyes(kind):
    """Three things that live under the edge."""
    if kind == 'slit':
        f = lambda s: cut(path(spline([(30 + 7 * s, 15), (30 + 14 * s, 7), (30 + 25 * s, 6), (30 + 18 * s, 15)], True, 2), tol=.05), '#FF8A3A') + cut(path([(30 + 16 * s, 6.5), (30 + 17.6 * s, 10.5), (30 + 16 * s, 14.5), (30 + 14.4 * s, 10.5)], tol=0), '#1A0502')
        return svg(60, 22, f(1) + f(-1))
    if kind == 'round':
        return svg(40, 20, ''.join(f'<circle cx="{x}" cy="10" r="6.4" fill="#E8EFD8"/><circle cx="{x + .8}" cy="11" r="2.7" fill="#0A0A08"/>' for x in (9.5, 28)))
    return svg(56, 24, ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFC27A"/>' for x, y, r in ((20, 14, 3.4), (34, 15, 3.4), (10, 9, 2), (44, 10, 2), (22, 5, 1.6), (33, 6, 1.6), (4, 16, 1.2), (51, 17, 1.2))))

def ledge():
    """Rock lip along the status bar, as a mask."""
    d = ''
    for i in range(80):
        x = 1.5 + i * 4; h = 3 + 9 * wave(i * .28, 5) + 3 * noise(i, 6)
        if i > 68: h = lerp(h, 3 + 9 * wave(0, 5) + 3 * noise(0, 6), (i - 68) / 12)
        d += stroke([(x, 16.4), (x + .4, 16 - h * .5), (x + .8, 16 - h)], [1.75, 1.4, .1], .05, 0)
    return svg(320, 16, cut(d, '#000'))

def chain():
    o = '<g fill="none" stroke="#000" stroke-width="1.5">' + '<ellipse cx="5" cy="6" rx="2.6" ry="4.6"/></g><path d="M4.2 9.5h1.6v9h-1.6z"/>'
    return svg(10, 18, o)

def tick(): return svg(20, 20, cut(stroke([(3.4, 3), (10, 10.4), (17, 17.4)], [.6, 2.1, .5], .05, 0) + stroke([(17, 2.6), (10, 9.8), (3, 17)], [.5, 2.1, .6], .05, 0), '#000'))
def chip(): return svg(12, 12, cut(path([(2, 1.4), (11, 6), (2, 10.6), (4.2, 6)], tol=0), '#000'))

# --- Runes ------------------------------------------------------------------------------------------
# Letters follow the elder futhark, with the Old English os for O. As in old inscriptions,
# a doubled letter is cut once.

S = [(2, 0), (2, 16)]
RUNE = dict(a=[S, [(2, 0), (8, 4.5)], [(2, 5), (8, 9.5)]], b=[S, [(2, 0), (8, 4), (2, 8), (8, 12), (2, 16)]], d=[[(1, 0), (1, 16)], [(9, 0), (9, 16)], [(1, 2), (9, 14)], [(9, 2), (1, 14)]],
            e=[[(1, 0), (1, 16)], [(9, 0), (9, 16)], [(1, 0), (5, 5), (9, 0)]], f=[S, [(2, 10), (9, 4)], [(2, 5.5), (9, -.5)]], g=[[(1, 1), (9, 15)], [(9, 1), (1, 15)]], h=[[(1, 0), (1, 16)], [(9, 0), (9, 16)], [(1, 5), (9, 11)]],
            i=[[(5, 0), (5, 16)]], k=[[(8, 2), (2, 8), (8, 14)]], l=[S, [(2, 0), (8, 5.5)]], m=[[(1, 0), (1, 16)], [(9, 0), (9, 16)], [(1, 0), (9, 7)], [(9, 0), (1, 7)]], n=[[(5, 0), (5, 16)], [(1, 5), (9, 11)]],
            o=[S, [(2, 0), (6, 4), (9, 1)], [(2, 6), (6, 10), (9, 7)]], r=[S, [(2, 0), (8, 4), (2, 8), (8, 16)]], s=[[(8, 0), (2, 4), (8, 8), (2, 12), (8, 16)]], t=[[(5, 0), (5, 16)], [(0, 5.5), (5, 0), (10, 5.5)]],
            u=[[(1, 16), (1, 0), (9, 6), (9, 16)]], w=[S, [(2, 0), (8, 4), (2, 8)]], y=[[(1, 16), (1, 0), (9, 6), (9, 16)], [(5, 8), (5, 16)]])

def inscription(word):
    """A word cut down the side of a stone, ending in the two dots that separated words."""
    x = 4; d = ''
    for ch in word:
        for line in RUNE[ch]:
            for a, b in zip(line, line[1:]):
                q = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for t in (0, .3, .7, 1)]; q = [(20 - y, x + px) for px, y in q]
                d += stroke(q, [1.25, .85, .8, 1.05], .05, 0)
        x += 9 if ch == 'i' else 13.5
    x += 2; d += ''.join(path([(20 - y - 1.6, x), (20 - y, x - 1.6), (20 - y + 1.6, x), (20 - y, x + 1.6)], tol=0) for y in (5, 11))
    return svg(24, round(x + 8), cut(d, '#000'))
def sheet():
    y = 0; o = '<rect width="1500" height="600" fill="#ddd"/>'
    import re
    def put(s, x, y, k=1): 
        w, h = re.search(r'viewBox="0 0 (\S+) (\S+)"', s).groups(); return f'<svg x="{x}" y="{y}" width="{float(w)*k}" height="{float(h)*k}"' + s[4:].replace(f' width="{w}" height="{h}"', '', 1)
    for i, w in enumerate(('writ', 'gist', 'ken', 'deed', 'rede', 'won', 'ask', 'ware', 'fal', 'bale', 'wyrm', 'tale', 'kwoth')): o += put(inscription(w), 20 + i * 50, 20, 1.6)
    o += put(ledge(), 20, 200, 2) + put(chain(), 700, 20, 4) + put(tick(), 760, 20, 4) + put(chip(), 860, 20, 4) + put(fissure(LIGHT), 20, 260, 1) + '<rect x="0" y="320" width="1500" height="280" fill="#111"/>' + put(fissure(DARK), 20, 340)
    o += put(staff(DARK), 960, 330, 3) + put(eyes('slit'), 20, 420, 3) + put(eyes('round'), 220, 420, 3) + put(eyes('many'), 360, 420, 3) + put(embers(5, 14, 5), 1100, 100, 1) + put(staff(LIGHT), 960, 20, 3)
    return svg(1500, 600, o)
