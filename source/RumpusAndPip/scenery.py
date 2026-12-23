"""Everything that is not a cat or a mouse."""
from math import cos, sin, pi
from draw import *
import cast

def poster():
    """New tab. He is chasing his own tail and has not noticed who is behind it."""
    C = 320; o = ''
    # a sunburst that has been left on a radiator
    R = 28; S = 5
    def ray(a, j):
        r = (40+j*34.5)*(1+(.045*sin(5*a)+.02*sin(3*a+1))*(j/7)); w = .55*(j/7)**1.6+.10*sin(j*1.1)
        return (C+r*cos(a+w), C+r*sin(a+w))
    for i in range(R):
        a, b = 2*pi*i/R, 2*pi*(i+1)/R
        o += path(smooth([ray(a, j) for j in range(8)])+smooth([ray(a+(b-a)*k/S, 7) for k in range(S+1)], start='L')+smooth([ray(b, j) for j in range(7, -1, -1)], start='L')+'Z', (MUSTARD, ORANGE, PINK, TEAL)[i % 4])
    o += path(smooth([ray(2*pi*i/60, 7) for i in range(60)], True), 'none', INK, 6)
    o += dot(C, C, 128, 128, CREAM, INK, 6)
    o += spiral(C, C, 112, 4.2, ORANGE, 9) + spiral(C, C, 112, 4.2, MUSTARD, 6, pi*.66) + spiral(C, C, 112, 4.2, TEAL, 4, pi*1.33)
    P = []
    for i in range(48): t = i/47; a = (150+t*262)*pi/180; r = 208+9*sin(t*9*pi); P.append((C+r*cos(a), C+r*sin(a)))
    def limb(i, out, bend, claws=False):
        p = P[i]; a = (150+i/47*262)*pi/180; r = 208+out*88; b = a+.24
        x, y = C+r*cos(b), C+r*sin(b); return hose(p, (x, y), bend, ORANGE, 8) + cast.paw(x, y, b*180/pi+62, 1.2, claws)
    o += limb(27, 1, .25)+limb(25, -1, -.25)+limb(43, -1, -.25)
    o += ribbon(P, lambda t: cast.body_width(t)*1.12, STRIPES, INK, 5)
    e = P[-1]; o += group(cast.cat_head(1.1), e[0]+6, e[1]-6, 142, 1.12, -1.12)
    m = 128*pi/180; o += group(group(cast.mouse_run(.1), -142, -110), C+214*cos(m), C+214*sin(m), 128+90, .78)
    return svg(640, 640, o)

def duo():
    """Sidebar floor. The safest place to stand is on him."""
    o = group(cast.cat_head(.15, look=(-3, -13)), 66, 172, -4, 1.2)
    return svg(240, 262, group(o + group(cast.mouse_stand(.6), 134, 97, 0, .74), 0, 16))

def burst():
    o = ''
    for k, c, s in ((1, ORANGE, 0), (.74, MUSTARD, .2), (.46, CREAM, .4)):
        P = []
        for i in range(26): a = 2*pi*i/26+s; r = k*(120 if i % 2 == 0 else 74)*(1+.16*sin(i*2.3)); P.append((150+r*cos(a), 150+r*sin(a)))
        o += path('M'+'L'.join(pt(p) for p in P)+'Z', c, INK, 6 if k == 1 else 4)
    return svg(300, 300, o + spiral(150, 150, 36, 2.6, PINK, 6))

def edge():
    """The seam between frame and page. Its wobble speeds up, then starts again."""
    H = 420; P = [(15+6*sin(2*pi*((y/H)*4+.55*sin(2*pi*y/H))), y) for y in [H*i/64 for i in range(-3, 68)]]
    return svg(30, H, ribbon(P, lambda t: 7.5, STRIPES, INK, 2))

def waves(a, b):
    """Tonal op-art. Seamless both ways."""
    W, H, N = 360, 360, 12; o = f'<rect width="{W}" height="{H}" fill="{a}"/>'
    def line(k, half): 
        y0 = H*(k+half)/N; return [(x, y0+22*sin(2*pi*x/W+1.6*sin(2*pi*y0/H))+9*sin(4*pi*x/W+2*pi*y0/H)) for x in range(-15, W+16, 15)]
    for k in range(-2, N+2): o += path(smooth(line(k, 0))+smooth(line(k, .5)[::-1], start='L')+'Z', b)
    return svg(W, H, o)

def drips(fills):
    """Seamless. Every drip its own width, thin at the neck and fat at the end."""
    W = 420; o = ''; D = ((0, 34, .3), (34, 26, .95), (60, 58, .12), (118, 30, .6), (148, 22, 1), (170, 50, .2), (220, 38, .75), (258, 24, .35), (282, 64, .1), (346, 28, .88), (374, 46, .25))
    for c, amp, s in fills:
        d = 'M0 -6L0 3'; x = 0; E = D[s:]+D[:s]
        for _, w, q in E:
            h = 4+amp*q; m = x+w/2; r = w*.27
            d += f'C{n(x+w*.3)} 3 {n(m-r)} {n(4+h*.2)} {n(m-r)} {n(h)}C{n(m-r*1.15)} {n(h+r*1.5)} {n(m+r*1.15)} {n(h+r*1.5)} {n(m+r)} {n(h)}C{n(m+r)} {n(4+h*.2)} {n(x+w*.7)} 3 {n(x+w)} 3'; x += w
        o += path(d+f'L{W} -6Z', c)
    return svg(W, 44, o, ' preserveAspectRatio="none"')

def bar():
    H = 180; return svg(18, H, ribbon([(9+3*sin(2*pi*y/H*2), y) for y in [H*i/24 for i in range(-2, 27)]], lambda t: 5, STRIPES, INK, 0.01))
def stripe(ink):
    """Under the open tab and first headings: four lanes, tapering into the past."""
    P = [(x, 9+2.4*sin(x/300*5*pi)) for x in range(2, 299, 9)]
    return svg(300, 18, ribbon(P, lambda t: .6+5.6*t**.8, STRIPES, ink, .8), ' preserveAspectRatio="none"')
def trail(c):
    """A rule, drawn at speed. Dashes stretch as they go."""
    o, x, g = '', 2, 3.
    while x < 590: y = 9+3*sin(x/46); o += path(f'M{n(x)} {n(y)}Q{n(x+g/2)} {n(9+3*sin((x+g/2)/46)*1.2)} {n(min(598, x+g))} {n(9+3*sin((x+g)/46))}', 'none', c, 3.4); x += g+7; g *= 1.24
    return svg(600, 18, o, ' preserveAspectRatio="none"')
def swipe():
    d = 'M0 6C40 1 130 3 298 2C290 6 300 9 292 12C299 16 288 20 294 25C200 29 90 24 22 28C40 24 8 23 4 20C30 18 0 14 10 12C24 10 2 9 0 6Z'
    return svg(300, 30, path(d, '#000'), ' preserveAspectRatio="none"')
def claws():
    o = ''.join(path(f'M{x+11} 2C{x+9} 12 {x+3} 24 {x-4} 31C{x-1} 21 {x+4} 9 {x+11} 2Z', '#000', '#000', 1.6) for x in (5, 14, 23)); return svg(36, 34, o)
def pawprint():
    return svg(24, 24, dot(12, 16, 6.6, 5.4, '#000') + dot(4, 10, 2.5, 3.3, '#000', rot=-25) + dot(9, 5, 2.6, 3.5, '#000') + dot(15.4, 5, 2.6, 3.5, '#000') + dot(20.3, 10, 2.5, 3.3, '#000', rot=25))
def star():
    P = [(20+(19 if i % 2 == 0 else 9.5)*cos(2*pi*i/16+.2), 20+(19 if i % 2 == 0 else 9.5)*sin(2*pi*i/16+.2)) for i in range(16)]
    return svg(40, 40, path('M'+'L'.join(pt(p) for p in P)+'Z', '#000'))
