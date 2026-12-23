"""The bestiary. Each creature is posed by a phase (0..1 through its stride) and inked afresh for every frame,
so the line boils the way hand-drawn animation does. All of them run to the right; y is down."""
import math, random
from shapely.ops import unary_union
from shapely.affinity import translate, rotate, scale
from ink import *

INK, PAPER, RED, YELLOW, WASH = 'ink', 'paper', 'red', 'yellow', 'wash'
TAU = 2*math.pi

class Page:
    def __init__(s, seed, frame=0):
        s.shape = random.Random(seed)            # anatomy: the same in every frame
        s.R = random.Random(seed*1000+frame)     # the hand: different in every frame
        s.layers = []
    def put(s, colour, *g): s.layers.append((colour, unary_union([q.buffer(0) for q in g]))); return s
    def line(s, pts, w, colour=INK, **k): k.setdefault('wob', .12); s.put(colour, stroke(s.R, pts, w, **k))
    def jig(s, x, y, d=1.2): return (x+s.R.gauss(0, d), y+s.R.gauss(0, d))

def eye(p, x, y, r, look=(.35, .1), fill='white', lid=True):
    R = p.R
    p.put(INK, blob(R, x, y, r*1.16, n=16, j=.07))
    p.put('black', blob(R, x+r*.02, y, r*1.0, n=16, j=.05)); p.put(fill, blob(R, x+r*.03, y, r*.9, n=16, j=.05))
    for i in range(5):  # bloodshot
        a = p.shape.uniform(2, 5.2); q = r*.88
        p.line([(x+math.cos(a)*q, y+math.sin(a)*q), p.jig(x+math.cos(a+.25)*q*.65, y+math.sin(a+.25)*q*.65, r*.05), (x+math.cos(a-.1)*q*.42, y+math.sin(a-.1)*q*.42)], max(1, r*.07), RED)
    p.put('black', blob(R, x+look[0]*r, y+look[1]*r, r*.26, n=9, j=.14))
    if lid: p.line([(x-r*1.35, y-r*.5), (x-r*.2, y-r*1.22), (x+r*1.2, y-r*.75)], r*.24)
    for i in range(5):  # lashes, or cracks
        a = -2.5+i*.42+R.gauss(0, .08)
        p.line([(x+math.cos(a)*r*1.1, y+math.sin(a)*r*1.1), (x+math.cos(a)*r*R.uniform(1.5, 1.95), y+math.sin(a)*r*R.uniform(1.5, 1.95))], r*.1, ends=(1, .1))

def teeth(p, a, b, n, h, side):
    """Uneven fangs along a→b. side: +1 grows towards +normal."""
    S = p.shape; dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); nx, ny = -dy/L*side, dx/L*side
    for i in range(n):
        t0, t1 = (i+.06)/n, (i+.94)/n; k = h*S.uniform(.5, 1.25); m = (t0+t1)/2+S.uniform(-.25, .25)/n
        A = (a[0]+dx*t0, a[1]+dy*t0); B = (a[0]+dx*t1, a[1]+dy*t1); C = p.jig(a[0]+dx*m+nx*k, a[1]+dy*m+ny*k, .8)
        g = poly([A, B, C]); p.put(INK, g.buffer(1.5)); p.put(PAPER, g.buffer(-.1))

def limb(p, hip, foot, l1, l2, bend, w, claws=3):
    """Two bones and a knobbly joint. bend: which way the knee goes."""
    dx, dy = foot[0]-hip[0], foot[1]-hip[1]; d = min(math.hypot(dx, dy), (l1+l2)*.985) or 1
    a = math.atan2(dy, dx); c = max(-1, min(1, (l1*l1+d*d-l2*l2)/(2*l1*d))); k = a+bend*math.acos(c)
    knee = (hip[0]+math.cos(k)*l1, hip[1]+math.sin(k)*l1); foot = (hip[0]+math.cos(a)*d, hip[1]+math.sin(a)*d)
    p.line([hip, p.jig((hip[0]+knee[0])/2+2, (hip[1]+knee[1])/2, 1.2), knee], w, ends=(1, .55), swell=.5)
    p.line([knee, p.jig((foot[0]+knee[0])/2, (foot[1]+knee[1])/2, 1.5), foot], w*.62, ends=(1, .5), swell=.5)
    p.put(INK, blob(p.R, *knee, w*.62, n=9, j=.25))
    p.line([(knee[0]-w*.4, knee[1]-w*.3), (knee[0]-w*1.9, knee[1]-w*1.2)], w*.25, ends=(1, .1))
    for i in range(claws):
        q = -.35+i*.42; l = w*2.1*p.shape.uniform(.8, 1.25)
        p.line([foot, (foot[0]+math.cos(q)*l*.6, foot[1]+math.sin(q)*l*.5-w*.25), (foot[0]+math.cos(q)*l, foot[1]+math.sin(q)*l*.45+w*.15)], w*.36, ends=(1, .1))
    return knee, foot

def step(t, reach, lift, ground, x, back=.5):
    """Foot path: on the ground going back for `back` of the stride, then swung forward."""
    t %= 1
    if t < back: return x+reach*(1-2*t/back), ground
    u = (t-back)/(1-back); e = u*u*(3-2*u)
    return x-reach+2*reach*e, ground-lift*math.sin(math.pi*u)

def fur(p, pts, n, l, lean, w=1.7):
    c = spline(pts, 2)
    for i in range(n):
        t = p.shape.random(); x, y = c[int(t*(len(c)-1))]; a = lean+p.R.gauss(0, .32); q = l*p.shape.uniform(.4, 1.4)
        p.line([(x, y), (x+math.cos(a)*q*.55, y+math.sin(a)*q*.55+2), (x+math.cos(a+.15)*q, y+math.sin(a+.15)*q)], w*p.shape.uniform(.7, 1.6), ends=(1, .08), step=5)

def scribble(p, pts, n, off, w=1.3):
    """The pen looking for the outline, several times."""
    for i in range(n):
        o = p.shape.uniform(-off, off); a = p.shape.randint(0, max(0, len(pts)-3)); q = pts[a:a+p.shape.randint(3, len(pts))]
        p.line([p.jig(x+o*.4, y+o, 2.2) for x, y in q], w*p.shape.uniform(.7, 1.5), ends=(.3, .05), step=5, wob=.3)

def trail(p, x, y, r, t, n=9):
    """Ink that cannot keep up."""
    for i in range(n):
        u = (p.shape.random()+t) % 1; q = r*p.shape.uniform(.05, .2)*(1-u*.7)
        yy = y+p.shape.uniform(-1, 1)*r*.8+u*u*34
        p.put(INK, blob(p.R, x-u*r*3.2, yy, q, sx=1.8, n=8, j=.15))

def gob(p, head, k=1.0, gape=.5, look=(.45, .05), detail=1):
    """The face: two mismatched eyes and far too much mouth. Origin is the hinge of the jaw."""
    x, y = head; f = lambda a, b: (x+a*k, y+b*k)
    up, dn = -14-26*gape, 18+34*gape
    # throat and tongue
    p.put(INK, poly([f(-14, -20), f(40, up-14), f(96, up+4), f(18, 8), f(88, dn+2), f(40, dn+20), f(-6, 26)]))
    p.put(RED, stroke(p.R, [f(2, 6), f(40, 4+dn*.42), f(78, dn*.4), p.jig(*f(112, dn*.25-16), 4*k), p.jig(*f(128, dn*.45), 5*k)], 15*k, (1, .35), swell=.3))
    p.line([f(20, 6+dn*.25), f(60, dn*.44), f(100, dn*.32)], 2*k)
    # jaws
    p.put(INK, stroke(p.R, [f(-24, -16), f(22, up-16), f(70, up-10), f(112, up+3)], 25*k, (1, .3), swell=.35))
    p.put(INK, stroke(p.R, [f(-20, 12), f(24, dn+10), f(66, dn+13), f(98, dn-3)], 17*k, (1, .3), swell=.4))
    teeth(p, f(20, up-3), f(110, up+7), 9, 19*k, 1); teeth(p, f(30, dn+3), f(95, dn-6), 8, 16*k, -1)
    # snout: nostril flare and warts
    p.line([f(94, up-8), f(106, up-26), f(120, up-20)], 6*k)
    p.put(INK, blob(p.R, *f(60, up-21), 5*k, n=8, j=.3), blob(p.R, *f(76, up-18), 3.4*k, n=8, j=.3))
    # skull
    p.put(INK, blob(p.R, *f(-16, -16), 31*k, sx=1.15, sy=.95, n=16, j=.12))
    p.line([f(4, up-20), f(14, up-38)], 11*k); p.line([f(-22, -34), f(-28, -54)], 10*k)
    eye(p, *f(20, up-48), 21*k, look); eye(p, *f(-31, -65), 13.5*k, (look[0]*.4, .35), YELLOW)
    # scratched light on the skull
    for i in range(5*detail):
        a, b = p.shape.uniform(-38, 8), p.shape.uniform(-30, 8)
        p.line([f(a, b), f(a+p.shape.uniform(6, 16), b+p.shape.uniform(3, 9))], 1.5*k, PAPER, ends=(.5, .2), step=4)
    # spit
    for i in range(6): p.put(INK, blob(p.R, *f(p.R.uniform(100, 145), p.R.uniform(up, dn)), k*p.R.uniform(.8, 3), n=7, j=.2))

def runner(t, frame):
    """Two legs, no plan."""
    p = Page(7, frame); bob = -9*abs(math.sin(TAU*t))+4; g = 292
    hip, sh = (150, 176+bob), (212, 136+bob*1.2)
    trail(p, 120, 150, 40, t)
    limb(p, (hip[0]+8, hip[1]), step(t+.5, 66, 62, g, 158, .42), 66, 72, -1, 11)
    s = math.sin(TAU*t)
    p.line([hip, (92, 158+bob+8*s), (48, 118-14*s), (14, 128-26*s), (4, 100-20*s)], 15, ends=(1, .06))
    fur(p, [hip, (92, 158+bob+8*s), (48, 118-14*s)], 14, 17, -2.2)
    limb(p, (sh[0]-4, sh[1]+14), (sh[0]+54+16*s, sh[1]+30-34*s), 36, 40, 1, 6, 4)
    p.put(INK, blob(p.R, 176, 158+bob, 44, sx=1.25, sy=.86, n=22, j=.1, rot=-.55))
    p.put(INK, stroke(p.R, [(168, 150+bob), (222, 126+bob), (238, 96+bob*1.4), (268, 88+bob*1.6)], 40, (1, .9), swell=.3))
    fur(p, [(118, 172+bob), (150, 122+bob), (206, 98+bob), (240, 62+bob*1.5)], 34, 34, -2.75, 2.2)
    for i in range(9):  # ribs scratched out of the black
        x = 146+i*8; p.line([(x, 138+bob-i*2.4), (x+7, 156+bob-i*2.6), (x+2, 176+bob-i*3)], 2, PAPER, ends=(.3, .2))
    limb(p, hip, step(t, 66, 62, g, 150, .42), 66, 72, -1, 13)
    limb(p, (sh[0]+2, sh[1]+18), (sh[0]+58-16*s, sh[1]+34+34*s), 36, 40, 1, 7, 4)
    gob(p, (272, 92+bob*1.6), .9, .55+.45*math.sin(TAU*2*t+1))
    scribble(p, [(120, 196+bob), (160, 208+bob), (200, 196+bob), (228, 170+bob), (246, 140+bob)], 7, 9)
    scribble(p, [(112, 150+bob), (150, 116+bob), (196, 98+bob), (232, 60+bob), (270, 44+bob)], 6, 8)
    p.layers = [(c, translate(g, 0, 30)) for c, g in p.layers]
    return p, (420, 342)

def hound(t, frame):
    """Four legs at full stretch. The spine does half the running."""
    p = Page(23, frame); s = math.sin(TAU*t); c = math.cos(TAU*t); g = 232
    lift = -14*max(0, c); hip, sh = (128-10*s, 128+lift+6*s), (268+10*s, 124+lift-6*s); mid = (198, 104+lift-15*s if s < 0 else 112+lift+4*s)
    trail(p, 100, 120, 40, t, 8)
    far = lambda ph, x, r: step(ph, r, 40, g-6, x, .36)
    limb(p, (hip[0]+8, hip[1]+8), far(t+.12, 130, 84), 56, 62, 1, 8); limb(p, (sh[0]-8, sh[1]+12), far(t+.62, 276, 80), 54, 60, -1, 7)
    p.line([hip, (76, 98+lift-10*s), (36, 112+14*s), (2, 84+22*s)], 10, ends=(1, .06))
    p.put(INK, stroke(p.R, [(hip[0]-16, hip[1]+4), mid, (sh[0]+8, sh[1])], 50, (.8, .95), swell=.25))
    p.put(INK, blob(p.R, *hip, 27, n=14), blob(p.R, sh[0], sh[1]+4, 34, n=16, j=.14))
    p.put(INK, stroke(p.R, [sh, (sh[0]+34, sh[1]-20), (sh[0]+58, sh[1]-22)], 36, (1, .9)))
    fur(p, [(hip[0]-20, hip[1]-14), (mid[0], mid[1]-20), (sh[0], sh[1]-28), (sh[0]+44, sh[1]-44)], 46, 34, -2.7, 2.2)
    for i in range(10):
        x = hip[0]+34+i*10; y = mid[1]-8+abs(i-5)*1.3
        p.line([(x, y), (x+8, y+15), (x+3, y+30)], 2.1, PAPER, ends=(.3, .2))
    limb(p, hip, far(t, 122, 88), 56, 64, 1, 10); limb(p, (sh[0], sh[1]+14), far(t+.5, 272, 84), 54, 62, -1, 9)
    gob(p, (sh[0]+76, sh[1]-14), .74, .5+.5*math.sin(TAU*t+2), (.55, 0))
    scribble(p, [(hip[0]-24, hip[1]+24), (mid[0]-20, mid[1]+30), (mid[0]+30, mid[1]+32), (sh[0], sh[1]+40), (sh[0]+40, sh[1]+20)], 8, 9)
    return p, (460, 252)

def scuttler(t, frame):
    """Mostly eye. The rest is legs and regret."""
    p = Page(41, frame); g = 186; bob = 3*math.sin(TAU*2*t); cx, cy = 150, 100+bob
    for far in (1, 0):
        for i in range(4):
            x = cx-34+i*23; ph = t+(i % 2)*.5+far*.5+i*.07
            f = step(ph, 21, 22, g-far*7, cx-86+i*58, .55)
            hipx = (x, cy+12); out = -1 if i < 2 else 1
            kx = ((hipx[0]+f[0])/2+out*20, cy-46-abs(i-1.5)*6+p.R.gauss(0, 1))
            w = 7 if far else 10
            p.line([hipx, kx], w, ends=(1, .6)); p.line([kx, ((kx[0]+f[0])/2+out*7, (kx[1]+f[1])/2), f], w*.8, ends=(1, .15))
            p.put(INK, blob(p.R, *kx, w*.7, n=8, j=.3))
            fur(p, [kx, f], 5, 8, .4 if out > 0 else 2.7, 1.2)
    p.put(INK, splat(p.shape, cx, cy, 50, spikes=34, reach=1.8, drops=5, fat=.32), blob(p.R, cx, cy, 45, sx=1.12, n=20, j=.09))
    fur(p, [(cx-46, cy), (cx-20, cy-44), (cx+24, cy-44)], 24, 26, -2.1, 1.8)
    eye(p, cx+16, cy-16, 32, (.42+.1*math.sin(TAU*t), .1))
    eye(p, cx-32, cy-27, 11, (.3, .3), YELLOW, False)
    p.put(PAPER, stroke(p.R, [(cx-24, cy+20), (cx+8, cy+33), (cx+46, cy+20)], 14, (.3, .3)))
    for i in range(8): x = cx-16+i*8; p.line([(x, cy+18+3*math.sin(i*.5)), (x+2, cy+37)], 2)
    return p, (300, 200)

def typist(frame=0):
    """For the empty tab: something is writing back."""
    p = Page(66, frame); R = p.R
    p.put(WASH, splat(p.shape, 330, 210, 105, spikes=46, reach=2.4, drops=60, fat=.45))
    p.put(RED, splat(p.shape, 560, 120, 34, spikes=30, reach=3.2, drops=34))
    # hunched back
    p.put(INK, stroke(R, [(60, 420), (84, 280), (150, 190), (236, 160), (300, 170)], 88, (.9, .8), swell=.25, rough=.05))
    p.put(INK, blob(R, 128, 330, 84, sx=1, sy=1.35, n=26, j=.08))
    for i in range(12):  # he is not fully dry
        x = 52+i*14; p.line([(x, 392), p.jig(x+1, 435, 1.5), (x, 452+p.shape.random()**2*46)], p.shape.uniform(5, 15), ends=(1, .2), swell=.4)
    scribble(p, [(206, 440), (222, 380), (214, 320), (200, 270), (250, 212), (320, 210)], 9, 10, 1.8)
    fur(p, [(34, 430), (48, 280), (120, 158), (230, 112), (290, 110)], 90, 62, -2.75, 2.8)
    for i in range(11): y = 226+i*16; p.line([(110-i, y), (150-i, y+9), (186-i*2, y+2)], 2.6, PAPER, ends=(.3, .2))
    gob(p, (318, 176), 1.45, .72, (.4, .5), 3)
    # typewriter: ruled by someone who dislikes rulers
    def box(q, fill=PAPER, w=6):
        p.put(fill, poly(q))
        for i in range(len(q)):
            a, b = q[i], q[(i+1) % len(q)]; m = p.jig((a[0]+b[0])/2, (a[1]+b[1])/2, 2.5)
            p.line([a, m, b], w, ends=(.9, .6)); p.line([p.jig(*a, 4), p.jig(*m, 3), p.jig(*b, 7)], 1.6)
    box([(452, 236), (566, 226), (578, 338), (462, 342)], w=4)             # the page
    for i in range(6): p.line([(468, 254+i*13), p.jig(510, 252+i*13, 1.5), (548-(i == 5)*40, 249+i*13)], 2.6)
    p.put(INK, stroke(R, [(420, 340), (520, 335), (622, 336)], 26, (1, 1), swell=.1)); p.line([(622, 336), (650, 318), (656, 300)], 6)
    p.put(INK, blob(R, 420, 340, 18, n=10), blob(R, 626, 336, 18, n=10))
    box([(432, 356), (614, 352), (662, 446), (392, 450)], w=8)
    for r in range(3):
        for i in range(9):
            x = 430-r*9+i*(22+r*1.6); y = 384+r*20
            p.put(INK, blob(R, x, y, 7.4, sy=.8, n=9, j=.16)); p.put(PAPER, blob(R, x-1, y-1.5, 3.6, sy=.7, n=8, j=.2))
    p.line([(370, 456), (520, 452), (700, 458)], 9)
    # arms arrive last, all knuckles
    for a, b, c in (((186, 262), (300, 350), (442, 372)), ((150, 330), (290, 424), (470, 396))):
        p.line([a, p.jig((a[0]+b[0])/2, (a[1]+b[1])/2+8), b], 24, ends=(1, .6), swell=.5); p.line([b, p.jig((b[0]+c[0])/2, (b[1]+c[1])/2-12), c], 15, ends=(1, .7), swell=.5)
        p.put(INK, splat(R, *b, 14, spikes=10, reach=2.2, drops=3), blob(R, *c, 13, n=10, j=.2))
        for i in range(5):
            x = c[0]-4+i*13; p.line([c, (x+2, c[1]-20-5*(i % 2)), (x+10, c[1]+2+i), (x+12, c[1]+14+3*(i % 3))], 5.5, ends=(1, .1))
    p.put(INK, specks(p.shape, 90, (20, 20, 720, 460), .6, 5))
    p.layers = [(c, translate(g, 44, 16)) for c, g in p.layers]
    p.layers = [(c, unary_union([q for q in polys(g) if q.area > 2500 or (q.bounds[0] > 1 and q.bounds[1] > 1 and q.bounds[2] < 789)])) for c, g in p.layers]
    return p, (790, 525)

def lurker(t, frame):
    """Lives under the file list. Blinks."""
    p = Page(88, frame); R = p.R; shut = frame == 5
    p.put(INK, stroke(R, [(20, 118), (52, 78), (112, 62), (176, 76), (212, 118)], 30, (.8, .8), swell=.2), poly([(14, 126), (56, 80), (112, 62), (172, 78), (218, 126)]))
    fur(p, [(30, 100), (62, 66), (112, 50), (166, 64), (204, 100)], 44, 26, -1.57, 1.8)
    look = (-.3, .1) if frame > 6 else (.35, -.1)
    for x, y, r, f in ((88, 58, 24, 'white'), (146, 66, 16, YELLOW)):
        if shut:
            p.put(INK, blob(R, x, y, r*1.15, n=14, j=.07)); p.line([(x-r*.8, y+2), (x, y+r*.35), (x+r*.8, y)], 2.4, PAPER)
        else: eye(p, x, y, r, look, f)
    p.line([(0, 122), (70, 119), (150, 123), (238, 120)], 5, ends=(.4, .1))
    for s in (24, 176):
        for i in range(4): p.line([(s+i*11, 112), (s+3+i*11, 120), (s+2+i*11, 138+4*(i % 2))], 7, ends=(1, .1))
    return p, (240, 146)
