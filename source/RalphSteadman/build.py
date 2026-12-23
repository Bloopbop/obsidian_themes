"""Inks everything and writes the finished theme.

  pip install shapely fonttools brotli pillow
  python3 source/RalphSteadman/build.py [output folder]

Styles: theme.src.css. Letters: lettering.py. Creatures: monsters.py. Splats: marks.py.
"""
import base64, io, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lettering, marks, monsters
from raster import raster
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', 'RalphSteadman')

def uri(kind, data): return f'url("data:{kind};base64,{base64.b64encode(data).decode()}")'
def webp(ims, ms=70, **k):
    b = io.BytesIO(); k = {'quality': 55, 'alpha_quality': 70, 'method': 6, **k}
    if len(ims) > 1: ims[0].save(b, 'WEBP', save_all=True, append_images=ims[1:], duration=ms, loop=0, **k)
    else: ims[0].save(b, 'WEBP', **k)
    return uri('image/webp', b.getvalue())
def tint(im, rgb): im = im.copy(); a = im.getchannel('A'); im.paste((*rgb, 255), (0, 0, *im.size)); im.putalpha(a); return im

def art(mode):
    o = {}
    for name, fn, n, px, ms in (('runner', monsters.runner, 10, 1.35, 68), ('hound', monsters.hound, 8, 1.5, 58)):
        o[name] = webp([raster(*fn(i/n, i), mode, px) for i in range(n)], ms)
    n = 8; o['scuttler'] = webp([raster(*monsters.scuttler(i/n, i), mode, 1.5) for i in range(n)], 55)
    F = [raster(*monsters.lurker(0, i), mode, 1.6) for i in range(9)]
    o['lurker'] = webp([F[i] for i in (0, 1, 2, 5, 3, 7, 8, 5, 4)], [1900, 1400, 2300, 130, 1700, 1500, 900, 140, 1200]); o['lurker-still'] = webp([F[0]])
    o['typist'] = webp([raster(*monsters.typist(), mode, 2)]); o['corner'] = webp([raster(*marks.corner(35), mode, 2)])
    o['crash'] = webp([raster(*marks.crash(), mode, 2)]); o['frame'] = webp([raster(*marks.frame(), mode, 2)], lossless=True)
    o['crash2'] = webp([raster(*marks.crash2(), mode, 2)])
    o['line'] = webp([raster(*marks.rule(6, 5), mode, 1.5)]); o['line-fat'] = webp([raster(*marks.rule(5, 9), mode, 1.5)])
    o['brush'] = webp([tint(raster(*marks.brush(), mode, 1.5), (244, 206, 20) if mode == 'light' else (240, 206, 40))])
    return o

def css(d): return '\n'.join(f'  --rs-{k}: {v};' for k, v in d.items())
masks = {k: webp([raster(*f, 'light', px)]) for k, f, px in (
    ('splat', marks.splat_mark(), 1), ('blot', marks.blot(), 1.5), ('tick', marks.tick(), 2), ('rule-fat', marks.rule(5, 9), 1.5),
    ('edge', marks.edge(), 1.5), ('bar', marks.bar(), 1.5), ('swipe', marks.swipe(), 1.5))}

b = io.BytesIO(); lettering.build(b)
fonts = [f'@font-face {{ font-family: "RS Scrawl"; src: {uri("font/woff2", b.getvalue())} format("woff2"); font-display: block; }}']
RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
for w in (400, 700):
    for st in ('normal', 'italic'):
        for sub in ('latin-ext', 'latin'):
            d = open(os.path.join(HERE, 'fonts', f'courier-prime-{sub}-{w}-{st}.woff2'), 'rb').read()
            fonts.append(f'@font-face {{ font-family: "RS Courier Prime"; font-weight: {w}; font-style: {st}; unicode-range: {RANGE[sub]}; src: {uri("font/woff2", d)} format("woff2"); }}')

s = open(os.path.join(HERE, 'theme.src.css')).read()
for k, v in dict(FONTS='\n'.join(fonts), LIGHT=css(art('light')), DARK=css(art('dark')), MASKS=css(masks)).items(): s = s.replace('{{'+k+'}}', v)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'theme.css'), 'w').write(s)
json.dump(dict(name='RalphSteadman', version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2)
print(f'{OUT}: theme.css {len(s)/1024:.0f} KB')
