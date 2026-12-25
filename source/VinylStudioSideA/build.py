"""Draws the artwork and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/VinylStudioSideA/build.py [output folder]

Styles: theme.src.css.  Drawn parts: art.py.  The record, arm, label and meter: studio.html, saved in hardware/.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art
NAME = 'VinylStudioSideA'                        # Obsidian skips a theme whose name differs from its folder.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', NAME)

def uri(s):
    if s.startswith('data:'): return f'url("{s}")'
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --vs-{k}: {uri(v)};' for k, v in d.items())

DARK = {'disc': art.hardware('disc-black'), 'sheen': art.hardware('sheen-black'), 'face': art.hardware('meter-lit'), 'wall': art.foam('#191715', '#141211', '#0C0B0A'), 'strobe': art.strobe('#C98A36', '#1A1714', '#3D352B'),
        'groove': art.groove('#F2A53A', '#8C6A36')}
LIGHT = {'disc': art.hardware('disc-teal'), 'sheen': art.hardware('sheen-teal'), 'face': art.hardware('meter-day'), 'wall': art.pegboard('#C9B892', '#D3C29D'), 'strobe': art.strobe('#8A7A60', '#D9CBAE', '#A8987A'),
         'groove': art.groove('#1C1713', '#A8957A')}
SLEEVES = ('sun', 'arch', 'dots', 'bars', 'wave')
shared = {'arm': art.hardware('arm'), 'label': art.hardware('label'), 'grain': art.grain('.1'), 'adapter': art.adapter(), **{'sleeve-' + k: art.sleeve(k) for k in SLEEVES}}

CALLOUTS = [('note', 'orange'), ('abstract summary tldr', 'cyan'), ('info', 'cyan'), ('todo', 'blue'), ('tip hint important', 'green'), ('success check done', 'green'), ('question help faq', 'yellow'), ('warning caution attention', 'orange'),
            ('failure fail missing', 'red'), ('danger error', 'red'), ('bug', 'pink'), ('example', 'purple'), ('quote cite', 'grey')]
obi = '.callout { --vs-tone: var(--callout-color); }\n' + '\n'.join('.callout:is(' + ', '.join(f'[data-callout="{t}"]' for t in names.split()) + ') { --vs-tone: var(--' + ('text-muted' if tone == 'grey' else 'color-' + tone) + '); }' for names, tone in CALLOUTS)
sleeves = '\n'.join(':is(' + ', '.join(f'.workspace-tab-header[aria-label^="{c}" i]' for c in 'abcdefghijklmnopqrstuvwxyz0123456789'[i::5]) + f') {{ --vs-sleeve: var(--vs-sleeve-{s}); }}' for i, s in enumerate(SLEEVES))

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
FONTS = [('monoton', 'VS Monoton', '400-normal', 400), ('corben', 'VS Corben', '700-normal', 700), ('andada-pro', 'VS Andada', '400-normal', 400), ('andada-pro', 'VS Andada', '400-italic', 400), ('andada-pro', 'VS Andada', '700-normal', 700), ('andada-pro', 'VS Andada', '700-italic', 700),
         ('familjen-grotesk', 'VS Familjen', '400-normal', 400), ('familjen-grotesk', 'VS Familjen', '600-normal', 600), ('dm-mono', 'VS DM Mono', '400-normal', 400)]
fonts = []
for file, fam, cut, weight in FONTS:
    for r, u in RANGE.items():
        p = os.path.join(HERE, 'fonts', f'{file}-{r}-{cut}.woff2')
        if not os.path.exists(p): continue
        with open(p, 'rb') as f: b = base64.b64encode(f.read()).decode()
        fonts.append(f'@font-face {{ font-family: "{fam}"; font-weight: {weight}; font-style: {cut.split("-")[1]}; font-display: swap; unicode-range: {u}; src: url(data:font/woff2;base64,{b}) format("woff2"); }}')

with open(os.path.join(HERE, 'theme.src.css'), encoding='utf-8') as f: s = f.read()
for k, v in dict(FONTS='\n'.join(fonts), DARK=css(DARK), LIGHT=css(LIGHT), SHARED=css(shared), OBI=obi, SLEEVES=sleeves).items(): s = s.replace('{{' + k + '}}', v)
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'theme.css'), 'w', encoding='utf-8') as f: f.write(s)
with open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8') as f: json.dump(dict(name=NAME, version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), f, indent=2); f.write('\n')
print(f'{os.path.normpath(OUT)}: theme.css {len(s) / 1024:.0f} KB')
