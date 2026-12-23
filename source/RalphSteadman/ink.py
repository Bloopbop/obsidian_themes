"""A simulated dip pen. Every shape in the theme (letters, monsters, splats) is made of these strokes."""
import math, random
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union

def spline(pts, step=3.0, closed=False):
    """Catmull-Rom through pts, resampled roughly every `step` units."""
    if len(pts) == 2 and not closed:
        P = [pts[0], pts[0], pts[1], pts[1]]
    elif closed:
        P = [pts[-1]] + list(pts) + [pts[0], pts[1]]
    else:
        P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i-1:i+3]
        n = max(2, int(math.dist(b, c) / step))
        for k in range(n):
            t = k / n
            out.append(tuple(.5*(2*b[j] + (c[j]-a[j])*t + (2*a[j]-5*b[j]+4*c[j]-d[j])*t*t
                                 + (3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    out.append(P[-2])
    return out

def poly(points):
    p = Polygon(points)
    return p if p.is_valid else p.buffer(0)

def stroke(R, pts, w, ends=(.5, .15), rough=.12, step=3.0, wob=0.0, swell=.35):
    """One pull of the nib. w: full width. ends: fraction of width at start and finish."""
    c = spline(pts, step); n = len(c)
    if n < 2: return Point(pts[0]).buffer(w/2)
    ph, fr = R.uniform(0, 6.28), R.uniform(1.2, 2.6)
    L, Q, drift = [], [], 0
    for i, (x, y) in enumerate(c):
        t = i/(n-1)
        x1, y1 = c[max(i-1, 0)]; x2, y2 = c[min(i+1, n-1)]
        h = math.hypot(x2-x1, y2-y1) or 1
        nx, ny = -(y2-y1)/h, (x2-x1)/h
        env = min(1, ends[0]+(1-ends[0])*min(1, t*4), ends[1]+(1-ends[1])*min(1, (1-t)*2.6))
        q = w/2*env*(1-swell/2+swell*math.sin(ph+t*fr*6.28)/2)
        drift = drift*.86 + R.uniform(-1, 1)*wob
        x += nx*drift; y += ny*drift
        e = lambda: q*(1+R.uniform(-rough, rough)) + (R.random() < .06)*w*rough*R.random()
        a, b = e(), e()
        L.append((x+nx*a, y+ny*a)); Q.append((x-nx*b, y-ny*b))
    return poly(L+Q[::-1])

def blob(R, x, y, r, sx=1, sy=1, n=26, j=.12, rot=0):
    k = [1+R.uniform(-j, j) for _ in range(n)]
    ca, sa = math.cos(rot), math.sin(rot)
    P = []
    for i in range(n):
        a = i/n*2*math.pi; u, v = math.cos(a)*r*sx*k[i], math.sin(a)*r*sy*k[i]
        P.append((x+u*ca-v*sa, y+u*sa+v*ca))
    return poly(spline(P, max(1, r/9), closed=True))

def splat(R, x, y, r, spikes=16, reach=2.6, drops=14, aim=None, spread=3.14, fat=.6):
    """Ink thrown at paper. aim (radians) throws it one way."""
    g = [blob(R, x, y, r*.72, n=18, j=.22)]
    ang = lambda i, n: (i/n*6.283+R.uniform(-.2, .2)) if aim is None else aim+R.gauss(0, spread/2)
    for i in range(spikes):
        a = ang(i, spikes); l = r*(.8+(reach-.8)*R.random()**2.2); w = r*fat*R.uniform(.06, .3)
        tip = (x+math.cos(a)*l, y+math.sin(a)*l)
        g.append(stroke(R, [(x+math.cos(a)*r*.4, y+math.sin(a)*r*.4), tip], w*1.7, (1.0, .12), step=max(1.2, r/12), swell=.1))
        if R.random() < .6: g.append(blob(R, *tip, w*R.uniform(.35, .95), n=8, j=.15))
    for i in range(drops):
        a = ang(i, max(1, drops))+R.uniform(-.2, .2); l = r*R.uniform(1.1, reach*1.45); q = r*(.02+.13*R.random()**3)
        s = 1+R.random()*1.6
        g.append(blob(R, x+math.cos(a)*l, y+math.sin(a)*l, q, sx=s, n=8, j=.12, rot=a))
    return unary_union(g)

def specks(R, n, box, a, b):
    x0, y0, x1, y1 = box
    return unary_union([blob(R, R.uniform(x0, x1), R.uniform(y0, y1), a+(b-a)*R.random()**4, n=7, j=.2) for _ in range(n)])

def polys(g):
    if g.is_empty: return []
    if g.geom_type == 'Polygon': return [g]
    return [p for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon']
