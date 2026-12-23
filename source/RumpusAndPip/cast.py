"""The two of them. Original characters, drawn from scratch.

Rumpus, a cat with no bones, made of melting ribbon.  Pip, a mouse who is mostly ears and has never once worried.
"""
from math import cos, sin, pi
from draw import *

# --- Rumpus -----------------------------------------------------------------
def cat_head(jaw=1, a0=0, look=None):
    """Faces right. Origin is the neck; roughly 130 wide."""
    o = ''
    # one tall ear, one that gave up halfway
    o += path('M6 -40C-16 -72 -26 -100 -34 -122C-8 -112 28 -86 44 -56Z', ORANGE, INK, 5) + path('M8 -54C-4 -74 -12 -90 -18 -104C0 -94 18 -78 28 -60Z', PINK)
    o += path('M66 -58C72 -82 82 -100 92 -110C106 -108 126 -98 136 -84C122 -90 112 -88 108 -82C108 -70 106 -60 102 -46Z', ORANGE, INK, 5) + path('M78 -60C82 -76 88 -88 95 -96C97 -84 97 -70 94 -56Z', PINK)
    # mouth first: a cavern with a flapping tongue
    y = 24+26*jaw
    o += path(f'M14 6C16 {n(y+8)} 50 {n(y+22)} 92 {n(y-2)}C112 {n(y-12)} 124 12 118 -2Z', INK, INK, 5)
    o += path(f'M36 {n(y-1)}C34 {n(y-20)} 72 {n(y-24)} 84 {n(y-6)}C74 {n(y+7)} 50 {n(y+9)} 36 {n(y-1)}Z', PINK)
    # skull: wide, flat, ragged at the cheek
    o += path('M-12 -8C-20 -44 12 -68 54 -68C96 -68 126 -46 130 -20C134 -2 124 8 108 6C84 2 64 12 44 20C36 24 28 26 20 26L8 38L2 24L-14 30L-10 14L-26 12Z', MUSTARD, INK, 5)
    o += path('M-9 -8C-13 -32 2 -50 18 -58C8 -34 6 -8 14 24L8 33L4 20L-9 25L-6 11L-18 9Z', ORANGE) + path('M24 -60C14 -36 14 -10 24 23L34 21C24 -10 26 -38 38 -64Z', TEAL)
    # teeth
    for x, y0, h in ((54, 14, 12), (69, 8, 10), (84, 5, 10), (100, 6, 15)): o += path(f'M{x-7} {y0}L{x+8} {y0-3}L{x+2} {y0+h}Z', CREAM, INK, 2.5)
    # hypnotised eyes
    for x, y0, rx, ry in ((98, -42, 17, 24), (65, -40, 21, 28)):
        o += dot(x, y0, rx, ry, CREAM, INK, 4.5, -8)
        if look: o += dot(x+look[0], y0+look[1], 6, 8)
        else: o += spiral(x, y0, ry*.8, 2.3, INK, 3, a0+x, rx/ry)
    o += path('M112 -20C118 -27 132 -27 135 -20C134 -12 128 -7 123 -7C118 -8 112 -13 112 -20Z', TEAL, INK, 4)
    for dy, b in ((-4, -20), (3, 2), (10, 20)): o += path(f'M98 {dy}C72 {dy+b*.3:.0f} 30 {dy+b:.0f} -8 {dy+b*1.7:.0f}', 'none', INK, 2.2)
    return o

def paw(x, y, r=0, s=1, claws=False):
    o = ''
    if claws: o += ''.join(path(f'M{a} {b-4}L{a+17} {b+c}L{a} {b+5}Z', CREAM, INK, 3) for a, b, c in ((14, -11, -5), (18, 0, 1), (13, 11, 6)))
    o += path('M-16 -10C-10 -20 8 -20 18 -13C26 -8 26 9 18 13C8 19 -10 18 -16 10Z', MUSTARD, INK, 4.5) + path('M8 -6L20 -6M9 5L20 5', 'none', INK, 2.5)
    return group(o, x, y, r, s)

def body_width(t):
    K = ((0, 2), (.1, 11), (.28, 15), (.42, 12), (.54, 30), (.68, 25), (.86, 30), (1, 15))
    for (a, u), (b, v) in zip(K, K[1:]):
        if t <= b: f = (t-a)/(b-a); f = f*f*(3-2*f); return u+(v-u)*f
    return K[-1][1]

CAT = (500, 250)
def cat_run(f):
    """Gallop, with one arm permanently swiping."""
    ph = 2*pi*f; G = 232; st = sin(ph)
    P = []
    for i in range(23):
        t = i/22; amp = 30*(1-t)**1.2+9
        P.append((14+t*(322+10*st), 126-24*sin(pi*min(1, t*1.05))*(.7-.5*st)+amp*sin(t*2*pi*1.25-ph)))
    hip, sh = P[12], P[19]; o = ''
    def leg(root, a, col, reach, back):
        x = root[0]+reach*cos(a)+back; lift = max(0, sin(a))*46; y = G-13-lift
        return hose((root[0], root[1]+14), (x-6, y-4), .28 if cos(a) < 0 else -.22, col) + paw(x, y, -sin(a)*28, .9)
    o += leg(hip, -ph+.7, AVOCADO, 72, 0) + leg(sh, -ph+pi+.5, AVOCADO, 66, 12)
    o += ribbon(P, body_width)
    o += leg(hip, -ph, ORANGE, 74, 0)
    e = P[-1]; o += group(cat_head(.75+.35*st, -ph), e[0]-6, e[1]-2, -7+6*st, .95)
    q = -ph*1; hx, hy = sh[0]+138+24*cos(q), sh[1]+34+42*sin(q)      # the swipe
    for k in (2, 1):                                                     # and where it just was
        r = q-k*.55; ax, ay = sh[0]+138+24*cos(r), sh[1]+34+42*sin(r)
        o += dot(ax, ay, 17-3*k, 12-2*k, (ORANGE, PINK)[k-1])
    o += hose((sh[0]+4, sh[1]+18), (hx-8, hy), .24*sin(q), ORANGE, 7) + paw(hx, hy, 22*sin(q), 1.05, True)
    return o

BALL = (300, 300)
def cat_ball():
    """What is left of the cat after the wall."""
    o = ''
    for a, r in ((20, 104), (105, 98), (165, 108), (250, 102)):
        t = a*pi/180; x, y = 130+r*cos(t), 130+r*sin(t)
        o += hose((130+50*cos(t), 130+50*sin(t)), (x, y), .3, ORANGE, 6) + paw(x, y, a+15, .85)
    P = []
    for i in range(40): t = i/39; a = t*4.3*pi+.6; r = 8+t*66; P.append((130+r*cos(a), 130+r*sin(a)))
    o += dot(130, 130, 84, 84, ORANGE, INK, 6)
    o += ribbon(P, lambda t: 3+14*t, STRIPES, INK, 2.5)
    return group(o + group(cat_head(1.1), 150, 78, -40, .6), 20, 24)

# --- Pip ----------------------------------------------------------------------
def ear(x, y, r, rot=0, sq=1):
    o = ''
    for k, c in ((1, PINK), (.76, CREAM), (.55, TEAL), (.34, MUSTARD), (.15, INK)): o += dot(0, 0, r*k*sq, r*k, c, INK if k == 1 else None, 4.5)
    return group(o, x, y, rot)

def mouse_top(lid=.5, look=-5, smile=1):
    """Head and body are the same drop. Origin mid-body, faces right."""
    o = path('M-34 14C-38 -18 -8 -36 20 -30C40 -26 56 -8 70 -2C74 4 66 12 54 13C40 34 -28 44 -34 14Z', PINK, INK, 4.5)
    o += path('M-20 20C-6 34 26 30 40 17C24 18 -2 10 -20 20Z', CREAM) + dot(70, 0, 7, 6, INK)
    o += dot(30, -12, 11, 14, CREAM, INK, 3.5) + dot(30+look, -9, 4, 6)
    o += path(f'M18.5 -12C19 -30 41 -30 41.5 -12L41 {n(-22+lid*14)}L19 {n(-22+lid*14)}Z', ORANGE, INK, 3)
    o += path('M34 13C42 14 52 10 55 3' if smile else 'M40 10L54 6', 'none', INK, 3)
    return o + path('M58 4L44 -1M58 7L42 8', 'none', INK, 1.8)

MOUSE = (240, 180)
def mouse_run(f):
    ph = 2*pi*f; b = 4*sin(ph*2); cx, cy = 142, 100+b; o = ''
    T = [(cx-30-i*13, cy+12-i*1.5+(3+i*2.2)*sin(i*.85+ph)) for i in range(8)]
    o += path(smooth(T), 'none', INK, 9) + path(smooth(T), 'none', TEAL, 4)
    o += ear(cx-6, cy-52, 31, -38+5*sin(ph), .8)
    o += hose((cx+22, cy+20), (cx+44+12*cos(ph), cy+36+9*sin(ph)), .3, PINK, 3.5)
    # legs have become a wheel
    wx, wy = cx-2, 144
    for k, c in ((29, ORANGE), (21, MUSTARD), (13, TEAL)): o += dot(wx, wy, k*1.12, k, c, INK if k == 29 else None, 4)
    o += spiral(wx, wy, 24, 1.6, INK, 2.5, -ph)
    for i in range(4):
        a = ph+i*pi/2; x, y = wx+33*cos(a), wy+25*sin(a)
        o += group(path('M-12 -5C-4 -10 14 -8 16 1C15 8 -8 8 -12 5Z', CREAM, INK, 3.5), x, y, a*180/pi+90, .82)
    o += mouse_top_at(cx, cy)
    return o + ear(cx-24, cy-34, 36, -30+6*sin(ph+1), .86)
def mouse_top_at(x, y, **k): return group(mouse_top(**k), x, y, -5)

def mouse_stand(lid=.5):
    """Leaning on nothing. Origin between the feet."""
    o = path('M-24 -26C-60 -20 -52 14 -78 4', 'none', INK, 9) + path('M-24 -26C-60 -20 -52 14 -78 4', 'none', TEAL, 4)
    for x in (-10, 14): o += hose((x, -30), (x+2, -5), .1, PINK, 3.5) + path(f'M{x-6} 0C{x-6} -12 {x+18} -11 {x+20} 0Z', CREAM, INK, 3.5)
    o += ear(-2, -108, 31, 8, .9) + group(mouse_top(lid, 5), 2, -54, -12) + ear(-32, -90, 35, -14, .92)
    return o + hose((4, -40), (-20, -34), 1.0, PINK, 3.5)
