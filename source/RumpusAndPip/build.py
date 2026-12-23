"""Draws the chase and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/RumpusAndPip/build.py [output folder]

Styles: theme.src.css.  Characters: cast.py.  Everything else drawn: scenery.py.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cast, scenery as sc
from draw import *
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', 'RumpusAndPip')

def uri(s):
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --rp-{k}: {uri(v)};' for k, v in d.items())

N = 8
shared = {
    'cat': flipbook(*cast.CAT, [cast.cat_run(i/N) for i in range(N)], .44), 'mouse': flipbook(*cast.MOUSE, [cast.mouse_run(i/N) for i in range(N)], .32),
    'cat-still': svg(*cast.CAT, cast.cat_run(0)), 'mouse-still': svg(*cast.MOUSE, cast.mouse_run(0)),
    'ball': svg(*cast.BALL, cast.cat_ball()), 'burst': sc.burst(), 'poster-art': sc.poster(), 'duo': sc.duo(), 'edge': sc.edge(), 'bar': sc.bar(),
    'swipe': sc.swipe(), 'claws': sc.claws(), 'paw': sc.pawprint(), 'star': sc.star(),
}
light = {'waves': sc.waves('#EFB737', '#EAAC2A'), 'drips': sc.drips(((PINK, 30, 3), (ORANGE, 22, 7), ('#0B6A68', 15, 0))), 'stripe': sc.stripe(INK), 'trail': sc.trail(INK)}
dark = {'waves': sc.waves('#0C3A3D', '#0F4346'), 'drips': sc.drips(((PINK, 30, 3), (MUSTARD, 22, 7), ('#B23C10', 15, 0))), 'stripe': sc.stripe('#170C10'), 'trail': sc.trail(CREAM)}

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
fonts = []
for fam, weights, styles in (('Shrikhand', (400,), ('normal',)), ('Bitter', (400, 700), ('normal', 'italic')), ('Grandstander', (400, 700), ('normal',))):
    for w in weights:
        for st in styles:
            for sub in ('latin-ext', 'latin'):
                d = base64.b64encode(open(os.path.join(HERE, 'fonts', f'{fam.lower()}-{sub}-{w}-{st}.woff2'), 'rb').read()).decode()
                fonts.append(f'@font-face {{ font-family: "RP {fam}"; font-weight: {w}; font-style: {st}; unicode-range: {RANGE[sub]}; src: url("data:font/woff2;base64,{d}") format("woff2"); }}')

s = open(os.path.join(HERE, 'theme.src.css')).read()
for k, v in dict(FONTS='\n'.join(fonts), LIGHT=css(light), DARK=css(dark), SHARED=css(shared)).items(): s = s.replace('{{'+k+'}}', v)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'theme.css'), 'w').write(s)
# Obsidian skips a theme whose name differs from its folder, so no spaces here.
json.dump(dict(name='RumpusAndPip', version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2)
print(f'{OUT}: theme.css {len(s)/1024:.0f} KB')
