# Zdjecie -> grafika PETSCII dla przegladarki (40 kolumn, tlo czarne, 16 kolorow RGBI)
# petscii_obraz.py zdjecie chargen.bin wiersze x0 y0 x1 y1 podglad.png > grafika.html   (kadr w ulamkach)
import os,sys, numpy as np
from PIL import Image, ImageEnhance, ImageFilter
E_=os.environ
plik,rom,H,x0,y0,x1,y1,pod=sys.argv[1:9]; H=int(H); W=40
im=Image.open(plik).convert('RGB'); w,h=im.size
im=im.crop([int(float(a)*b) for a,b in zip((x0,y0,x1,y1),(w,h,w,h))])
im=im.resize((W*8,H*8),Image.LANCZOS)
a=np.asarray(im).astype(float)
im0=im
im=im.filter(ImageFilter.UnsharpMask(5,int(E_.get('OS','110')),0)); a=np.asarray(im).astype(float)/255
cz=np.asarray(im0).astype(float).reshape(H,8,W,8,3).mean((1,3)); BL=cz[...,2]>cz[...,0]*float(E_.get('PROG','.93'))
L=a@[.3,.59,.11]; tlo=float(E_.get('TLO','.17')); g=float(E_.get('GAM','.95')); gora=float(E_.get('GORA','.86'))
L2=np.clip((L-tlo)/(gora-tlo),0,1)**g
sat=float(E_.get('SAT','1.5')); nieb=float(E_.get('NIEB','2.2'))
d=(a-L[...,None])/np.maximum(L,.12)[...,None]
b_=np.kron(BL,np.ones((8,8)))>0
d=d*np.where(b_,nieb,sat)[...,None]
T=np.clip(L2[...,None]*(1+d),0,1)*255; T[L2<.03]=0
ciemne=cz@[.3,.59,.11]<float(E_.get('TLOC','44'))
T[np.kron(ciemne,np.ones((8,8)))>0]=0
PER=[int(q) for q in E_.get('PERLA','').split()]
# kolor PETSCII -> RGBI wedlug tablicy petbar przegladarki
kod={5:15,28:8,159:7,156:11,30:4,31:2,158:13,149:12,150:9,151:1,152:14,153:5,154:3}
V=[(0,0,0),(85,85,85),(0,0,170),(85,85,255),(0,170,0),(85,255,85),(0,170,170),(85,255,255),(170,0,0),(255,85,85),(170,0,170),(255,85,255),(170,85,0),(255,255,85),(170,170,170),(255,255,255)]
R=np.frombuffer(open(rom,'rb').read(),dtype='uint8')
off=int(sys.argv[9]) if len(sys.argv)>9 else 0
G=[]
ZN={32,95,97,98,99,100,101,102,103,104,105,106,108,111,116,117,118,119,120,121,122,123,124,126,127,92,77,78}
for z in (0,1):
    for c in range(128):
        b=np.unpackbits(R[off+z*2048+c*8:off+z*2048+c*8+8]).reshape(8,8).astype(float)
        if z==1 or c not in ZN: continue
        G+= [(z,c,0,b),(z,c,1,1-b)]
B=np.array([g[3] for g in G])
def poz(x,k): s=x.shape; return x.reshape(s[0],8//k,k,8//k,k,-1).mean((2,4))
cols=list(kod); C=np.array([V[kod[c]] for c in cols],float)
P=lambda x: np.sqrt(np.array([.35,.5,.2]))*x
CP=P(C); TP=P(T)
b8=B.reshape(len(B),8,8,1); maski=[(k,w,poz(b8,k)[...,0].reshape(len(B),-1)) for k,w in ((8,2.2),(4,1.3),(2,.45),(1,.12))]
NB={int(q) for q in E_.get('NB','2 3 7 15 1').split()}; CI={int(q) for q in E_.get('CI','15 13 9 12 8 1').split()}
err=np.zeros((H+1,W+2,3)); out=[]; O=np.zeros((H*8,W*8,3),'uint8')
for y in range(H):
    r=[]
    for x in range(W):
        t=TP[y*8:y*8+8,x*8:x*8+8]+err[y,x+1]*float(E_.get('DYF','.5'))
        E=0
        for k,wg,m in maski:
            tt=poz(t[None],k)[0].reshape(-1,3)                      # (n,3)
            # suma |m*c - t|^2
            E=E+wg*(( (m**2).sum(1)[:,None]*(CP**2).sum(1)[None]-2*(m@(tt@CP.T))+(tt**2).sum())/len(tt))
        zest=NB if BL[y,x] else CI
        E[:,[q for q,cc in enumerate(cols) if kod[cc] not in zest]]=1e12
        i,j=np.unravel_index(E.argmin(),E.shape)
        if ciemne[y,x]: i=0
        z,c,n,b=G[i]
        if PER==[x,y]:
            c,n=81,0; j=cols.index(5); b=np.unpackbits(R[off+c*8:off+c*8+8]).reshape(8,8).astype(float)
        r.append((cols[j],z,c,n))
        e=t.mean((0,1))-b.mean()*CP[j]; e=np.clip(e,-40,40)
        err[y,x+2]+=e*7/16; err[y+1,x]+=e*3/16; err[y+1,x+1]+=e*5/16; err[y+1,min(x+2,W+1)]+=e/16
        O[y*8:y*8+8,x*8:x*8+8]=b[...,None]*C[j]
    out.append(r)
Image.fromarray(O).resize((W*16,int(H*8*4.8)),0).save(pod)
def na_petscii(c): return c+64 if c<32 else c if c<64 else c+128 if c<96 else c+64
s='';kol=zes=None;neg=0
for r in out:
    s+='<petscii'
    for k,z,c,n in r:
        pusty=(c==32 and not n)
        if not pusty and k!=kol: s+='%%%02x'%k; kol=k
        if z!=zes and c!=32: s+='%0e' if z else '%8e'; zes=z
        if n!=neg: s+='%12' if n else '%92'; neg=n
        s+='%%%02x'%na_petscii(c)
    s+='%0d>\n'; neg=0
print(s+'<petscii%0e%05>',end='')
