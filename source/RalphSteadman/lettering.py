"""Draws the heading face, "RS Scrawl": all capitals, several drawings of each letter, rotated by OpenType calt."""
import random, math, io
from shapely.ops import unary_union
from shapely.affinity import translate, rotate, skew
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from ink import *

# grid: 100 wide, 140 tall, y up. c = curved pull, l = straight pull, h = hairline pull
G = {
'A':(96,'l 2,-2 30,70 50,144|l 47,140 70,66 95,-4|h 12,44 88,52'),
'B':(90,'l 15,-2 12,141|c 6,137 54,142 74,112 50,80 16,74|c 16,76 70,76 88,38 58,4 5,2'),
'C':(92,'c 84,114 60,142 26,120 9,68 26,16 58,-2 90,24'),
'D':(96,'l 15,-3 12,140|c 3,138 54,138 91,86 78,28 44,4 3,2'),
'E':(84,'l 15,-1 12,138|h 7,135 80,142|h 12,72 66,77|l 9,3 86,-3'),
'F':(80,'l 15,-6 12,138|h 6,135 82,143|h 12,70 64,75'),
'G':(100,'c 86,116 60,142 26,120 9,68 26,14 58,-2 88,22|h 50,58 98,60|l 88,60 86,-12'),
'H':(94,'l 13,-3 12,142|l 82,-5 80,141|h 6,68 90,75'),
'I':(34,'l 18,143 16,-4'),
'J':(70,'c 58,142 61,60 48,10 22,-2 3,28|h 28,138 80,142'),
'K':(90,'l 14,-4 12,141|h 82,142 44,92 14,62|l 28,74 90,-6'),
'L':(78,'l 13,142 13,2|l 8,3 82,-3'),
'M':(118,'l 8,-3 18,142|h 16,138 58,38|l 57,40 98,143|l 97,140 108,-5'),
'N':(98,'l 13,-4 12,142|l 11,139 82,2|h 83,-4 84,144'),
'O':(100,'c 54,137 20,120 7,68 24,12 54,-1 86,26 93,80 74,126 40,140'),
'P':(86,'l 15,-6 12,139|c 4,135 62,143 83,104 60,64 12,60'),
'Q':(104,'c 54,137 20,120 7,68 24,12 54,-1 86,26 93,80 74,126 40,140|l 54,38 104,-20'),
'R':(92,'l 15,-4 12,139|c 4,135 60,143 80,106 58,68 12,64|l 38,66 92,-7'),
'S':(88,'c 82,116 56,142 21,122 21,90 52,71 82,46 70,8 36,-2 4,22'),
'T':(94,'h -2,134 96,142|l 48,139 45,-6'),
'U':(98,'c 12,142 9,54 26,7 56,1 82,32 87,90 87,143'),
'V':(94,'l 2,142 48,-4|h 46,0 94,145'),
'W':(128,'l 2,142 34,-4|h 33,0 64,104|l 63,102 92,-4|h 91,0 126,145'),
'X':(92,'l 5,142 88,-5|h 88,144 4,-4'),
'Y':(90,'l 3,142 46,68|h 90,145 44,66|l 46,72 42,-6'),
'Z':(90,'h 6,136 86,140|l 86,140 6,3|l 4,3 92,-4'),
'zero':(90,'c 50,138 18,118 8,66 24,12 50,0 78,28 84,82 68,124 38,140|h 22,22 72,118'),
'one':(50,'h 6,112 30,141|l 29,142 27,-4'),
'two':(86,'c 9,110 36,143 74,118 62,72 6,4|l 5,4 88,-2'),
'three':(82,'c 8,126 46,144 70,112 32,76|c 30,77 78,70 70,14 30,-2 4,20'),
'four':(90,'h 60,142 4,48|h 3,48 90,52|l 62,140 60,-6'),
'five':(84,'h 82,140 18,137|l 19,138 15,80|c 14,80 66,92 78,40 46,-2 4,16'),
'six':(86,'c 70,140 22,96 8,38 36,-2 76,24 66,66 14,48'),
'seven':(82,'h 4,136 82,140|l 81,140 28,-6'),
'eight':(86,'c 46,72 12,96 28,136 68,132 66,92 14,48 18,2 66,0 78,36 42,74'),
'nine':(84,'c 72,100 40,66 8,92 28,138 70,130 74,84 52,-6'),
'period':(34,'b 16,6 9'),'comma':(34,'b 18,8 8|h 19,6 6,-24'),
'colon':(34,'b 16,22 8|b 18,84 8'),'semicolon':(34,'b 17,84 8|b 18,12 8|h 19,10 6,-22'),
'exclam':(38,'l 22,144 17,42|b 16,6 9'),'question':(76,'c 6,112 34,144 70,114 40,72 36,38|b 34,6 9'),
'hyphen':(56,'l 6,60 50,65'),'endash':(84,'l 4,60 80,64'),'emdash':(120,'l 4,60 116,65'),
'underscore':(90,'l 0,-12 90,-10'),
'quotesingle':(28,'l 15,146 13,104'),'quotedbl':(48,'l 14,146 12,104|l 35,147 32,106'),
'quoteright':(30,'b 18,134 7|h 19,132 8,102'),'quoteleft':(30,'b 12,108 7|h 11,110 22,142'),
'quotedblright':(54,'b 18,134 7|h 19,132 8,102|b 42,136 7|h 43,134 32,104'),
'quotedblleft':(54,'b 12,108 7|h 11,110 22,142|b 36,110 7|h 35,112 46,144'),
'parenleft':(46,'c 42,152 14,110 12,40 40,-16'),'parenright':(46,'c 5,152 34,110 34,40 6,-16'),
'bracketleft':(46,'h 42,150 12,148|l 13,150 12,-14|h 11,-13 42,-12'),
'bracketright':(46,'h 4,150 34,148|l 33,150 34,-14|h 35,-13 4,-12'),
'slash':(66,'l 62,152 4,-14'),'backslash':(66,'l 4,152 62,-14'),'bar':(30,'l 15,156 15,-20'),
'ampersand':(104,'c 98,-4 40,70 22,112 44,142 66,114 44,78 10,34 34,-2 76,18 96,62'),
'at':(120,'c 78,88 50,96 40,56 62,42 80,90 84,42 108,60 100,122 50,138 10,90 16,18 60,-10 104,10'),
'numbersign':(96,'l 38,140 24,0|l 74,142 60,-2|h 8,92 92,96|h 4,44 88,48'),
'plus':(80,'h 6,64 76,68|l 42,102 40,30'),'equal':(80,'h 6,82 76,85|h 5,46 75,50'),
'asterisk':(64,'h 32,146 30,92|h 8,134 56,104|h 56,136 8,104'),
'percent':(110,'l 92,142 18,-4|c 28,138 8,116 26,96 42,116 26,138|c 84,44 64,22 84,0 100,22 82,44'),
'less':(76,'h 70,112 8,64|l 8,66 72,20'),'greater':(76,'h 6,112 68,66|l 68,64 6,20'),
'dollar':(88,'c 80,112 56,132 22,116 22,88 52,70 80,46 68,14 36,8 6,24|h 50,156 42,-18'),
'sterling':(88,'c 80,118 54,142 32,112 36,50 10,2|h 12,64 66,70|l 8,3 88,-2'),
'degree':(46,'c 24,144 6,128 22,106 40,126 22,144'),
'periodcentered':(34,'b 16,66 9'),'bullet':(44,'b 22,66 14'),
'ellipsis':(100,'b 16,6 9|b 50,7 8|b 84,5 9'),
'asciitilde':(80,'c 4,58 26,80 50,58 76,78'),'arrowright':(110,'l 4,66 104,68|h 72,96 106,68|h 72,38 106,68'),
}
UNI = dict(zero=48,one=49,two=50,three=51,four=52,five=53,six=54,seven=55,eight=56,nine=57,period=46,comma=44,colon=58,
 semicolon=59,exclam=33,question=63,hyphen=45,endash=0x2013,emdash=0x2014,underscore=95,quotesingle=39,quotedbl=34,quoteright=0x2019,
 quoteleft=0x2018,quotedblright=0x201D,quotedblleft=0x201C,parenleft=40,parenright=41,bracketleft=91,bracketright=93,slash=47,
 backslash=92,bar=124,ampersand=38,at=64,numbersign=35,plus=43,equal=61,asterisk=42,percent=37,less=60,greater=62,dollar=36,
 sterling=163,degree=176,periodcentered=183,bullet=0x2022,ellipsis=0x2026,asciitilde=126,arrowright=0x2192)
MARK = {'grave':'h 34,184 56,158','acute':'h 66,186 42,158','circumflex':'h 26,158 50,184|h 48,184 74,160','tilde':'c 22,162 40,182 58,162 78,180',
 'dieresis':'b 32,170 8|b 66,172 8','ring':'c 50,190 34,174 50,158 66,174 48,190','caron':'h 26,184 50,158|h 48,158 74,186','cedilla':'h 52,0 60,-20 40,-32'}
ACC = {'grave':'ÀÈÌÒÙ','acute':'ÁÉÍÓÚÝĆŃŚŹ','circumflex':'ÂÊÎÔÛ','tilde':'ÃÑÕ','dieresis':'ÄËÏÖÜŸ','ring':'Å','caron':'ŠŽČŘĚ','cedilla':'ÇŞ'}
S = 5.0

def draw(R, spec, wild):
    out = []
    for part in spec.split('|'):
        kind, *pts = part.split()
        if kind == 'b':
            x, y = map(float, pts[0].split(',')); r = float(pts[1])
            out.append(splat(R, x, y, r*1.15, spikes=9, reach=1.7, drops=3)); continue
        P = [tuple(map(float, p.split(','))) for p in pts]
        P = [(x+R.gauss(0, 2.2), y+R.gauss(0, 2.4)) for x, y in P]
        w = R.uniform(6.5, 9) if kind == 'h' else R.uniform(13, 18.5)
        if len(P) == 2:  # never a straight line
            (a, b), (c, d) = P; l = math.dist(*P)
            m = R.uniform(.35, .65); k = R.gauss(0, .025)*l
            P = [P[0], (a+(c-a)*m-(d-b)/l*k, b+(d-b)*m+(c-a)/l*k), P[1]]
        out.append(stroke(R, P, w, (R.uniform(.55, 1), R.uniform(.2, .75)), rough=.13, step=4.2, wob=.35))
        # the nib carries on after the letter has finished
        if R.random() < .55*wild:
            (a, b), (c, d) = P[-2:]; l = math.dist((a, b), (c, d)) or 1; f = R.uniform(9, 24)
            out.append(stroke(R, [(c-(c-a)/l*4, d-(d-b)/l*4), (c+(c-a)/l*f+R.gauss(0, 3), d+(d-b)/l*f+R.gauss(0, 3))], w*.42, (1, .1), step=4))
        # scratchy second pass beside the first
        if R.random() < .5*wild:
            o = R.choice((-1, 1))*w*R.uniform(.55, .85)
            out.append(stroke(R, [(x+o, y+R.gauss(0, 4)) for x, y in P], 2.6, (.6, .2), step=5))
        # blots where the pen rested
        if R.random() < .5*wild:
            x, y = R.choice((P[0], P[-1]))
            out.append(splat(R, x, y, w*R.uniform(.5, .85), spikes=9, reach=2.7, drops=4))
    return out

def build(path_or_buf):
    order, cmap, glyphs, metrics, groups = ['.notdef', 'space'], {32:'space', 160:'space'}, {}, {}, [[], [], []]
    empty = TTGlyphPen(None).glyph(); glyphs['.notdef'] = glyphs['space'] = empty
    metrics['.notdef'] = metrics['space'] = (210, 0)
    def add(name, geom, adv):
        geom = unary_union([g.buffer(0) for g in geom]).simplify(.42)
        pen = TTGlyphPen(None); x0 = 1e9
        for p in polys(geom):
            if p.area < 1.6: continue
            for ring, cw in ((p.exterior, True), *((i, False) for i in p.interiors)):
                c = [(round(x*S), round(y*S)) for x, y in ring.coords[:-1]]
                if ring.is_ccw == cw: c = c[::-1]
                if len(c) < 3: continue
                x0 = min(x0, *(a for a, _ in c))
                pen.moveTo(c[0]); [pen.lineTo(q) for q in c[1:]]; pen.closePath()
        glyphs[name] = pen.glyph(); metrics[name] = (round(adv*S), int(x0) if x0 < 1e9 else 0); order.append(name)
    def letter(seed, spec, small, extra=None):
        R = random.Random(seed); g = draw(R, spec, .7 if small else 1.35)
        if extra: g += draw(R, extra, 0)
        a = R.gauss(0, 2.3); dy = R.gauss(0, 4.4)
        return [translate(rotate(q, a, origin=(45, 60)), 0, dy) for q in g]
    from shapely.affinity import scale
    for n, (w, spec) in G.items():
        if len(n) == 1:
            add(n, letter('U'+n, spec, False), w+9); cmap[ord(n)] = n
            for v in range(3):   # lower case: smaller capitals, three hands
                nm = f'{n.lower()}.{v}'; k = .8+.03*v
                add(nm, [scale(q, k*.98, k, origin=(0, 0)) for q in letter(f'{n}{v}', spec, True)], (w*k+8))
                groups[v].append(nm)
            cmap[ord(n.lower())] = f'{n.lower()}.0'
        else:
            add(n, letter(n, spec, True), w+8); cmap[UNI[n]] = n
    for m, chars in ACC.items():
        for ch in chars:
            import unicodedata
            b = unicodedata.normalize('NFD', ch)[0]; w, spec = G[b]
            shift = (w-100)/2
            mk = '|'.join(' '.join([p.split()[0]]+[(f"{float(q.split(',')[0])+shift},{q.split(',')[1]}" if ',' in q else q) for q in p.split()[1:]]) for p in MARK[m].split('|'))
            add(f'uni{ord(ch):04X}', letter(ch, spec, True, mk), w+9); cmap[ord(ch)] = f'uni{ord(ch):04X}'
            lo = ch.lower(); add(f'uni{ord(lo):04X}', [scale(q, .8, .82, origin=(0, 0)) for q in letter(lo, spec, True, mk)], w*.8+8); cmap[ord(lo)] = f'uni{ord(lo):04X}'
    fb = FontBuilder(1000, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({k: (a, glyphs[k].xMin if getattr(glyphs[k], 'numberOfContours', 0) else 0) for k, (a, _) in metrics.items()})
    fb.setupHorizontalHeader(ascent=900, descent=-220)
    fb.setupNameTable(dict(familyName='RS Scrawl', styleName='Regular', uniqueFontIdentifier='RSScrawl-1', fullName='RS Scrawl', psName='RSScrawl-Regular', version='Version 1.000'))
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-220, usWinAscent=1000, usWinDescent=260, sxHeight=570, sCapHeight=700); fb.setupPost()
    g = [' '.join(x) for x in groups]
    # each letter takes the hand after the one before it, looking past one capital, space or mark
    fb.addOpenTypeFeatures(f"@a=[{g[0]}];@b=[{g[1]}];@c=[{g[2]}];\nfeature calt {{ lookup hands {{ sub @a @a' by @b; sub @b @a' by @c; }} hands; }} calt;")
    fb.font.flavor = 'woff2'; fb.save(path_or_buf)
