"""Draws the ink artwork, puts it into theme.src.css and writes the finished theme.

Run from anywhere:  python3 source/build.py
Edit theme.src.css or the shapes below, never .obsidian/themes/.../theme.css.
"""
import random, math, json, os, sys, urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','.obsidian','themes','MyCustomTheme1')
INK,BONE='#14110F','#E6DCC8'
def r(v): 
    s=f'{v:.1f}'; return s[:-2] if s.endswith('.0') else s
def poly(p,smooth=True):
    # closed smooth path through midpoints
    n=len(p); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    s=m(p[-1],p[0]); d=f'M{r(s[0])} {r(s[1])}'
    for i in range(n):
        e=m(p[i],p[(i+1)%n]); d+=f'Q{r(p[i][0])} {r(p[i][1])} {r(e[0])} {r(e[1])}'
    return d+'Z'
def blob(R,x,y,rad,sx=1,sy=1,n=13,j=.28):
    return poly([(x+math.cos(a)*rad*sx*k,y+math.sin(a)*rad*sy*k) for i in range(n) for a in [i/n*2*math.pi] for k in [1+R.uniform(-j,j)]])
def pour(R,pts,w0,w1,steps=9):
    """thrown line: centreline through pts, width swelling and thinning like enamel off a stick"""
    c=[]; P=[pts[0]]+pts+[pts[-1]]
    for i in range(1,len(P)-2):
        a,b,cc,d=P[i-1:i+3]
        for t in range(steps):
            t/=steps
            f=lambda k:.5*(2*b[k]+(cc[k]-a[k])*t+(2*a[k]-5*b[k]+4*cc[k]-d[k])*t*t+(3*b[k]-a[k]-3*cc[k]+d[k])*t**3)
            c.append((f(0),f(1)))
    c.append(pts[-1]); L,Rr=[],[]; w=R.uniform(w0,w1)
    for i,(x,y) in enumerate(c):
        w=max(w0,min(w1,w+R.uniform(-1,1)*(w1-w0)*.35)); q=w if 0<i<len(c)-1 else w0*.4
        x2,y2=c[min(i+1,len(c)-1)]; x1,y1=c[max(i-1,0)]; h=math.hypot(x2-x1,y2-y1) or 1
        nx,ny=-(y2-y1)/h,(x2-x1)/h; L.append((x+nx*q,y+ny*q)); Rr.append((x-nx*q,y-ny*q))
    return poly(L+Rr[::-1])
def specks(R,n,box,a,b):
    x0,y0,x1,y1=box; o=''
    for _ in range(n):
        q=a+(b-a)*R.random()**3; x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        o+=f'M{r(x-q)} {r(y)}a{r(q)} {r(q)} 0 1 0 {r(2*q)} 0a{r(q)} {r(q)} 0 1 0 {r(-2*q)} 0Z'
    return o
def svg(w,h,d,col='#000',disp=0,halo=0,op=1,extra='',asp=''):
    f=''; g=f'<g fill="{col}">'+''.join(f'<path d="{q}Z"/>' for q in d.split('Z') if q)+'</g>'+extra
    if disp:
        hl=f'<feGaussianBlur in="d" stdDeviation="{halo}" result="b"/><feComponentTransfer in="b" result="c"><feFuncA type="linear" slope=".45"/></feComponentTransfer><feMerge><feMergeNode in="c"/><feMergeNode in="d"/></feMerge>' if halo else ''
        f=f'<filter color-interpolation-filters="sRGB" id="f" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="d"/>{hl}</filter>'
        g=f'<g filter="url(#f)">{g}</g>'
    if op<1: g=f'<g opacity="{op}">{g}</g>'
    return uri(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{asp}>{f}{g}</svg>')
def uri(s): return 'url("data:image/svg+xml,'+urllib.parse.quote(s,safe=" =:/;,.()'-!*").replace("'","%27")+'")'
A={}
# margin: paint entering from the left edge, each entry thrown differently
R=random.Random(52); d=''
d+=blob(R,-14,60,40,.9,1.5)+blob(R,-22,352,84,.95,1.1)+blob(R,-6,548,20,.8,1.6)+blob(R,-16,800,62,1,1.3)
d+=pour(R,[(0,70),(60,40),(130,75),(120,140),(62,150),(48,96),(120,30),(188,22)],.6,4)
d+=pour(R,[(20,330),(74,380),(150,372),(196,410)],1,7)
d+=pour(R,[(0,548),(44,520),(70,560),(58,640),(84,700)],.6,2.6)
d+=pour(R,[(10,790),(90,810),(142,760),(118,700),(70,730),(110,836),(176,862)],.7,5)
d+=pour(R,[(10,0),(38,140),(14,300),(60,430),(22,600),(52,740),(12,900)],1,6)
d+=pour(R,[(0,250),(80,200),(120,330),(40,460),(96,610),(30,690)],.6,3)
d+=specks(R,46,(20,10,180,890),.7,5)
A['margin']=svg(200,900,d,disp=9,halo=2.4,asp=' preserveAspectRatio="xMinYMin slice"')
# frame: all-over skeins, kept inside the box so nothing clips as it drifts
R=random.Random(7); d=''
for k in range(7):
    p=[(R.uniform(60,340),R.uniform(60,940))]
    for _ in range(6): p.append((R.uniform(55,345) if not 55<(q:=p[-1][0]+R.uniform(-190,190))<345 else q, R.uniform(60,940) if not 60<(q:=p[-1][1]+R.uniform(-230,230))<940 else q))
    d+=pour(R,p,.7,R.choice([3,5,9]),7)
for _ in range(5): d+=blob(R,R.uniform(70,330),R.uniform(90,910),R.uniform(12,38),1,1.2)
d+=specks(R,60,(25,25,375,975),.8,6)
A['skein']=svg(400,1000,d,disp=8,halo=2,asp=' preserveAspectRatio="xMidYMid slice"')
# blank page pour: low, wide, anchored to the bottom edge
R=random.Random(1951); d=blob(R,250,330,86,1.7,.62)+blob(R,430,352,60,1.8,.6)+blob(R,600,368,44,1.6,.6)+blob(R,120,372,40,1.6,.5)
d+=pour(R,[(20,350),(130,290),(240,230),(330,130),(420,190),(400,290),(520,300),(690,210),(780,250)],1.2,9)
d+=pour(R,[(90,390),(200,270),(300,300),(380,90),(300,60),(270,150),(430,270),(620,330),(760,370)],.9,6)
d+=pour(R,[(500,390),(540,250),(610,170),(560,120),(500,200),(640,290),(790,320)],.8,5)
d+=specks(R,60,(20,90,780,390),.8,7)
for n,c in(('light',INK),('dark',BONE)): A['blank-'+n]=svg(800,400,d,c,disp=11,halo=3,op=.9 if n=='light' else .5)
# drips off the header: a wavering lip, a few clustered thin runs
R=random.Random(18); lip=[(x,R.uniform(1.5,5)) for x in range(1160,0,-40)]
d='M0 0H1200V3'+''.join(f'Q{x+20} {r(y)} {x} {r((y+3)/2)}' for x,y in lip)+'L0 3Z'
for cx,n in((96,3),(318,1),(470,4),(742,1),(905,3),(1096,2)):
    for _ in range(n):
        x=cx+R.uniform(-30,30); w=R.uniform(.5,1.3); L=R.uniform(8,34)
        d+=f'M{r(x-w*3)} 0Q{r(x-w)} 5 {r(x-w)} {r(L*.7)}L{r(x-w*1.5)} {r(L)}A{r(w*1.6)} {r(w*2)} 0 1 0 {r(x+w*1.5)} {r(L)}L{r(x+w)} {r(L*.7)}Q{r(x+w)} 5 {r(x+w*3)} 0Z'
for n,c in(('light',INK),('dark',BONE)): A['drips-'+n]=svg(1200,72,d,c)
# blot, splat, rule, guide, drop, run
R=random.Random(3); d=blob(R,32,32,17,1.1,1,15,.3)+specks(R,16,(3,3,61,61),.6,3)+pour(R,[(6,50),(22,40),(44,24),(60,8)],.5,2.4)
A['blot']=svg(64,64,d,disp=5,halo=.8)
R=random.Random(9); d=blob(R,32,32,11,1,1,11,.35)
for i in range(13):
    a=i/13*2*math.pi+R.uniform(-.2,.2); L=R.uniform(17,28); q=R.uniform(.9,2.6)
    d+=pour(R,[(32+math.cos(a)*8,32+math.sin(a)*8),(32+math.cos(a)*L*.6,32+math.sin(a)*L*.6),(32+math.cos(a)*L,32+math.sin(a)*L)],.4,1.6,3)
    d+=blob(R,32+math.cos(a)*L,32+math.sin(a)*L,q,1,1,7,.2)
A['splat']=svg(64,64,d)
R=random.Random(21); d=pour(R,[(2,9),(90,12),(190,6),(300,13),(420,7),(520,12),(610,8),(698,10)],.7,3.4)+specks(R,16,(20,1,680,19),.5,2)
A['rule']=svg(700,20,d,asp=' preserveAspectRatio="none"')
A['guide']=svg(8,64,'M3.3 0C2 12 4.6 20 3 32S2.2 52 3.3 64H4.7C3.6 52 5.4 44 4.6 32S3.4 12 4.7 0Z','#8C7F6D')
A['drop']=svg(8,14,'M3.3 0C3.3 5 1.1 8 1.1 11a2.9 2.9 0 0 0 5.8 0C6.9 8 4.7 5 4.7 0Z','#8C7F6D')
A['run']=svg(8,30,'M2.6 0H5.4C4.6 8 4.7 14 4.8 19C4.9 22 6.6 23 6.6 26a2.6 2.6 0 0 1-5.2 0C1.4 23 3.1 22 3.2 19C3.3 14 3.4 8 2.6 0Z')
R=random.Random(33); d=blob(R,58,42,34,1.7,.75)+blob(R,150,50,20,2.2,.6)+pour(R,[(6,60),(80,30),(180,62),(270,34),(390,52)],.8,5)+specks(R,22,(10,6,400,76),.7,4)
for n,c in(('light',INK),('dark',BONE)): A['wash-'+n]=svg(420,84,d,c,disp=9,halo=3,op=.14)
# heading filters
def bleed(i,disp,halo,sl): return f'<filter color-interpolation-filters="sRGB" id="{i}" x="-3%" y="-20%" width="106%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{disp}" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="{halo}" result="b"/><feComponentTransfer in="b" result="c"><feFuncA type="linear" slope="{sl}"/></feComponentTransfer><feMerge><feMergeNode in="c"/><feMergeNode in="d"/></feMerge></filter>'
F='<svg xmlns="http://www.w3.org/2000/svg">'+bleed('soaked',5,2.6,.6)+bleed('damp',3.4,1.6,.5)+bleed('dry',2,.8,.35)+'</svg>'
base=uri(F)[:-2]
art='\n'.join(f'  --mct-art-{k}: {v};' for k,v in A.items())+'\n'+'\n'.join(f'  --mct-bleed-{k}: {base}#{k}");' for k in('soaked','damp','dry'))
os.makedirs(OUT,exist_ok=True)
css=open(os.path.join(HERE,'theme.src.css')).read().replace('/*@ART@*/',art)
open(OUT+'/theme.css','w').write(css)
json.dump({"name":"MyCustomTheme1","version":"1.0.0","minAppVersion":"1.6.0","author":"Keith MacCuish"},open(OUT+'/manifest.json','w'),indent=2)
print(len(css),{k:len(v) for k,v in A.items()})
