"""Makes the photographs in plates/. You only need this to change the Moon itself.

  python3 source/Apollo11TranquilityBase/moon.py [far|near|base]      (about a minute; macOS, for sips)

The ground is a height map of craters, lit from the left by a sun 11 degrees up, as it was
at the landing. It is invented terrain, not a map of the real site.
"""
import math, os, random, struct, subprocess, sys, tempfile, zlib
HERE = os.path.dirname(os.path.abspath(__file__))

def smooth(a, b, v): t = min(1, max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t)

def field(W, H, cell, amp, rnd, octaves=4):
    """Rolling ground: a few layers of soft noise."""
    out = [[0.0] * W for _ in range(H)]
    for o in range(octaves):
        gw, gh = int(W / cell) + 3, int(H / cell) + 3; g = [[rnd.random() - .5 for _ in range(gw)] for _ in range(gh)]
        xs = []
        for x in range(W): i, f = divmod(x / cell, 1); xs.append((int(i), f * f * (3 - 2 * f)))
        for y in range(H):
            j, f = divmod(y / cell, 1); j = int(j); f = f * f * (3 - 2 * f); a, b = g[j], g[j + 1]; row = out[y]
            mix = [a[i] + (b[i] - a[i]) * f for i in range(gw)]
            for x, (i, u) in enumerate(xs): row[x] += (mix[i] + (mix[i + 1] - mix[i]) * u) * amp
        cell /= 2.1; amp /= 2.3
    return out

def crater(h, cx, cy, R, depth, rim=.2, worn=.6):
    """A bowl with a raised, slightly uneven rim. Worn craters have rounder lips."""
    H, W = len(h), len(h[0]); reach = R * 2.2; p, q, big = cx * 1.7, cy * 2.3, R > 12
    for y in range(max(0, int(cy - reach)), min(H, int(cy + reach) + 1)):
        dy = y - cy; s = reach * reach - dy * dy
        if s <= 0: continue
        s = math.sqrt(s); row = h[y]
        for x in range(max(0, int(cx - s)), min(W, int(cx + s) + 1)):
            dx = x - cx; t = math.sqrt(dx * dx + dy * dy) / R
            if big: a = math.atan2(dy, dx); t *= 1 + .035 * math.sin(3 * a + p) + .025 * math.sin(5 * a + q) + .016 * math.sin(11 * a + p + q)
            if t < 1: u = math.sin(t * 1.5708); row[x] += depth * ((1 + rim) * (worn * u * u + (1 - worn) * t * t) - 1)
            elif t < 2: v = 2 - t; row[x] += depth * rim * v * v * (3 - 2 * v) * (.55 + .45 * v)
def boulder(h, cx, cy, R):
    """A broken block: a few flat faces, wider than it is tall."""
    f = [(math.cos(k * 1.05 + cx) , math.sin(k * 1.05 + cx), .62 + .38 * ((cx * (k + 3) * 7.31 + cy * 3.7) % 1)) for k in range(6)]
    for y in range(max(0, int(cy - R)), min(len(h), int(cy + R) + 2)):
        for x in range(max(0, int(cx - R)), min(len(h[0]), int(cx + R) + 2)):
            d = max(((x - cx) * a + (y - cy) * b) / (R * c) for a, b, c in f)
            if d < 1: h[y][x] += R * .62 * min(1, (1 - d) * 2.2)

def scatter(h, rnd, small, big, density, depth, keep=lambda x, y, r: True):
    """Craters in the proportions the Moon has them: halve the size, four times as many."""
    H, W = len(h), len(h[0]); r = big
    while r > small:
        for _ in range(int(density * W * H / (r * r)) + 1):
            R = r * rnd.uniform(.72, 1.0); x, y = rnd.uniform(-R, W + R), rnd.uniform(-R, H + R); age = rnd.random() ** 1.6
            if keep(x, y, R): crater(h, x, y, R, R * depth * (.12 + .88 * age), worn=1 - .6 * age)
        r *= .72

def light(h, sun=11, gain=2.1, base=.5):
    """Slope shading, then true cast shadows found by sweeping each row away from the sun."""
    H, W = len(h), len(h[0]); fall = math.tan(math.radians(sun)); out = []
    for y in range(H):
        r = h[y]; up, dn = h[max(0, y - 1)], h[min(H - 1, y + 1)]; row = []; line = -1e9
        for x in range(W):
            v = r[x]; line = max(v, line - fall); d = line - v
            s = (r[min(W - 1, x + 1)] - r[max(0, x - 1)]) * .5; c = (dn[x] - up[x]) * .5
            i = base + gain * s * .5 + .12 * c * gain
            i = i if i < .78 else .78 + (i - .78) * .35                                  # film rolls off, it doesn't clip
            row.append(max(0.0, i) * (1 - .93 * smooth(.05, 1.1, d)))
        out.append(row)
    return out

def png(path, img):
    H, W = len(img), len(img[0]); raw = b''.join(b'\0' + bytes(min(255, max(0, int(v * 255 + .5))) for v in r) for r in img)
    ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    with open(path, 'wb') as f: f.write(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 0, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw, 6)) + ch(b'IEND', b''))
def save(name, img, q=52):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'p.png'); png(p, img); out = os.path.join(HERE, 'plates', name + '.jpg')
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', str(q), p, '--out', out], check=True, stdout=subprocess.DEVNULL)
    print(name, os.path.getsize(out) // 1024, 'KB')

def far():
    """From orbit, in the scanned strips that Lunar Orbiter sent back in 1966 and 1967."""
    W, H = 1500, 1000; rnd = random.Random(1969); h = field(W, H, 420, 26, rnd, 5)
    for x, y, r, d in ((228, 300, 118, .2), (120, 742, 66, .24), (330, 640, 30, .3), (1300, 214, 84, .24), (1236, 690, 150, .15), (1402, 868, 52, .28), (1180, 470, 26, .32), (700, 480, 90, .16), (420, 120, 40, .27)): crater(h, x, y, r, r * d)
    scatter(h, rnd, 2.1, 34, .012, .26)
    img = light(h, 11, 1.9, .47)
    for y, r in enumerate(img):
        k, f = divmod(y + 9, 47); tone = 1 + (random.Random(k).random() - .5) * .1 + (f / 47 - .5) * .05; edge = .8 if f < 1 else 1
        for x in range(W): r[x] = r[x] * tone * edge + (rnd.random() - .5) * .022
    save('far', img); save('disc', [r[560:860] for r in img[380:600]], 60)                # and a piece for the chart

def ground(W, H, seed):
    rnd = random.Random(seed); h = field(W, H, 300, 40, rnd, 6); return rnd, h
def near():
    """The last few hundred feet: soft old craters, one fresh one, and its boulders."""
    W, H = 1500, 1000; rnd, h = ground(W, H, 11)
    for x, y, r, d in ((190, 640, 170, .2), (1330, 330, 120, .2), (1220, 820, 74, .22), (330, 190, 92, .17), (760, 500, 200, .1)): crater(h, x, y, r, r * d)
    scatter(h, rnd, 2.6, 46, .010, .2)
    for _ in range(520):
        a, d = rnd.random() * 6.283, abs(rnd.gauss(0, 1)) * 150 + 140; r = 1.6 + 9 * rnd.random() ** 7
        boulder(h, 190 + math.cos(a) * d, 640 + math.sin(a) * d * .9, r)
    for _ in range(240): boulder(h, rnd.uniform(0, W), rnd.uniform(0, H), 1.3 + 3.4 * rnd.random() ** 5)
    img = light(h, 13, 1.7, .5)
    for r in img:
        for x in range(W): r[x] += (rnd.random() - .5) * .05 * (.3 + r[x])
    save('near', img)

def base():
    """Standing on it. The height map again, drawn column by column to the horizon."""
    N, W, H, hor = 1500, 1600, 1000, 640; rnd = random.Random(5); h = field(N, N, 340, 34, rnd, 7)
    for x, y, r, d in ((430, 520, 130, .15), (1080, 640, 100, .16), (560, 1090, 46, .2), (980, 1180, 34, .22), (820, 960, 40, .16)): crater(h, x, y, r, r * d)
    scatter(h, rnd, 1.6, 30, .016, .2)
    for _ in range(900): boulder(h, rnd.uniform(0, N), rnd.uniform(0, N), 1.4 + 6 * rnd.random() ** 7)
    lit = light(h, 12, 1.7, .5); img = [[0.012 + rnd.random() * .01] * W for _ in range(H)]; near = 150; eye = sum(h[N - 1 - near][600:900]) / 300 + 82
    for X in range(W):
        dx = (X - W / 2) / 1050; low = H; z = near - 22.0
        while z < N - 4:
            x, y = N / 2 + dx * z, N - 1 - z
            if not 0 <= x < N - 1: break
            i, j = int(x), int(y); fx, fy = x - i, y - j; mix = lambda m: (m[j][i] * (1 - fx) + m[j][i + 1] * fx) * (1 - fy) + (m[j + 1][i] * (1 - fx) + m[j + 1][i + 1] * fx) * fy
            Y = int(hor + (eye - mix(h)) * 651 / z)
            if Y < low:
                v = mix(lit) * (.98 - .3 * z / N) * (1 + .1 * ((i * 7919 + j * 104729) % 97 / 97 - .5))
                for q in range(max(0, Y), low): img[q][X] = v
                low = max(0, Y)
            z += .2 + z * .0011
    for r in img[600:]:
        for x in range(W): r[x] += (rnd.random() - .5) * .07 * (.1 + r[x])
    save('base', img, 58)

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'plates'), exist_ok=True)
    for k in sys.argv[1:] or ('far', 'near', 'base'): globals()[k]()
