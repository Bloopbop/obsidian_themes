"""Draws the chasm and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/Emberdeep/build.py [output folder]

Styles: theme.src.css.  Everything drawn: art.py.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', 'Emberdeep')

def uri(s):
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --ed-{k}: {uri(v)};' for k, v in d.items())

def scene(c):
    return {'chasm': art.chasm(c), 'quoin-l': art.quoins(c), 'quoin-r': art.quoins(c, True), 'arch-l': art.arch(c), 'arch-r': art.arch(c, True),
            'wyrm': art.diver(c), 'span': art.span(c), 'embers-near': art.embers(5, 11, 2.3, c), 'embers-far': art.embers(9, 17, 1.3, c)}
shared = {'viaduct': art.viaduct(), 'lantern': art.lantern(), 'lip': art.lip(), 'eyes': art.watchers(0), 'lids': art.watchers(1)}

# Each callout type is spelled out, in masons' marks, along its lintel.
CALLOUTS = {'note': '', 'abstract': 'summary tldr', 'info': '', 'todo': '', 'tip': 'hint important', 'success': 'check done', 'question': 'help faq',
            'warning': 'caution attention', 'failure': 'fail missing', 'danger': 'error', 'bug': '', 'example': '', 'quote': 'cite'}
marks = '.callout { --ed-marks: ' + uri(art.inscription('note')) + '; }\n' + '\n'.join(
    ':is(' + ', '.join(f'.callout[data-callout="{t}"]' for t in [k] + v.split()) + ') { --ed-marks: ' + uri(art.inscription(k)) + '; }' for k, v in CALLOUTS.items() if k != 'note')

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
fonts = []
for fam, name, cuts in (('grenze', 'ED Grenze', ['600-normal']), ('faustina', 'ED Faustina', ['400-normal', '400-italic', '700-normal', '700-italic']), ('alegreya-sans', 'ED Alegreya Sans', ['500-normal', '700-normal'])):
    for cut in cuts:
        for r, u in RANGE.items():
            b = base64.b64encode(open(os.path.join(HERE, 'fonts', f'{fam}-{r}-{cut}.woff2'), 'rb').read()).decode()
            wt, st = cut.split('-')
            fonts.append(f'@font-face {{ font-family: "{name}"; font-weight: {wt}; font-style: {st}; font-display: swap; unicode-range: {u}; src: url(data:font/woff2;base64,{b}) format("woff2"); }}')

s = open(os.path.join(HERE, 'theme.src.css'), encoding='utf-8').read()
for k, v in dict(FONTS='\n'.join(fonts), DARK=css(scene(art.DARK)), LIGHT=css(scene(art.LIGHT)), SHARED=css(shared), MARKS=marks).items(): s = s.replace('{{'+k+'}}', v)
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'theme.css'), 'w', encoding='utf-8').write(s)
# Obsidian skips a theme whose name differs from its folder.
json.dump(dict(name='Emberdeep', version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), open(os.path.join(OUT, 'manifest.json'), 'w'), indent=2)
print(f'{os.path.normpath(OUT)}: theme.css {len(s)/1024:.0f} KB')
