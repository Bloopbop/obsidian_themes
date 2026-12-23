"""Pen and paint: smooth curves, ribbons and rubber hoses, as SVG strings."""
from math import cos, sin, pi, hypot

INK, CREAM = '#2A1216', '#FFF4DC'
MUSTARD, ORANGE, PINK, TEAL, AVOCADO = '#F0B323', '#E2571A', '#F0408A', '#12918C', '#8A9A2B'
STRIPES = (MUSTARD, ORANGE, PINK, CREAM, TEAL)

def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0', '0') if abs(v) < .05 else f'{v:.1f}'.rstrip('0').rstrip('.')
def pt(p): return f'{n(p[0])} {n(p[1])}'

def smooth(P, closed=False, start='M'):
    """Catmull-Rom through every point."""
    N = len(P); g = (lambda i: P[i % N]) if closed else (lambda i: P[max(0, min(N-1, i))])
    d = f'{start}{pt(P[0])}'
    for i in range(N if closed else N-1):
        a, b, c, e = g(i-1), g(i), g(i+1), g(i+2)
        d += f'C{pt((b[0]+(c[0]-a[0])/6, b[1]+(c[1]-a[1])/6))} {pt((c[0]-(e[0]-b[0])/6, c[1]-(e[1]-b[1])/6))} {pt(c)}'
    return d + ('Z' if closed else '')

def path(d, fill='none', ink=None, w=4, extra=''):
    s = f' stroke="{ink}" stroke-width="{n(w)}" stroke-linejoin="round" stroke-linecap="round"' if ink else ''
    return f'<path d="{d}" fill="{fill}"{s}{extra}/>'
def dot(x, y, rx, ry=None, fill=INK, ink=None, w=4, rot=0):
    s = f' stroke="{ink}" stroke-width="{n(w)}"' if ink else ''
    r = f' transform="rotate({n(rot)} {n(x)} {n(y)})"' if rot else ''
    return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry or rx)}" fill="{fill}"{s}{r}/>'
def group(s, x=0, y=0, rot=0, sx=1, sy=None):
    return f'<g transform="translate({n(x)} {n(y)}) rotate({n(rot)}) scale({sx:.3g} {(sx if sy is None else sy):.3g})">{s}</g>'

def ribbon(P, W, colors=STRIPES, ink=INK, w=5):
    """A band along P, half-width W(t), split lengthwise into stripes."""
    N = len(P); L, k = [], len(colors)
    for i, p in enumerate(P):
        a, b = P[max(0, i-1)], P[min(N-1, i+1)]; dx, dy = b[0]-a[0], b[1]-a[1]; h = hypot(dx, dy) or 1
        L.append((p, (-dy/h, dx/h), W(i/(N-1))))
    edge = lambda f: [(p[0]+m[0]*r*f, p[1]+m[1]*r*f) for p, m, r in L]
    band = lambda f, g: smooth(edge(f)) + smooth(edge(g)[::-1], start='L') + 'Z'
    o = path(band(-1, 1), colors[-1], ink, w*2)
    for j, c in enumerate(colors): o += path(band(-1+2*j/k, 1 if j == k-1 else -1+2*(j+1)/k+.02), c)
    return o

def hose(a, b, bend, fill, r=6):
    """A boneless limb."""
    mx, my = (a[0]+b[0])/2, (a[1]+b[1])/2; dx, dy = b[0]-a[0], b[1]-a[1]
    d = f'M{pt(a)}Q{pt((mx-dy*bend, my+dx*bend))} {pt(b)}'
    return path(d, 'none', INK, r*2+7) + path(d, 'none', fill, r*2)

def spiral(x, y, r, turns=2.4, ink=INK, w=3, a0=0, sx=1):
    m = int(turns*9); P = [(x+sx*r*(i/m)*cos(a0+i/m*turns*2*pi), y+r*(i/m)*sin(a0+i/m*turns*2*pi)) for i in range(m+1)]
    return path(smooth(P), 'none', ink, w)

def svg(w, h, body, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(w)}" height="{n(h)}" viewBox="0 0 {n(w)} {n(h)}"{extra}>{body}</svg>'

def flipbook(w, h, frames, dur):
    """One image that plays its own frames, so off-screen it costs nothing."""
    N = len(frames); o = ''
    for i, f in enumerate(frames):
        v = ';'.join('inline' if j == i else 'none' for j in range(N))
        o += f'<g display="{"inline" if i == 0 else "none"}">{f}<animate attributeName="display" values="{v}" dur="{dur}s" calcMode="discrete" repeatCount="indefinite"/></g>'
    return svg(w, h, o)
