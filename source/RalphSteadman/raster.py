"""Turns pages of ink into pixels: supersampled, transparent, in black-on-white or white-on-black."""
from PIL import Image, ImageDraw, ImageChops
from ink import polys
MODES = {
 'light': dict(ink=(17,17,18), black=(17,17,18), white=(255,255,252), paper=(250,250,246), red=(200,22,28), yellow=(244,206,20), wash=(244,206,20)),
 'dark':  dict(ink=(233,231,222), black=(12,13,15), white=(255,255,250), paper=(16,17,20), red=(226,44,44), yellow=(240,206,40), wash=(150,20,26)),
}
def raster(page, size, mode, px=2.0, ss=3, eyes=True):
    k = px*ss; W, H = round(size[0]*px), round(size[1]*px)
    im = Image.new('RGBA', (W, H), (*MODES[mode]['ink'], 0))
    big = (W*ss, H*ss)
    last = None; run = []
    def flush():
        nonlocal im
        if last is None: return
        m = Image.new('L', big, 0); d = ImageDraw.Draw(m)
        for g in run:
            for p in polys(g):
                d.polygon([(x*k, y*k) for x, y in p.exterior.coords], fill=255)
                for h in p.interiors: d.polygon([(x*k, y*k) for x, y in h.coords], fill=0)
        m = m.resize((W, H), Image.LANCZOS)
        im.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), v) for v in MODES[mode][last]]+[m]))
    for c, g in page.layers:
        if c != last: flush(); last, run = c, []
        run.append(g)
    flush(); return im
