# Rysuje ekran 40 kolumn i zamienia go na bitmape hires VIC-II (dwa kolory na pole 8x8).
# uzycie: python3 ekran40.py maska_ladu.npz ekran40.bin podglad.png
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
PAL=np.array([(0,0,0),(255,255,255),(136,57,50),(103,182,189),(139,63,150),(85,160,73),(64,49,141),(191,206,114),
 (139,84,41),(87,66,0),(184,105,98),(80,80,80),(120,120,120),(148,224,137),(120,105,196),(159,159,159)],float)
W,H=320,200
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
rng=np.random.default_rng(128)
img=np.zeros((H,W,3))
# gwiazdy
for _ in range(90):
    x,y=rng.integers(0,W),rng.integers(66,172); img[y,x]=PAL[rng.choice([1,15,12,14])]
# --- globus: rzut ortograficzny na Polske
m=np.load(sys.argv[1]); mask=m['mask']; lat=m['lat']; lon=m['lon']
cx,cy,R=76,118,51; la0,lo0=np.radians(38),np.radians(14)
def globus(px,py):
    x=(px-cx)/R; y=-(py-cy)/R; r2=x*x+y*y
    z=np.sqrt(np.clip(1-r2,0,1))
    la=np.arcsin(np.clip(y*np.cos(la0)+z*np.sin(la0),-1,1))
    lo=lo0+np.arctan2(x,z*np.cos(la0)-y*np.sin(la0))
    return r2,x,y,z,np.degrees(la),(np.degrees(lo)+180)%360-180
S=3
yy,xx=np.mgrid[0:H*S,0:W*S]; px=(xx+.5)/S-.5; py=(yy+.5)/S-.5
r2,x,y,z,la,lo=globus(px,py)
i=np.clip(((lat[0]-la)/(lat[0]-lat[-1])*(len(lat)-1)).round().astype(int),0,len(lat)-1)
j=np.clip(((lo-lon[0])/(lon[-1]-lon[0])*(len(lon)-1)).round().astype(int),0,len(lon)-1)
a=mask[i,j]                       # True = ocean
ocean=a
sw=np.clip(-.45*x+.45*y+.77*z,0,1)
sea=np.array([70,75,190.])*(.25+.95*sw[...,None])
land=np.array([115,205,95.])*(.25+.95*sw[...,None])
c=np.where(ocean[...,None],sea,land)
siatka=((np.abs((la+7.5)%15-7.5)<.7)|(np.abs((lo+7.5)%15-7.5)<.7/np.maximum(np.cos(np.radians(la)),.15)))&ocean
c=np.where(siatka[...,None],np.array([110,150,205.])*(.35+.7*sw[...,None]),c)
inn=r2<=1
g=np.where(inn[...,None],c,0).reshape(H,S,W,S,3).mean((1,3)); al=inn.reshape(H,S,W,S).mean((1,3))
img=np.where(al[...,None]>.5,g/np.maximum(al,.01)[...,None],img)
P=Image.fromarray(img.clip(0,255).astype('uint8')); d=ImageDraw.Draw(P)
k=lambda n:tuple(int(v) for v in PAL[n])
# --- monitor i C128
d.rectangle((192,72,295,137),fill=k(15)); d.rectangle((192,72,295,73),fill=k(1)); d.rectangle((192,136,295,137),fill=k(12))
d.rectangle((200,80,287,127),fill=(0,0,0))
d.rectangle((200,80,287,82),fill=k(3))
r=np.random.default_rng(5)
for n,yl in enumerate(range(88,126,8)):
    kol=[7,1,1,3,1][n]; xx0=203
    while xx0<(250 if n==0 else 280):
        w=int(r.integers(3,12)); d.rectangle((xx0,yl,min(xx0+w,284),yl+1),fill=k(kol)); d.rectangle((xx0,yl+3,min(xx0+max(w-3,1),284),yl+4),fill=k(kol)) if n else None
        xx0+=w+3
d.rectangle((280,130,287,132),fill=k(5))
d.rectangle((224,138,263,143),fill=k(12))
d.polygon([(184,144),(303,144),(311,167),(176,167)],fill=k(15))
d.rectangle((176,168,311,171),fill=k(12))
for i0,yk in enumerate((148,152,156,160)):
    x0=186-i0*2+(0); 
    for q in range(20): 
        xk=x0+q*4
        d.rectangle((xk,yk,xk+2,yk+2),fill=k(11))
    for q in range(5): d.rectangle((274+i0+q*5,yk,276+i0+q*5,yk+2),fill=k(11))
d.rectangle((200,164,246,165),fill=k(11))
# --- polaczenie z Polska na globusie
la1,lo1=np.radians(52),np.radians(19)
xp=np.cos(la1)*np.sin(lo1-lo0); yp=np.cos(la0)*np.sin(la1)-np.sin(la0)*np.cos(la1)*np.cos(lo1-lo0)
sx,sy=cx+R*xp,cy-R*yp
for q in range(0,33):
    t=q/32; X=sx+(190-sx)*t; Y=sy+(104-sy)*t-26*np.sin(np.pi*t)
    if q%2==0: d.rectangle((round(X),round(Y),round(X)+1,round(Y)+1),fill=k(7))
d.ellipse((sx-3,sy-3,sx+3,sy+3),fill=k(1))
# --- napisy
def napis(t,size,y,kolory,x=None,cien=None):
    f=ImageFont.truetype(F,size); M=Image.new('1',(W,H)); D=ImageDraw.Draw(M); D.fontmode='1'
    b=D.textbbox((0,0),t,font=f); X=(W-(b[2]-b[0]))//2-b[0] if x is None else x
    D.text((X,y-b[1]),t,font=f,fill=1); A=np.array(M); I=np.array(P)
    if cien is not None: B=np.zeros_like(A); B[2:,2:]=A[:-2,:-2]; I[B]=PAL[cien]
    ys=np.where(A.any(1))[0]
    for Y in ys: I[Y,A[Y]]=PAL[kolory[min(Y//8-ys[0]//8,len(kolory)-1)]]
    P.paste(Image.fromarray(I))
napis('PRZEGLĄDARKA',34,5,[1,3,14,14,14])
napis('C128',24,41,[7,7,10])
napis('Przełącz monitor na 80 kolumn',15,181,[1,1,1])
rgb=np.array(P).astype(float)
P.save('zrodlo.png')
# --- zamiana: dla kazdego pola najlepsza para kolorow, rozpraszanie Bayera
bay=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
BB=np.tile(bay,(2,2)); LUM=np.array([.55,.8,.45])
bmp=np.zeros(8000,np.uint8); scr=np.zeros(1000,np.uint8); out=np.zeros((H,W,3),np.uint8)
from itertools import combinations
for r0 in range(25):
    for c0 in range(40):
        b=rgb[r0*8:r0*8+8,c0*8:c0*8+8]; best=None
        for p,q in combinations(range(16),2):
            A,B=PAL[p]*LUM,PAL[q]*LUM; v=B-A; t=(((b*LUM)-A)@v/(v@v)).clip(0,1)
            e=((b*LUM-(A+t[...,None]*v))**2).sum()+.06*(t*(1-t)).sum()*(v@v)
            if best is None or e<best[0]-1e-6: best=(e,p,q,t)
        _,p,q,t=best; on=t>BB; o=r0*40+c0
        scr[o]=q<<4|p; bmp[o*8:o*8+8]=np.packbits(on,axis=1)[:,0]
        out[r0*8:r0*8+8,c0*8:c0*8+8]=np.where(on[...,None],PAL[q],PAL[p])
open(sys.argv[2],'wb').write(bmp.tobytes()+bytes(192)+scr.tobytes()+bytes(24))
Image.fromarray(out).resize((960,600),0).save(sys.argv[3])
