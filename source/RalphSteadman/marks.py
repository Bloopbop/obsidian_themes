"""Everything that is not alive: splats, rules, swipes, frames. Each returns (page, size)."""
from monsters import *

def one(seed, size, fn):
    p = Page(seed); fn(p, p.R); return p, size

def trim(p, x0=-1e9, y0=-1e9, x1=1e9, y1=1e9):
    """Drop loose flecks that would be cut in half by the edge of the picture."""
    big = lambda q: q.area > 900
    ok = lambda b: b[0] > x0+1 and b[1] > y0+1 and b[2] < x1-1 and b[3] < y1-1
    p.layers = [(c, unary_union([q for q in polys(g) if big(q) or ok(q.bounds)])) for c, g in p.layers]

def splat_mark(): return one(3, (200, 200), lambda p, R: p.put(INK, splat(R, 100, 100, 32, 38, 2.6, 34, fat=.5)))
def blot(): return one(9, (40, 40), lambda p, R: p.put(INK, splat(R, 20, 20, 9, 12, 1.8, 4)))
def rule(seed=5, w=7):
    def f(p, R):
        p.line([(4, 22), (180, 17), (420, 23), (700, 18), (896, 22)], w, step=5, wob=.35, ends=(.5, .1))
        p.line([(30, 28), (300, 24), (560, 27), (820, 23)], 1.8, step=6, wob=.4)
        p.put(INK, splat(R, 742, 19, 7, 14, 2.3, 10), splat(R, 96, 20, 4.5, 10, 2.2, 6), specks(R, 30, (0, 4, 900, 38), .5, 2.4))
    return one(seed, (900, 40), f)
def edge():
    def f(p, R):
        p.line([(12, 0), (9, 260), (14, 560), (8, 880), (12, 1200)], 5, step=5, wob=.3, ends=(1, 1))
        p.line([(17, 90), (15, 380), (18, 700)], 1.6, step=6, wob=.3)
        p.put(INK, splat(R, 11, 812, 5, 10, 2, 6), specks(R, 26, (2, 0, 22, 1200), .4, 2))
    return one(12, (24, 1200), f)
def bar():
    def f(p, R):
        p.line([(10, -6), (12, 120), (9, 260), (10, 406)], 10, step=4, wob=.2, ends=(1, 1), rough=.16)
        p.line([(18, -4), (19, 90), (18, 190)], 2, ends=(1, .2)); p.line([(17, 260), (18, 330), (18, 404)], 2, ends=(.1, 1))
    return one(14, (24, 400), f)
def swipe():
    def f(p, R):
        for i in range(15):
            y = 6+i*3.4; p.line([(R.uniform(2, 26), y), (130, y+R.uniform(-2, 1)), (270, y+R.uniform(-1, 2)), (R.uniform(350, 397), y-1)], R.uniform(4, 7.5), ends=(.7, .2), step=6, wob=.12)
        p.put(INK, specks(R, 16, (330, 2, 399, 58), .6, 2.4))
    return one(18, (400, 60), f)
def brush():  # highlighter: ragged only at the very ends, so it always backs the words
    def f(p, R):
        for i in range(17):
            y = 5+i*3.1; p.line([(R.uniform(1, 9), y), (130, y+R.uniform(-1, 1)), (270, y+R.uniform(-1, 1)), (R.uniform(390, 399), y)], R.uniform(5.5, 8), ends=(.8, .6), step=6, wob=.1)
    return one(19, (400, 60), f)
def frame():
    def f(p, R):
        a, b = 9, 151
        for q in (((a-5, a), (80, a-1), (b+4, a+1)), ((b, a-5), (b+1, 80), (b-1, b+4)), ((b+6, b), (80, b+1), (a-4, b-1)), ((a, b+6), (a-1, 80), (a+1, a-6))):
            p.line(list(q), 4.2, step=4, wob=.12, ends=(.8, .5)); p.line([p.jig(x, y, 2) for x, y in q], 1.3, step=5)
        p.put(INK, splat(R, b, b, 4, 9, 2, 4), splat(R, a, a, 3, 8, 2, 2))
    return one(21, (160, 160), f)
def tick():
    def f(p, R):
        p.line([(6, 24), (17, 42), (22, 38), (44, 4)], 7, ends=(.6, .12), step=3); p.line([(9, 28), (18, 45), (47, 9)], 1.8, step=3)
    return one(25, (50, 50), f)
def crash():  # behind the end of a big heading
    def f(p, R):
        p.put(RED, splat(R, 196, 60, 25, 40, 2.9, 60, fat=.5)); p.put(YELLOW, splat(R, 148, 74, 9, 20, 2.6, 22)); trim(p, 0, 0, 280, 130)
    return one(31, (280, 130), f)
def crash2():
    def f(p, R):
        p.put(WASH, splat(R, 186, 64, 27, 44, 2.7, 60, fat=.42)); p.put(INK, splat(R, 226, 44, 8, 22, 3, 26), splat(R, 132, 82, 4, 12, 2.6, 10)); trim(p, 0, 0, 280, 130)
    return one(33, (280, 130), f)
def corner(seed):  # thrown in from off the page; size matches the margin
    def f(p, R):
        p.put(WASH, splat(R, 176, 70, 46, 34, 2.6, 54, fat=.4)); p.put(RED, splat(R, 96, 178, 17, 30, 3.1, 40, fat=.5))
        p.put(INK, splat(R, 236, 24, 40, 60, 4.6, 90, aim=2.35, spread=1.2, fat=.3), specks(R, 90, (0, 0, 240, 420), .4, 3.6))
        for i in range(6): p.line([(240, 14+i*9), (170-i*8, 60+i*24), (120-i*16, 150+i*34)], R.uniform(.8, 2.2), ends=(1, .05), wob=.3)
        p.line([(214, 40), (216, 180), (213, 300)], 5, ends=(1, .3)); p.put(INK, blob(R, 213, 303, 5)); trim(p, 0, 0, 1e9, 420)
    return one(seed, (240, 420), f)
