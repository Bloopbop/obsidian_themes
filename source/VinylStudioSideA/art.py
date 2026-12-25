"""Everything drawn in code: sleeves, sleeve art, foam, grooves and the 45 adapter. The hardware comes from studio.html."""
import base64, math, os, random
HERE = os.path.dirname(os.path.abspath(__file__))

def hardware(name):
    with open(os.path.join(HERE, 'hardware', name + '.webp'), 'rb') as f: return 'data:image/webp;base64,' + base64.b64encode(f.read()).decode()
def svg(w, h, body, extra=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}>{body}</svg>'
def n(v): return f'{v:.2f}'.rstrip('0').rstrip('.')

def grain(alpha):
    """Fine noise. It keeps the lamp's glow from breaking into bands."""
    return svg(160, 160, f'<filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .47  0 0 0 0 .42  0 0 0 {alpha} 0"/></filter><rect width="160" height="160" filter="url(#g)"/>')

def foam(hi, mid, lo):
    """Acoustic foam: squares of wedges, turned a quarter each time."""
    c = 32; w = c / 4; out = f'<rect width="{2 * c}" height="{2 * c}" fill="{mid}"/>'
    for gx in range(2):
        for gy in range(2):
            for i in range(4):
                a, b = (gx * c + i * w, gy * c), (gx * c, gy * c + i * w)
                if (gx + gy) % 2: out += f'<path d="M{n(a[0])} {a[1]}h{n(w / 2)}v{c}h-{n(w / 2)}z" fill="{hi}"/><path d="M{n(a[0] + w - 1.4)} {a[1]}h1.4v{c}h-1.4z" fill="{lo}"/>'
                else: out += f'<path d="M{b[0]} {n(b[1])}h{c}v{n(w / 2)}h-{c}z" fill="{hi}"/><path d="M{b[0]} {n(b[1] + w - 1.4)}h{c}v1.4h-{c}z" fill="{lo}"/>'
    return svg(2 * c, 2 * c, out)

def pegboard(dot, seam):
    """The perforated ceiling tile of a 1960s control room."""
    s, g = 156, 12
    return svg(s, s, ''.join(f'<circle cx="{x}" cy="{y}" r="1.25"/>' for x in range(g // 2, s, g) for y in range(g // 2, s, g)).join((f'<g fill="{dot}">', '</g>')) + f'<path d="M0 .5h{s}M.5 0v{s}" stroke="{seam}"/>')

def groove(a, b):
    """A rule: the wall of a stereo groove under the microscope, with a loud passage in the middle."""
    r = random.Random(33); W, H = 720, 34; out = ''
    ph = [(r.uniform(0, 6.28), f, w) for f, w in ((.021, 1), (.047, .8), (.093, .55), (.19, .3))]
    for k in range(7):
        pts = []
        for i in range(0, W + 1, 4):
            loud = math.exp(-((i - 360) / 190) ** 2) * (.55 + .45 * math.sin(i * .017 + 1.1) ** 2); fade = math.sin(math.pi * i / W) ** .5 if 0 < i < W else 0
            lean = (k - 3) / 3; y = H / 2 + (k - 3) * 4.1 + loud * 3.1 * sum(w * math.sin(f * i + p + (.5 * lean if j > 1 else 0)) for j, (p, f, w) in enumerate(ph))
            pts.append(f'{i} {n(y)}')
        out += f'<path d="M{"L".join(pts)}" stroke="{a if k % 2 == 0 else b}" stroke-width="{1.5 if k == 3 else 1}" opacity="{n(1 - .2 * abs(k - 3))}"/>'
    return svg(W, H, f'<defs><linearGradient id="f"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="#fff"/><stop offset=".7" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="m"><rect width="{W}" height="{H}" fill="url(#f)"/></mask></defs><g fill="none" mask="url(#m)">{out}</g>')

def adapter():
    """The plastic spider that lets a 45 sit on an LP spindle. A mask."""
    arms = ''.join(f'<g transform="rotate({k * 120} 12 12)"><path d="M12 7.6C13.6 4.2 17.6 4 19.8 7.1C21 8.9 21.3 11.2 20.7 13.2C18.4 13.7 16.3 12.6 15.2 10.6C14.6 9.3 13.5 8.2 12 7.6Z"/></g>' for k in range(3))
    return svg(24, 24, f'<defs><mask id="m"><rect width="24" height="24" fill="#fff"/><g fill="#000">{arms}<circle cx="12" cy="12" r="1.9"/></g></mask></defs><circle cx="12" cy="12" r="11.6" mask="url(#m)"/>')

def strobe(dot, metal, edge):
    """The platter's rim, 320 mm across. The dots of a real one hold still when the speed is right, so these do."""
    ring = ''.join(f'<circle cx="160" cy="160" r="{r}" stroke="{dot}" stroke-width="{w}" stroke-dasharray="{n(2 * math.pi * r / c * .5)} {n(2 * math.pi * r / c * .5)}"/>' for r, w, c in ((150.2, 1.5, 200), (153, 1.9, 180), (156.2, 1.7, 216)))
    return svg(320, 320, f'<g fill="none"><circle cx="160" cy="160" r="152.5" stroke="{metal}" stroke-width="13.4"/><circle cx="160" cy="160" r="159.2" stroke="{edge}" stroke-width=".8"/>{ring}</g>')

A, O, R, T, K, C = '#F2A53A', '#DE6B22', '#A93B1C', '#17736C', '#1C1713', '#EFE1C2'
def sleeve(k):
    """Five sleeves. A tab's first letter picks one."""
    b = {'sun': f'<rect width="40" height="40" fill="{R}"/><circle cx="20" cy="27" r="13" fill="{A}"/>' + ''.join(f'<path d="M0 {y}h40v{h}h-40z" fill="{R}"/>' for y, h in ((26, 1.6), (30.5, 2.4), (35.5, 4.5))),
         'arch': f'<rect width="40" height="40" fill="{C}"/>' + ''.join(f'<circle cx="20" cy="40" r="{r}" fill="{c}"/>' for r, c in ((30, R), (24, O), (18, A), (12, C), (6, T))),
         'dots': f'<rect width="40" height="40" fill="{T}"/>' + ''.join(f'<circle cx="{7 + x * 13}" cy="{7 + y * 13}" r="{4.6 if (x + y) % 2 else 2.6}" fill="{C if (x + 2 * y) % 3 else A}"/>' for x in range(3) for y in range(3)),
         'bars': f'<rect width="40" height="40" fill="{C}"/>' + ''.join(f'<path d="M{x} {40 - h}h5v{h}h-5z" fill="{c}"/>' for x, h, c in ((3, 14, T), (10, 26, K), (17, 34, O), (24, 22, K), (31, 30, T))),
         'wave': f'<rect width="40" height="40" fill="{A}"/>' + ''.join(f'<path d="M-2 {y}C8 {y - 13} 14 {y - 13} 20 {y}S34 {y + 13} 42 {y}V50H-2z" fill="{c}"/>' for y, c in ((14, O), (22, R), (30, K)))}[k]
    return svg(40, 40, b)
