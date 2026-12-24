"""Cuts the artwork and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/AbyssalSpan/build.py [output folder]

Styles: theme.src.css.  Everything drawn: art.py.  The engraving tool: burin.py.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art
NAME = 'AbyssalSpanEmber&Shadow'                 # Obsidian skips a theme whose name differs from its folder.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', NAME)

def uri(s):
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --as-{k}: {uri(v)};' for k, v in d.items())

def mode(c): return {'abyss': art.abyss(c), 'scene': art.scene(c), 'verge-l': art.verge(c), 'verge-r': art.verge(c, True), 'fissure': art.fissure(c), 'staff': art.staff(c), 'gem': art.gem(c)}
shared = {'demon': art.falling(), 'glow-staff': art.glow('staff'), 'glow-fire': art.glow('fire'), 'embers-near': art.embers(5, 9, 2.5), 'embers-far': art.embers(9, 15, 1.5),
          'eyes-slit': art.eyes('slit'), 'eyes-round': art.eyes('round'), 'eyes-many': art.eyes('many'), 'ledge': art.ledge(), 'chain': art.chain(), 'tick': art.tick(), 'chip': art.chip()}

# Callout types: names Obsidian accepts, the old word cut down the side, the colour.
CALLOUTS = [('note', 'writ', 'blue'), ('abstract summary tldr', 'gist', 'cyan'), ('info', 'ken', 'blue'), ('todo', 'deed', 'blue'), ('tip hint important', 'rede', 'cyan'), ('success check done', 'won', 'green'),
            ('question help faq', 'ask', 'yellow'), ('warning caution attention', 'ware', 'orange'), ('failure fail missing', 'fal', 'red'), ('danger error', 'bale', 'red'), ('bug', 'wyrm', 'red'),
            ('example', 'tale', 'purple'), ('quote cite', 'kwoth', 'steel')]
runes = '.callout { --as-tone: var(--callout-color); --as-runes: ' + uri(art.inscription('writ')) + '; }\n' + '\n'.join(
    '.callout:is(' + ', '.join(f'[data-callout="{t}"]' for t in names.split()) + ') { --as-tone: var(--' + ('as-steel' if tone == 'steel' else 'color-' + tone) + '); --as-runes: ' + uri(art.inscription(word)) + '; }' for names, word, tone in CALLOUTS)

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
# (file, family, cut on disk, weight it answers to). Spectral Medium stands in for regular: the true regular is too thin on dark stone.
FONTS = [('metamorphous', 'AS Metamorphous', '400-normal', 400), ('spectral', 'AS Spectral', '500-normal', 400), ('spectral', 'AS Spectral', '500-italic', 400), ('spectral', 'AS Spectral', '700-normal', 700),
         ('spectral', 'AS Spectral', '700-italic', 700), ('proza-libre', 'AS Proza', '400-normal', 400), ('proza-libre', 'AS Proza', '600-normal', 600)]
fonts = []
for file, fam, cut, weight in FONTS:
    for r, u in RANGE.items():
        with open(os.path.join(HERE, 'fonts', f'{file}-{r}-{cut}.woff2'), 'rb') as f: b = base64.b64encode(f.read()).decode()
        fonts.append(f'@font-face {{ font-family: "{fam}"; font-weight: {weight}; font-style: {cut.split("-")[1]}; font-display: swap; unicode-range: {u}; src: url(data:font/woff2;base64,{b}) format("woff2"); }}')

with open(os.path.join(HERE, 'theme.src.css'), encoding='utf-8') as f: s = f.read()
for k, v in dict(FONTS='\n'.join(fonts), DARK=css(mode(art.DARK)), LIGHT=css(mode(art.LIGHT)), SHARED=css(shared), RUNES=runes).items(): s = s.replace('{{' + k + '}}', v)
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'theme.css'), 'w', encoding='utf-8') as f: f.write(s)
with open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8') as f: json.dump(dict(name=NAME, version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), f, indent=2); f.write('\n')
print(f'{os.path.normpath(OUT)}: theme.css {len(s) / 1024:.0f} KB')
