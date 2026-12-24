"""Everything drawn in Emberdeep: the chasm, the bridge, the Kilnwyrm, the masons' marks.
All of it is original. Shapes come from numbers, so the same build gives the same file."""
import math, random

DARK = dict(void='#0B0C0F', far='#14161A', mid='#191C20', near='#1F2327', stone='#23272C', course='#1B1E22', chip='#3A4148', rim='#59636D',
            glow='#FF7A2A', glow_a=.55, silver='#DCE6EE', plate='#24272C', plate2='#33383F', edge='#4A5159', core='#FF7A2A', heart='#FFC68A')
LIGHT = dict(void='#BAC5CD', far='#AFBBC4', mid='#A2AFB9', near='#93A1AC', stone='#EBEDEE', course='#D3D9DD', chip='#FFFFFF', rim='#8C99A3',
             glow='#E8691E', glow_a=.38, silver='#FFFFFF', plate='#4A535C', plate2='#5F6A74', edge='#7C8892', core='#E05A12', heart='#FFB06A')

def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def pts(p): return ' '.join(f'{n(x)},{n(y)}' for x, y in p)
def poly(p, fill, extra=''): return f'<polygon points="{pts(p)}" fill="{fill}"{extra}/>'
def line(p, col, w, extra=''): return f'<polyline points="{pts(p)}" fill="none" stroke="{col}" stroke-width="{n(w)}"{extra}/>'
def rect(x, y, w, h, fill, extra=''): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"{extra}/>'
def svg(w, h, body, stretch=False):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"{" preserveAspectRatio=" + chr(34) + "none" + chr(34) if stretch else ""}>{body}</svg>'
def heat(c, i, cx, cy, r, a):
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/><stop offset=".45" stop-color="{c}" stop-opacity="{a*.32:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'

# --- The chasm: three ranks of hewn pillars, fading as they go back ---------------

def pillars(rng, w, h, count, width, col, light):
    out = ''
    for i in range(count):
        x = (i + .5 + rng.uniform(-.22, .22)) * w / count
        a = width * rng.uniform(.8, 1.2) / 2
        cap = rng.uniform(.02, .12) * h
        out += poly([(x-a*1.9, 0), (x+a*1.9, 0), (x+a*1.7, cap), (x+a, cap+a), (x+a*.92, h), (x-a*.92, h), (x-a, cap+a), (x-a*1.7, cap)], col)
        out += poly([(x-a, cap+a), (x-a*.6, cap+a*1.1), (x-a*.55, h), (x-a*.92, h)], light, ' opacity=".35"')
        for k in range(3):                                    # drum joints
            y = cap + a + (h-cap) * (k + rng.uniform(.4, .9)) / 3.4
            out += line([(x-a*.97, y), (x+a*.97, y)], light, 1.2, ' opacity=".35"')
    return out

def chasm(c):
    rng = random.Random(7)
    w, h = 1600, 1000
    body = f'<defs>{heat(c["glow"], "g", .5, 1.08, .72, c["glow_a"])}</defs>' + rect(0, 0, w, h, c['void'])
    body += pillars(rng, w, h, 11, 44, c['far'], c['mid']) + pillars(rng, w, h, 7, 84, c['mid'], c['near'])
    body += rect(0, 0, w, h, 'url(#g)')
    return svg(w, h, body)

# --- The bridge ---------------------------------------------------------------------

def quoins(c, flip=False):
    """Corner stones of the pier, long and short, with the outer edge knocked about."""
    rng = random.Random(21 if flip else 20)
    w, h = 44, 360
    outer, y, body, joints = [(0, 0)], 0, '', ''
    for i, step in enumerate((52, 40, 48, 44, 56, 38, 46, 36)):
        d = rng.uniform(0, 3.5)
        outer += [(d, y+3), (d + rng.uniform(-1, 1.5), y+step-4)]
        if i in (1, 4, 6): outer += [(d+6, y+step-2), (d+3, y+step)]
        y += step
        outer.append((0 if y == h else 3.4, y))
        reach = 40 if i % 2 else 25
        joints += line([(2, y), (reach, y)], c['course'], 1.6) + line([(3, y+1.5), (reach, y+1.5)], c['chip'], .8, ' opacity=".55"')
        joints += line([(reach, y-step), (reach, y)], c['course'], 1.4)
    body = poly([(w, 0)] + outer + [(w, h)], c['stone']) + joints + line(outer, c['rim'], 1.6)
    return svg(w, h, f'<g transform="matrix(-1 0 0 1 {w} 0)">{body}</g>' if flip else body)

def arch(c, flip=False):
    """Half an arch: springs from the pier, rises to a crown at the edge of the pane. Stretches to fit."""
    w, h = 400, 190
    def inner(t, grow=0): a = t*math.pi/2; return w*math.cos(a), h - (h-26+grow)*math.sin(a)
    N = 22
    low = [inner(i/N) for i in range(N+1)]; high = [inner(i/N, 17) for i in range(N+1)]
    body = poly([(0, 0), (w, 0)] + low, c['stone']) + line(high, c['course'], 2)
    for i in range(1, N, 2): body += line([low[i], high[i]], c['course'], 1.8)
    body += line(low, c['rim'], 1.8, ' vector-effect="non-scaling-stroke"') + rect(0, 0, w, 2, c['course'])
    return svg(w, h, f'<g transform="matrix(-1 0 0 1 {w} 0)">{body}</g>' if flip else body, True)

def viaduct():
    """A rule across the page: the whole bridge, seen from very far away. Used as a mask."""
    w, h = 48, 22
    d = f'M0 0H{w}V4H0Z M0 6H{w}V{h}H45V17A21 10 0 0 0 3 17V{h}H0Z'
    return svg(w, h, f'<path d="{d}"/>')

# --- The Kilnwyrm: stone plates over a coal fire. No eyes; it has draught vents. ------

def wyrm(c, path, girth, plates, head=1.0):
    """path(t) and girth(t) for t in 0..1, tail to head."""
    fine = [path(i/1200) for i in range(1201)]
    run = [0]
    for a, b in zip(fine, fine[1:]): run.append(run[-1] + math.dist(a, b))
    def at(s):
        s = max(0, min(run[-1], s)); lo, hi = 0, 1200
        while hi - lo > 1:
            m = (lo+hi)//2
            if run[m] <= s: lo = m
            else: hi = m
        (x0, y0), (x1, y1) = fine[lo], fine[hi]
        d = math.dist((x0, y0), (x1, y1)) or 1; f = (s-run[lo])/d
        i, j = max(0, lo-6), min(1200, hi+6); tx, ty = fine[j][0]-fine[i][0], fine[j][1]-fine[i][1]; L = math.hypot(tx, ty) or 1
        return x0+(x1-x0)*f, y0+(y1-y0)*f, tx/L, ty/L
    def off(s, side, ahead=0):
        x, y, tx, ty = at(s); return x - ty*side + tx*ahead, y + tx*side + ty*ahead
    total = run[-1]
    # plate lengths follow the girth, so the tail is fine-grained
    cuts, s = [0], 0
    while s < total:
        s += max(7, girth(s/total) * 1.15) * plates; cuts.append(min(s, total))
    left = [off(i*total/160, -girth(i/160)*.86) for i in range(161)]; right = [off(i*total/160, girth(i/160)*.86) for i in range(161)]
    out = poly(left + right[::-1], c['core'], ' opacity=".22" stroke="%s" stroke-width="16" stroke-linejoin="round"' % c['core'])
    out += poly(left + right[::-1], c['core']) + line([off(i*total/160, 0) for i in range(161)], c['heart'], girth(.6)*.2)
    for a, b in zip(cuts, cuts[1:]):
        g0, g1, L = girth(a/total), girth(b/total), b-a
        gap, sweep = L*.09, L*.42
        for side, col in ((-1, c['plate2']), (1, c['plate'])):
            out += poly([off(a+gap, side*g0*.03, sweep*.6), off(a+gap*.4, side*g0*1.0), off((a+b)/2, side*(g0+g1)*.56), off(b, side*g1*.98), off(b, side*g1*.03, sweep*.6)], col)
            # a chipped facet, so no two plates match
            k = .35 + .3*((cuts.index(a)*7) % 5)/5
            if g0 > 12: out += poly([off(a+gap, side*g0*k, sweep*.3), off(a+gap*.4, side*g0), off((a+b)/2, side*(g0+g1)*.56), off(a+L*.55, side*g0*k, sweep*.1)], c['edge'], ' opacity=".28"')
        if g0 > 16: out += line([off(a+gap, -g0), off((a+b)/2, -(g0+g1)*.56), off(b, -g1*.98)], c['edge'], 1.6)
    # head: a blunt furnace door, split down the middle, with three vents a side
    g = girth(1) * head
    def H(u, v): return off(total, v*g, u*g)
    x, y, tx, ty = at(total)
    out += poly([H(-.5, -1), H(.4, -1.5), H(2.1, -1.05), H(3, -.34), H(3, .34), H(2.1, 1.05), H(.4, 1.5), H(-.5, 1)], c['core'])
    for sd, col in ((-1, c['plate2']), (1, c['plate'])):
        out += poly([H(-.7, sd*.08), H(-.5, sd*1.06), H(.35, sd*1.62), H(2.1, sd*1.16), H(3.05, sd*.42), H(2.9, sd*.1)], col)
        for k in range(3):
            u = .45 + k*.62; o = 1.12 - k*.2
            out += line([H(u, sd*.42), H(u+.34, sd*o)], c['heart'], g*.15, ' stroke-linecap="round"')
    return out

def diver(c):
    w, h = 1000, 1900
    path = lambda t: (500 + 405*math.sin(t*math.pi*3.5 + .5) * min(1, .35+t*2), 30 + t*1720)
    girth = lambda t: 5 + 45*min(1, t*1.7)**.8 - 14*max(0, t-.82)/.18
    return svg(w, h, wyrm(c, path, girth, .8, 1.15))

# --- New tab: the whole span ---------------------------------------------------------

def span(c):
    rng = random.Random(3)
    w, h, deck, wide = 1600, 760, 214, 320
    body = f'<defs>{heat(c["glow"], "g", .5, 1.05, .62, c["glow_a"]*1.3)}{heat(c["silver"], "s", .5, .5, .5, .5)}</defs>'
    body += f'<linearGradient id="t" x2="0" y2="1"><stop offset="0" stop-color="{c["void"]}"/><stop offset=".3" stop-color="{c["void"]}" stop-opacity="0"/></linearGradient>'
    body += pillars(rng, w, h, 13, 34, c['far'], c['mid']) + rect(0, 0, w, h, 'url(#t)') + rect(0, 0, w, h, 'url(#g)')
    path = lambda t: (-60 + t*1500, 520 + 140*math.sin(t*8.6 + .5)*(1-.25*t))
    girth = lambda t: 6 + 36*min(1, t*2)**.8 - 9*max(0, t-.85)/.15
    body += wyrm(c, path, girth, .8, 1.2)
    # piers and arches stand in front of it
    def pier(x): return [(x-34, h), (x-30, deck+150), (x+30, deck+150), (x+34, h)]
    for i in range(6): body += poly(pier(i*wide), c['near'])
    for i in range(5):
        x0, x1 = i*wide+30, (i+1)*wide-30; r = (x1-x0)/2; cx = (x0+x1)/2
        top = [(cx - r*math.cos(k*math.pi/20), deck+150 - 118*math.sin(k*math.pi/20)) for k in range(21)]
        body += poly([(x0-32, deck), (x1+32, deck), (x1+32, deck+151), (x1, deck+150)] + top[::-1] + [(x0-32, deck+151)], c['near'])
        body += line(top, c['rim'], 2)
        for k in range(1, 20, 2):
            a = k*math.pi/20; ox, oy = cx - (r+15)*math.cos(a), deck+150 - 134*math.sin(a); body += line([top[k], (ox, oy)], c['mid'], 2)
    for i in range(1, 5):
        x = i*wide
        for k, y in enumerate(range(deck+180, h, 34)):
            body += line([(x-32, y), (x+32, y)], c['mid'], 2) + line([(x + (-10 if k % 2 else 12), y), (x + (-10 if k % 2 else 12), y+34)], c['mid'], 2)
        body += line([(x-30, deck+150), (x-34, h)], c['rim'], 1.6)
    body += rect(0, deck-10, w, 12, c['near']) + rect(0, deck-11, w, 2, c['rim'])
    for i in range(0, 41):                                   # parapet, with a few stones gone
        if i in (6, 7, 22, 33): continue
        body += rect(i*40+3, deck-26 + (5 if i % 9 == 4 else 0), 30, 16, c['near']) + rect(i*40+3, deck-26 + (5 if i % 9 == 4 else 0), 30, 1.6, c['rim'])
    lx, ly = 3*wide, deck-92                                 # one lantern, still lit
    body += f'<circle cx="{lx+34}" cy="{ly+34}" r="152" fill="url(#s)"/>' + line([(lx, deck-10), (lx, ly), (lx+34, ly)], c['edge'], 5) + line([(lx+34, ly), (lx+34, ly+12)], c['edge'], 2)
    body += poly([(lx+34, ly+12), (lx+46, ly+22), (lx+42, ly+48), (lx+26, ly+48), (lx+22, ly+22)], c['silver']) + line([(lx+20, ly+22), (lx+48, ly+22)], c['edge'], 4) + line([(lx+24, ly+49), (lx+44, ly+49)], c['edge'], 4)
    return svg(w, h, body)

# --- Small things ------------------------------------------------------------------------

def embers(seed, count, big, c):
    rng = random.Random(seed); w, h, out = 300, 420, ''
    for _ in range(count):
        x, y, r = rng.uniform(8, w-8), rng.uniform(8, h-8), rng.uniform(.5, 1)*big
        col = rng.choice((c['core'], c['core'], c['heart']))
        out += f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r*2.6)}" fill="{c["core"]}" opacity=".14"/>' + poly([(x, y-r*1.3), (x+r, y), (x, y+r*1.3), (x-r, y)], col, f' opacity="{rng.uniform(.45, .95):.2f}"')
    return svg(w, h, out)

def lantern():
    return svg(14, 18, '<path fill-rule="evenodd" d="M6 0h2v2.4l3.6 2.8V7H2.4V5.200L6 2.400ZM3.200 8h7.600l-.8 7H4ZM2.600 16h8.800v2H2.600ZM7 9.200 5.500 12 7 14 8.500 12Z"/>')

def lip():
    """Broken edge of the floor, just above the status bar. Used as a mask."""
    return svg(160, 9, '<path d="M0 9V5L13 3 22 6 41 2 58 4 66 1 88 3 97 7 118 4 131 5 143 1 160 5V9Z"/>')

def watchers(lid):
    """Soot-newts under the ledge. lid 0 = eyes open, 1 = shut. Each has its own idea of how many eyes to have."""
    folk = ((24, 14, 3.5, (0, 12)), (71, 11, 2.7, (0, 8, 16)), (118, 15, 4.2, (0, 15)), (163, 12, 2.3, (0, 7, 14, 21)))
    out = ''
    for i, (x, y, r, eyes) in enumerate(folk):
        mid = x + eyes[-1]/2
        out += f'<path d="M{n(mid-19)} 30Q{n(mid-15)} {n(y-8)} {n(mid)} {n(y-7)}T{n(mid+19)} 30Z" fill="#050608"/>'
        for e in eyes:
            if lid: out += line([(x+e-r, y+.5), (x+e+r, y+.5)], '#8A5A33', 1)
            else: out += poly([(x+e-r*1.25, y), (x+e, y-r), (x+e+r*1.25, y), (x+e, y+r)], '#FFB25E' if i % 2 else '#C9D8E3') + f'<circle cx="{n(x+e+.4)}" cy="{n(y-.2)}" r="{n(r*.38)}" fill="#050608"/>'
    return svg(200, 30, out)

# --- Masons' marks: an alphabet of cuts a chisel can make ---------------------------------

D = [(2, 0), (4, 3), (2, 6), (0, 3), (2, 0)]
MARKS = dict(
    a=[[(0, 3), (2, 0), (4, 3)], [(0, 6), (4, 6)]], b=[D, [(0, 3), (4, 3)]], c=[[(4, 0), (0, 3), (4, 6)]], d=[[(0, 0), (4, 3), (0, 6), (0, 0)]],
    e=[[(0, 0), (4, 0), (0, 6), (4, 6)]], f=[[(0, 6), (0, 0), (4, 3), (4, 6)]], g=[[(2, 0), (4, 2), (2, 4), (0, 2), (2, 0)], [(0, 6), (2, 4), (4, 6)]],
    h=[[(0, 0), (4, 0), (0, 6), (4, 6), (0, 0)]], i=[[(0, 2), (2, 0), (4, 2)], [(0, 6), (2, 4), (4, 6)]], j=[[(0, 0), (4, 0), (2, 3), (0, 0)], [(2, 3), (2, 6)]],
    k=[[(0, 6), (4, 0)], [(0, 0), (4, 6), (0, 6)]], l=[[(0, 0), (0, 6), (4, 6), (0, 0)]], m=[[(0, 0), (2, 3), (4, 0)], [(0, 3), (2, 6), (4, 3)]],
    n=[[(0, 6), (0, 2), (2, 0), (4, 2), (4, 6)]], o=[D], p=[[(0, 6), (0, 2), (2, 0), (4, 2), (4, 6), (0, 6)]], q=[D, [(2, 0), (2, 6)]],
    r=[[(0, 0), (4, 3), (0, 6)], [(4, 0), (4, 6)]], s=[[(0, 1), (4, 1), (4, 5), (0, 5), (0, 1)], [(0, 5), (4, 1)]], t=[[(0, 0), (4, 0)], [(0, 3), (2, 6), (4, 3)]],
    u=[[(0, 0), (0, 4), (2, 6), (4, 4), (4, 0)]], v=[[(0, 0), (2, 6), (4, 0), (0, 0)]], w=[[(0, 0), (0, 6), (2, 3), (4, 6), (4, 0)]],
    x=[[(0, 1), (4, 5)], [(4, 1), (0, 5)]], y=[[(0, 0), (2, 3), (4, 0)], [(0, 6), (4, 6)]], z=[[(0, 0), (4, 0)], [(0, 6), (4, 6)], [(2, 2), (2, 4)]])

def inscription(word):
    """One word, then a chisel dot, ready to repeat along a lintel. Used as a mask."""
    k, x, out = 1.7, 5, ''
    for ch in word:
        for stroke in MARKS[ch]: out += line([(x+a*k, 3+b*k) for a, b in stroke], '#000', 1.35, ' stroke-linejoin="bevel"')
        x += 4*k + 5.5
    out += poly([(x+1, 8.1), (x+3, 6.1), (x+5, 8.1), (x+3, 10.1)], '#000')
    return svg(round(x+11), 16, out)
