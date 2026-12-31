# Rysunek z figur -> grafika PETSCII (40 kolumn, czarne tlo). Wspolrzedne w polach znakowych; pole ma proporcje 1:2,4.
import os, numpy as np
from PIL import Image, ImageDraw
W=40; SX=32; SY=32
ROM=os.environ.get('CHARGEN','chargen-390059-01.bin')
# nazwa: (kod PETSCII, barwa RGBI)
K=dict(bialy=(5,(255,255,255)),czerwony=(28,(170,0,0)),cyjan=(159,(85,255,255)),roz=(156,(255,85,255)),zielony=(30,(0,170,0)),
 niebieski=(31,(0,0,170)),zolty=(158,(255,255,85)),braz=(149,(170,85,0)),jczerwony=(150,(255,85,85)),cszary=(151,(85,85,85)),
 szary=(152,(170,170,170)),jzielony=(153,(85,255,85)),jniebieski=(154,(85,85,255)),czarny=(None,(0,0,0)))
ID={v[1]:k for k,v in K.items()}          # barwa w rysunku -> nazwa
def barwa(c):
    if isinstance(c,tuple): r=tuple(int(v*c[1]) for v in K[c[0]][1]); ID[r]=c[0]; return r
    return K[c][1]
_r=np.frombuffer(open(ROM,'rb').read(),dtype='uint8')[4096:4096+2048]
def glif(c): return np.unpackbits(_r[c*8:c*8+8]).reshape(8,8).astype(float)
# linie, polowki, cwiartki, trojkaty, szarosci, kola
ZN=[32,64,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,85,86,87,89,90,91,93,95]+[97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127]
G=[(c,n,(1-glif(c)) if n else glif(c)) for c in ZN for n in (0,1)]
B=np.array([g[2] for g in G])
KOL=[k for k in K if k!='czarny']; C=np.array([K[k][1] for k in KOL],float)*np.sqrt([.35,.5,.25])
def poz(x,k): s=x.shape; return x.reshape(s[0],8//k,k,8//k,k,-1).mean((2,4))
MASKI=[(k,w,poz(B[...,None],k)[...,0].reshape(len(B),-1)) for k,w in ((8,1.2),(4,1.3),(2,.9),(1,.7))]
class Obraz:
    def __init__(s,H): s.H=H; s.im=Image.new('RGB',(W*SX,H*SY)); s.d=ImageDraw.Draw(s.im); s.nap=[]
    def p(s,x,y): return (x*SX,y*SY)
    def R(s,x0,y0,x1,y1,c): s.d.rectangle([x0*SX,y0*SY,x1*SX-1,y1*SY-1],fill=barwa(c))
    def E(s,x,y,rx,ry,c): s.d.ellipse([(x-rx)*SX,(y-ry)*SY,(x+rx)*SX,(y+ry)*SY],fill=barwa(c))
    def O(s,x,y,r,c): s.E(x,y,r,r/2.4,c)
    def P(s,c,*pt): s.d.polygon([s.p(*q) for q in pt],fill=barwa(c))
    def L(s,c,g,*pt):                       # lamana o grubosci g kolumn, okragle konce
        im=Image.new('L',(W*SX,int(s.H*2.4*SX))); d=ImageDraw.Draw(im); q=[(x*SX,y*2.4*SX) for x,y in pt]; w=int(g*SX)
        d.line(q,fill=255,width=w)
        for x,y in q: d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=255)
        s.im.paste(barwa(c),(0,0),im.resize(s.im.size,0))
    def Z(s,x,y,kod,c):                     # znak wklejony w rysunek, mozna go zaslonic
        g=Image.fromarray((glif(kod)*255).astype('uint8')).resize((SX,SY),0)
        t=Image.new('RGB',(SX,SY)); t.paste(barwa(c),(0,0,SX,SY),g); s.im.paste(t,(x*SX,y*SY))
    def T(s,x,y,t,c,neg=0):                 # napis albo znaki o podanych kodach ekranowych
        for i,z in enumerate(t):
            k=z if isinstance(z,int) else (ord(z)&31 if z.isalpha() or z=='@' else ord(z)); s.nap.append((x+i,y,k,c,neg))
    def S(s,x,y,rys,pal):                   # duszek: znak = pol pola w pionie (kwadratowy punkt)
        for j,w in enumerate(rys.strip('\n').split('\n')):
            for i,z in enumerate(w):
                if z in pal: s.R(x+i,y+j/2,x+i+1,y+j/2+.5,pal[z])
    def pola(s):
        a=np.asarray(s.im.resize((W*8,s.H*8),Image.BOX)).astype(float)*np.sqrt([.35,.5,.25]); o=[]
        ory=np.asarray(s.im)
        for y in range(s.H):
            r=[]
            for x in range(W):
                t=a[y*8:y*8+8,x*8:x*8+8]
                if t.max()<12: r.append((32,0,None)); continue
                p=ory[y*SY+2:y*SY+SY:4,x*SX+2:x*SX+SX:4].reshape(-1,3); u,n=np.unique(p,axis=0,return_counts=True)
                sa={ID.get(tuple(int(v) for v in a_)) for a_,m_ in zip(u,n) if m_>1}-{None,'czarny'}   # tylko barwy z rysunku, bez posrednich
                E=0
                for k,wg,m in MASKI:
                    q=poz(t[None],k)[0].reshape(-1,3)
                    E=E+wg*((m**2).sum(1)[:,None]*(C**2).sum(1)[None]-2*(m@(q@C.T))+(q**2).sum())/len(q)
                if sa: E=np.where([k in sa for k in KOL],E,1e12)
                i,j=np.unravel_index(E.argmin(),E.shape); c,n,_=G[i]
                r.append((c,n,KOL[j]) if B[i].any() else (32,0,None))
            o.append(r)
        for x,y,k,c,n in s.nap: o[y][x]=(k,n,c)
        return o
def podglad(o):
    H=len(o); a=np.zeros((H*8,W*8,3),'uint8')
    for y,r in enumerate(o):
        for x,(c,n,k) in enumerate(r):
            b=glif(c); b=1-b if n else b
            if k: a[y*8:y*8+8,x*8:x*8+8]=b[...,None]*np.array(K[k][1])
    return Image.fromarray(a).resize((W*16,int(H*8*4.8)),0)
def na_petscii(c): return c+64 if c<32 else c if c<64 else c+128 if c<96 else c+64
def html(o):
    s='<petscii%8e>\n'; kol=None
    for r in o:
        r=list(r); neg=0
        while len(r)>1 and r[-1][2] is None: r.pop()
        s+='<petscii'
        for c,n,k in r:
            if k and k!=kol: s+='%%%02x'%K[k][0]; kol=k
            if n!=neg: s+='%12' if n else '%92'; neg=n
            s+='%%%02x'%na_petscii(c)
        s+='%0d>\n'
    return s+'<petscii%0e%05>'
