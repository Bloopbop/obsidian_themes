"""Draws the artwork and writes the finished theme. Needs only Python 3.8 or later.

  python3 source/Apollo11TranquilityBase/build.py [output folder]

Styles: theme.src.css.  Everything drawn: art.py.  The Moon photographs: moon.py, saved in plates/.
"""
import base64, json, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art
NAME = 'Apollo11TranquilityBase'                 # Obsidian skips a theme whose name differs from its folder.
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '.obsidian', 'themes', NAME)

def uri(s):
    if s.startswith('data:'): return f'url("{s}")'
    for a, b in (('%', '%25'), ('"', "'"), ('#', '%23'), ('<', '%3C'), ('>', '%3E')): s = s.replace(a, b)
    return f'url("data:image/svg+xml,{s}")'
def css(d): return '\n'.join(f'  --a11-{k}: {uri(v)};' for k, v in d.items())

DARK = dict(rule='#3A4048', tick='#7F8894', star='#FFFFFF', link='#7388A8', chart='#5F6B7A', path='#7FB2FF')
LIGHT = dict(rule='#B9BFC4', tick='#6E777F', star='#0B2A66', link='#5B6F96', chart='#8792A0', path='#0B3D91')
def mode(c): return {'ruler': art.ruler(c), 'stars': art.constellations(c), 'field-near': art.field(c, 6, 34), 'field-far': art.field(c, 9, 100), 'trajectory': art.trajectory(c)}
shared = {'far': art.plate('far'), 'near': art.plate('near'), 'shadow': art.shadow(), 'base': art.base(), 'reseau': art.reseau('#0A0A0A'), 'reseau-pale': art.reseau('#C9CED4'), 'craft': art.craft(), 'craft-down': art.craft(False), 'scope': art.scope(), 'legend': art.legend(),
          'alarm': art.lamp('1202', '#FFC247', '#201400'), 'contact': art.lamp('CONTACT', '#9CC8FF', '#04142E'), 'poll': art.poll(False), 'poll-go': art.poll(True), 'quindar': art.quindar('#000'), 'plus': art.bullet(), 'check': art.check()}

# Callout types: names Obsidian accepts, the call on the loop, the colour.
CALLOUTS = [('note', 'LOG', 'blue'), ('abstract summary tldr', 'BRIEFING', 'cyan'), ('info', 'CAPCOM', 'blue'), ('todo', 'CHECKLIST', 'blue'), ('tip hint important', 'ADVISORY', 'cyan'), ('success check done', 'GO', 'green'),
            ('question help faq', 'SAY AGAIN', 'yellow'), ('warning caution attention', 'CAUTION', 'orange'), ('failure fail missing', 'NO GO', 'red'), ('danger error', 'ABORT', 'red'), ('bug', 'ALARM 1202', 'orange'),
            ('example', 'SIMULATION', 'purple'), ('quote cite', 'VOICE', 'grey')]
calls = '.callout { --a11-tone: var(--callout-color); --a11-call: "LOG"; }\n' + '\n'.join(
    '.callout:is(' + ', '.join(f'[data-callout="{t}"]' for t in names.split()) + ') { --a11-tone: var(--' + ('text-muted' if tone == 'grey' else 'color-' + tone) + f'); --a11-call: "{call}"; }}' for names, call, tone in CALLOUTS)

RANGE = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+1E00-1E9F, U+1EF2-1EFF, U+20A0-20AB, U+20AD-20C0, U+2C60-2C7F, U+A720-A7FF',
         'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
# (file, family, cut, weight). B612 has no extended Latin, so those letters fall through to Libre Franklin.
FONTS = [('jost', 'A11 Jost', '600-normal', 600), ('libre-franklin', 'A11 Franklin', '400-normal', 400), ('libre-franklin', 'A11 Franklin', '400-italic', 400), ('libre-franklin', 'A11 Franklin', '700-normal', 700), ('libre-franklin', 'A11 Franklin', '700-italic', 700),
         ('b612', 'A11 Cockpit', '400-normal', 400), ('b612', 'A11 Cockpit', '700-normal', 700), ('b612-mono', 'A11 Cockpit Mono', '400-normal', 400), ('b612-mono', 'A11 Cockpit Mono', '700-normal', 700)]
def face(path, fam, weight, style, rng):
    with open(os.path.join(HERE, 'fonts', path), 'rb') as f: b = base64.b64encode(f.read()).decode()
    return f'@font-face {{ font-family: "{fam}"; font-weight: {weight}; font-style: {style}; font-display: swap; unicode-range: {rng}; src: url(data:font/woff2;base64,{b}) format("woff2"); }}'
fonts = [face(f'{file}-{r}-{cut}.woff2', fam, weight, cut.split('-')[1], u) for file, fam, cut, weight in FONTS for r, u in RANGE.items() if os.path.exists(os.path.join(HERE, 'fonts', f'{file}-{r}-{cut}.woff2'))]
fonts.append(face('dseg7-bold.woff2', 'A11 Segments', 700, 'normal', 'U+0020-007E'))

with open(os.path.join(HERE, 'theme.src.css'), encoding='utf-8') as f: s = f.read()
for k, v in dict(FONTS='\n'.join(fonts), DARK=css(mode(DARK)), LIGHT=css(mode(LIGHT)), SHARED=css(shared), CALLS=calls).items(): s = s.replace('{{' + k + '}}', v)
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'theme.css'), 'w', encoding='utf-8') as f: f.write(s)
with open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8') as f: json.dump(dict(name=NAME, version='1.0.0', minAppVersion='1.6.0', author='Keith MacCuish'), f, indent=2); f.write('\n')
print(f'{os.path.normpath(OUT)}: theme.css {len(s) / 1024:.0f} KB')
