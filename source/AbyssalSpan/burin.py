"""The engraving tool. Shapes are shaded only by lines that swell and thin with the light.

A stroke is a run of points with a half-width at each. engrave() lays parallel strokes
across a shape; the caller's own loops can lay them along any curve.
"""
import math

def lerp(a, b, t): return a + (b - a) * t
def clamp(v, lo=0.0, hi=1.0): return lo if v < lo else hi if v > hi else v
def smooth(a, b, v): t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t)

def noise(*k):
    """Repeatable value from 0 to 1 for a set of whole numbers."""
    h = 2166136261
    for i in k: h = ((h ^ (int(i) & 0xffffffff)) * 16777619) & 0xffffffff
    h ^= h >> 13; h = (h * 1274126177) & 0xffffffff
    return ((h ^ (h >> 16)) & 0xffff) / 65535
def wave(x, seed=0):
    """Smooth 1-D noise from 0 to 1."""
    i = math.floor(x); f = x - i; f = f * f * (3 - 2 * f)
    return lerp(noise(i, seed), noise(i + 1, seed), f)

def spline(p, closed=False, step=8):
    """Catmull-Rom curve through the points, sampled."""
    n = len(p); out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (p[(i + k) % n] if closed else p[min(max(i + k, 0), n - 1)] for k in (-1, 0, 1, 2))
        m = max(2, int(math.dist(b[:2], c[:2]) / step))
        for j in range(m):
            t = j / m; t2 = t * t; t3 = t2 * t
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t2 + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t3) for k in range(len(b))))
    if not closed: out.append(tuple(p[-1]))
    return out

def limb(p, step=8):
    """Outline of a tapering limb. Each point is (x, y, half-width)."""
    s = spline(p, step=step); l, r = [], []
    for i, (x, y, w) in enumerate(s):
        x0, y0, _ = s[max(i - 1, 0)]; x1, y1, _ = s[min(i + 1, len(s) - 1)]
        d = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / d, (x1 - x0) / d; w = max(w, .1)
        l.append((x + nx * w, y + ny * w)); r.append((x - nx * w, y - ny * w))
    return l + r[::-1]

def _thin(p, tol):
    """Drop points that a straight line would pass through anyway."""
    if len(p) < 3: return p
    keep = [0]; stack = [(0, len(p) - 1)]; mark = {0, len(p) - 1}
    while stack:
        a, b = stack.pop()
        (ax, ay), (bx, by) = p[a], p[b]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-9; best, k = tol, 0
        for i in range(a + 1, b):
            d = abs((p[i][0] - ax) * dy - (p[i][1] - ay) * dx) / L if L > 1e-6 else math.dist(p[i], p[a])
            if d > best: best, k = d, i
        if k: mark.add(k); stack += [(a, k), (k, b)]
    return [p[i] for i in sorted(mark)]

def path(p, closed=True, tol=.25):
    """Compact path data in tenths of a unit; draw it inside scale(.1)."""
    q = [(round(x * 10), round(y * 10)) for x, y in _thin(p, tol)]
    out = [f'M{q[0][0]} {q[0][1]}l']; px, py = q[0]; first = True
    for x, y in q[1:]:
        dx, dy = x - px, y - py
        if not (dx or dy): continue
        out.append(('' if first or dx < 0 else ' ') + str(dx) + ('' if dy < 0 else ' ') + str(dy)); px, py = x, y; first = False
    return '' if first else ''.join(out) + ('z' if closed else '')

def stroke(pts, w, least=.18, tol=.25):
    """One cut line. Where the width falls below `least`, the tool lifts."""
    out, run = [], []
    def flush():
        if len(run) > 1:
            l, r = [], []
            for i, (x, y, h) in enumerate(run):
                x0, y0, _ = run[max(i - 1, 0)]; x1, y1, _ = run[min(i + 1, len(run) - 1)]
                d = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / d * h, (x1 - x0) / d * h
                l.append((x + nx, y + ny)); r.append((x - nx, y - ny))
            out.append(path(l + r[::-1], tol=tol))
        run.clear()
    for (x, y), h in zip(pts, w):
        if h < least:
            if run: run.append((x, y, .02)); flush()
        else: run.append((x, y, h))
    flush()
    return ''.join(out)

class Form:
    """A silhouette that knows how far any point is from its edge, and which way that edge faces."""
    def __init__(s, poly, cell=3):
        s.poly, s.c = poly, cell
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        s.x0, s.y0 = min(xs) - cell * 2, min(ys) - cell * 2
        s.w, s.h = int((max(xs) - s.x0) / cell) + 4, int((max(ys) - s.y0) / cell) + 4
        big = 1e6; s.d = d = [[0.0] * s.w for _ in range(s.h)]
        for j in range(s.h):
            y = s.y0 + j * cell; hits = []
            for (ax, ay), (bx, by) in zip(poly, poly[1:] + poly[:1]):
                if (ay > y) != (by > y): hits.append((ax + (y - ay) / (by - ay) * (bx - ax), 1 if by > ay else -1))
            hits.sort(); wind = 0; k = 0
            for i in range(s.w):                       # non-zero winding, so overlapping loops stay solid
                x = s.x0 + i * cell
                while k < len(hits) and hits[k][0] <= x: wind += hits[k][1]; k += 1
                if wind: d[j][i] = big
        a, b = cell, cell * 1.414                      # two-pass distance
        for j in range(1, s.h - 1):
            for i in range(1, s.w - 1):
                if d[j][i]: d[j][i] = min(d[j][i], d[j][i-1] + a, d[j-1][i] + a, d[j-1][i-1] + b, d[j-1][i+1] + b)
        for j in range(s.h - 2, 0, -1):
            for i in range(s.w - 2, 0, -1):
                if d[j][i]: d[j][i] = min(d[j][i], d[j][i+1] + a, d[j+1][i] + a, d[j+1][i+1] + b, d[j+1][i-1] + b)
    def depth(s, x, y):
        fx, fy = (x - s.x0) / s.c, (y - s.y0) / s.c; i, j = int(fx), int(fy)
        if i < 0 or j < 0 or i >= s.w - 1 or j >= s.h - 1: return 0
        fx -= i; fy -= j; d = s.d
        return lerp(lerp(d[j][i], d[j][i+1], fx), lerp(d[j+1][i], d[j+1][i+1], fx), fy)
    def lit(s, x, y, light, soft):
        """How brightly a rounded form would catch light arriving from direction `light`."""
        d = s.depth(x, y)
        if d <= 0: return -1
        e = s.c * 1.5
        gx, gy = s.depth(x + e, y) - s.depth(x - e, y), s.depth(x, y + e) - s.depth(x, y - e); g = math.hypot(gx, gy) or 1
        return clamp(1 - d / soft) * max(0, -(gx * light[0] + gy * light[1]) / g)

def engrave(form, angle, gap, tone, width, bend=0, step=4, least=.2):
    """Parallel strokes across a form. tone(x, y) from 0 to 1 sets the swell; bend bows the lines."""
    if not isinstance(form, Form): form = Form(form)
    ca, sa = math.cos(angle), math.sin(angle)
    cx, cy = form.x0 + form.w * form.c / 2, form.y0 + form.h * form.c / 2; R = math.hypot(form.w, form.h) * form.c / 2; out = []
    k = -int(R / gap) - 1
    while k * gap < R + abs(bend):
        P, W = [], []; n = int(2 * R / step)
        for i in range(n + 1):
            u = -R + i * step; v = k * gap + bend * (u / R) ** 2 + (wave(u / 40, k) - .5) * gap * .35
            x, y = cx + u * ca - v * sa, cy + u * sa + v * ca
            d = form.depth(x, y)
            P.append((x, y)); W.append(tone(x, y) * width if d > gap * .3 else 0)
        out.append(stroke(P, W, least)); k += 1
    return ''.join(out)
