"""Draws the artwork and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/DeepSeaBioluminescence/build.py [output folder]

Styles: theme.src.css.  Everything drawn: art.py.  The animals: animals.html, saved in specimens/.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art
NAME = 'DeepSeaBioluminescence'                  # Obsidian skips a theme whose name differs from its folder.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', NAME)

def uri(s):
    if s.startswith('data:'): return f'url("{s}")'
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --ds-{k}: {uri(v)};' for k, v in d.items())

def mode(kind, contour, snow, glow, violet):
    return {'jelly': art.specimen('jelly-' + kind), 'colony': art.specimen('siphonophore-' + kind), 'angler': art.specimen('angler-' + kind), 'trench': art.trench(contour), 'snow-far': art.snow(snow, 3, 120, .9), 'snow-near': art.snow(snow, 8, 30, 1.9),
            'salps': art.salps(glow, violet), 'scope': art.scope(contour)}
DARK = mode('live', '#3E7396', '#9CC4DA', '#46E3D8', '#C08BFF')
LIGHT = mode('stained', '#7FA6BC', '#6F97AE', '#0E74A8', '#B0187A')
SPECIES = ('jelly', 'comb', 'squid', 'lantern', 'worm'); TONES = ('purple', 'cyan', 'pink', 'blue', 'green')
shared = {'lure': art.specimen('lure-live'), 'wake-art': art.wake(), 'echo': art.echo('#5CE6DC', '#6E93AC'), **{'row-' + k: art.row(v) for k, v in art.ROWS.items()}, **{'tag-' + k: art.tag(k) for k in SPECIES}}

CALLOUTS = [('note', 'note', 'cyan'), ('abstract summary tldr', 'summary', 'blue'), ('info', 'info', 'blue'), ('todo', 'todo', 'cyan'), ('tip hint important', 'tip', 'green'), ('success check done', 'good', 'green'), ('question help faq', 'ask', 'yellow'),
            ('warning caution attention', 'warn', 'orange'), ('failure fail missing', 'fail', 'red'), ('danger error', 'danger', 'red'), ('bug', 'bug', 'pink'), ('example', 'example', 'purple'), ('quote cite', 'quote', 'grey')]
rows = '.callout { --ds-tone: var(--callout-color); --ds-row: var(--ds-row-note); }\n' + '\n'.join(
    '.callout:is(' + ', '.join(f'[data-callout="{t}"]' for t in names.split()) + ') { --ds-tone: var(--' + ('text-muted' if tone == 'grey' else 'color-' + tone) + f'); --ds-row: var(--ds-row-{r}); }}' for names, r, tone in CALLOUTS)
# A tag's first letter decides which animal it is, so the same tag is the same animal everywhere.
tags = '\n'.join(':is(' + ', '.join(f'a.tag[href^="#{c}" i], .cm-hashtag[class*="cm-tag-{c}" i]' for c in 'abcdefghijklmnopqrstuvwxyz'[i::5]) + f') {{ --ds-animal: var(--ds-tag-{s}); --ds-light: var(--color-{t}); }}' for i, (s, t) in enumerate(zip(SPECIES, TONES)))

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
FONTS = [('sansita-swashed', 'DS Sansita', '400-normal', 400), ('rosario', 'DS Rosario', '400-normal', 400), ('rosario', 'DS Rosario', '400-italic', 400), ('rosario', 'DS Rosario', '700-normal', 700), ('rosario', 'DS Rosario', '700-italic', 700),
         ('cabin', 'DS Cabin', '400-normal', 400), ('cabin', 'DS Cabin', '600-normal', 600), ('sometype-mono', 'DS Sometype', '400-normal', 400)]
fonts = []
for file, fam, cut, weight in FONTS:
    for r, u in RANGE.items():
        p = os.path.join(HERE, 'fonts', f'{file}-{r}-{cut}.woff2')
        if not os.path.exists(p): continue
        with open(p, 'rb') as f: b = base64.b64encode(f.read()).decode()
        fonts.append(f'@font-face {{ font-family: "{fam}"; font-weight: {weight}; font-style: {cut.split("-")[1]}; font-display: swap; unicode-range: {u}; src: url(data:font/woff2;base64,{b}) format("woff2"); }}')

with open(os.path.join(HERE, 'theme.src.css'), encoding='utf-8') as f: s = f.read()
for k, v in dict(FONTS='\n'.join(fonts), DARK=css(DARK), LIGHT=css(LIGHT), SHARED=css(shared), ROWS=rows, TAGS=tags).items(): s = s.replace('{{' + k + '}}', v)
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'theme.css'), 'w', encoding='utf-8') as f: f.write(s)
with open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8') as f: json.dump(dict(name=NAME, version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), f, indent=2); f.write('\n')
print(f'{os.path.normpath(OUT)}: theme.css {len(s) / 1024:.0f} KB')
