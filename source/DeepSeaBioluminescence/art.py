"""Everything drawn in Deep Sea: Bioluminescence. The animals themselves come from animals.html."""
import base64, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))

def n(v): s = f'{v:.1f}'; s = s[:-2] if s.endswith('.0') else s; return '0' if s == '-0' else s
def svg(w, h, body, defs=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" height="{n(h)}">' + (f'<defs>{defs}</defs>' if defs else '') + body + '</svg>'
def dot(x, y, r, fill, o=1): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{r:.2f}" fill="{fill}"' + (f' opacity="{o:.2f}"' if o < 1 else '') + '/>'
def ring(x, y, r, col, w, extra=''): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>'
def line(p, col, w, extra=''): return '<path d="M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in p) + f'" fill="none" stroke="{col}" stroke-width="{w}"{extra}/>'
def specimen(name):
    with open(os.path.join(HERE, 'specimens', name + '.webp'), 'rb') as f: return 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()

# --- The trench ---------------------------------------------------------------------------------

def noise(rnd, gw, gh):
    g = [[rnd.random() for _ in range(gw + 2)] for _ in range(gh + 2)]
    def at(x, y):
        i, j = int(x), int(y); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
        return (g[j][i] * (1 - u) + g[j][i + 1] * u) * (1 - v) + (g[j + 1][i] * (1 - u) + g[j + 1][i + 1] * u) * v
    return at
def trench(col, w=360, h=1000, s=8):
    """Depth contours. The trench runs down the sheet, and the lines crowd together on its walls."""
    rnd = random.Random(10935); a, b = noise(rnd, 6, 12), noise(rnd, 14, 30); W, H = w // s + 1, h // s + 1
    def depth(x, y):
        c = 205 + 62 * math.sin(y / 175 + .6) + 22 * math.sin(y / 61); d = abs(x - c) / (92 + 34 * math.sin(y / 240))
        return 9.6 * math.exp(-d ** 2 * 1.25) + 2.6 * a(x / 72, y / 92) + 1.0 * b(x / 27, y / 34)
    z = [[depth(i * s, j * s) for i in range(W)] for j in range(H)]; o = ''
    for k in range(1, 13):
        seg = {}
        for j in range(H - 1):
            for i in range(W - 1):
                q = (z[j][i], z[j][i + 1], z[j + 1][i + 1], z[j + 1][i]); c = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)); e = []
                for m in range(4):
                    p, r = q[m], q[(m + 1) % 4]
                    if (p > k) != (r > k): t = (k - p) / (r - p); A, B = c[m], c[(m + 1) % 4]; e.append((round((A[0] + (B[0] - A[0]) * t) * s, 1), round((A[1] + (B[1] - A[1]) * t) * s, 1)))
                for m in range(0, len(e) - 1, 2): seg.setdefault(e[m], []).append(e[m + 1]); seg.setdefault(e[m + 1], []).append(e[m])
        while seg:                                                                          # join the pieces into long lines
            start = next((p for p, r in seg.items() if len(r) == 1), next(iter(seg))); run = [start]
            while run[-1] in seg and seg[run[-1]]:
                p = run[-1]; r = seg[p].pop(); seg[r].remove(p)
                if not seg[p]: del seg[p]
                run.append(r)
            for p in [p for p in seg if not seg[p]]: del seg[p]
            if len(run) > 6:
                d = f'M{n(run[0][0])} {n(run[0][1])}' + ''.join(f'Q{n(run[i][0])} {n(run[i][1])} {n((run[i][0] + run[i + 1][0]) / 2)} {n((run[i][1] + run[i + 1][1]) / 2)}' for i in range(1, len(run) - 1))
                o += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{1.3 if k % 5 == 0 else .7}" opacity="{.35 + .05 * k:.2f}"/>'
    return svg(w, h, o)

# --- Small lights ---------------------------------------------------------------------------------

def snow(col, seed, count, big, w=420, h=600):
    """Marine snow: crumbs of everything that lived above."""
    r = random.Random(seed); return svg(w, h, ''.join(dot(r.uniform(3, w - 3), r.uniform(3, h - 3), .5 + big * r.random() ** 3, col, r.uniform(.2, .75)) for _ in range(count)))
def wake(w=900, h=46):
    """Plankton in a touched line of water: thick at the ends, thin where the words are."""
    r = random.Random(21); o = ''
    for _ in range(330):
        x = r.random(); x = x ** 2.6 * .5 if r.random() < .5 else 1 - x ** 2.6 * .5; edge = abs(x - .5) * 2; y = h / 2 + r.gauss(0, h * .17); o += dot(x * w, y, .45 + 1.25 * r.random() ** 4 * (.4 + edge), '#000', min(1, .22 + .7 * edge ** 2 * r.random() + .1))
    return svg(w, h, o).replace('<svg ', '<svg preserveAspectRatio="none" ', 1)
def row(sizes, gap=13):
    """A row of photophores, the light organs along a fish's belly. 0 is a gap."""
    return svg(gap * len(sizes), 12, ''.join(dot(gap * (i + .5), 6, s, '#000') for i, s in enumerate(sizes) if s))
# Every kind of callout has its own arrangement, as every lanternfish species does.
ROWS = {'belly': (2.6,), 'note': (2, 2, 2, 2, 2, 0), 'summary': (3.4, 1.5, 1.5, 1.5, 0), 'info': (2.6, 0, 2.6, 0), 'todo': (2.2, 2.2, 0), 'tip': (1.3, 1.9, 2.6, 3.4, 0, 0), 'good': (3, 3, 3, 0, 0), 'ask': (3.2, 0, 1.3, 0), 'warn': (3.6, 1.4), 'fail': (2.4, 0, 0, 2.4, 2.4, 0, 0),
        'danger': (4.2, 4.2, 4.2, 0), 'bug': (1.4, 3.4, 1.4, 0, 0), 'example': (1.6, 2.6, 1.6, 2.6, 0), 'quote': (1.5,) * 8 + (0, 0)}

def salps(col, core, w=640, h=40):
    """A chain of salps: clear barrels, each with one dark seed of a gut, joined nose to tail."""
    o = ''; x = 26.0; p = []
    while x < w - 26: k = .42 + .58 * math.sin((x - 20) / (w - 40) * math.pi) ** .7; p.append((x + 12 * k, k)); x += 23.5 * k
    f = lambda x: h / 2 + 7 * math.sin(x / 62)
    for x, k in p:
        a = math.degrees(math.atan(7 / 62 * math.cos(x / 62)))
        o += f'<g transform="translate({n(x)} {n(f(x))}) rotate({n(a)}) scale({k:.2f})"><path d="M-13 -4Q-11 -9 0 -9Q11 -9 13 -4V4Q11 9 0 9Q-11 9 -13 4z" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="1.2"/>' + ''.join(f'<path d="M{q} -8.600Q{q + 2.5} 0 {q} 8.600" fill="none" stroke="{col}" stroke-width=".8" opacity=".6"/>' for q in (-7, -2, 3)) + dot(7.5, 3.5, 2.7, core) + '</g>'
    return svg(w, h, o)

# --- Tags: five animals, 16 x 16 ------------------------------------------------------------------

def tag(kind):
    k = '#000'; c = f' stroke="{k}" fill="none" stroke-width="1.3" stroke-linecap="round"'
    return svg(16, 16, {'jelly': f'<path d="M2 8a6 6 0 0 1 12 0q-1.5 1.4-3 0q-1.500 1.400-3 0q-1.500 1.400-3 0q-1.500 1.400-3 0" fill="{k}"/><path d="M4.500 10.500q-1 2 0 4M8 10.500q1 2.200 0 4.500M11.500 10.500q1 2 0 4"{c}/>',
        'comb': f'<ellipse cx="8" cy="8" rx="4.600" ry="6.600"{c}/><path d="M6.300 3.500v9M9.700 3.500v9" stroke="{k}" stroke-width="1.500" stroke-dasharray="1.300 1.300"/>',
        'squid': f'<path d="M8 1l3.600 5.500V10H4.400V6.500z" fill="{k}"/><path d="M5 11.500v3M7 11.500v3.500M9 11.500v3.500M11 11.500v3"{c}/>',
        'lantern': f'<path d="M1.500 7.500Q6 2.500 11.500 6.500L15 4v7l-3.500-2.500Q6 12 1.500 7.500z" fill="{k}"/>' + ''.join(dot(x, 13.6, .9, k) for x in (4, 7, 10)),
        'worm': f'<path d="M1.500 11c2-6 4-6 5.500-2s3.500 4 7.500-4"{c}/>' + dot(14, 4.6, 1.7, k)}[kind])

# --- Sonar ------------------------------------------------------------------------------------------

def scope(col, s=1000):
    o = ''.join(ring(500, 500, r, col, 1, f' opacity="{.75 - r / 900:.2f}"') for r in (100, 200, 300, 400, 490))
    for i in range(72): a = i * math.pi / 36; r0 = 474 if i % 6 == 0 else 482; o += line([(500 + math.cos(a) * r0, 500 + math.sin(a) * r0), (500 + math.cos(a) * 490, 500 + math.sin(a) * 490)], col, 1.2, ' opacity=".6"')
    o += ''.join(line([(500 + math.cos(a) * 26, 500 + math.sin(a) * 26), (500 + math.cos(a) * 470, 500 + math.sin(a) * 470)], col, .8, ' opacity=".28"') for a in (i * math.pi / 6 for i in range(12)))
    return svg(s, s, o)
def echo(col, floor):
    """The status bar's echo sounder: the scattering layer, which is animals, and the bottom under it."""
    r = random.Random(7); y = 19.0; p = []
    for x in range(0, 97, 3): y = min(21.5, max(15.5, y + r.uniform(-1.5, 1.5))); p.append((x, y))
    return svg(96, 24, ''.join(dot(r.uniform(0, 96), 8 + r.gauss(0, 1.5) + 1.5 * math.sin(i), .4 + .6 * r.random(), col, r.uniform(.3, .85)) for i in range(120)) + f'<path d="M0 24L' + 'L'.join(f'{n(a)} {n(b)}' for a, b in p) + f'L96 24z" fill="{floor}" opacity=".5"/>' + line(p, floor, 1.2))
