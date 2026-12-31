from pet import *
from sceny1 import sc,SC,gwiazdy,banka
# Rysunki wlasne na temat gry, bez postaci i ekranow z oryginalow.
def krata(o,y0,y1,c='cszary'):
    for y in range(y0,y1):
        for x in range(40): o.Z(x,y,102,c)
def drzewo(o,x,y,h):
    o.R(x-.5,y-h*.4,x+.5,y,'braz'); o.P('zielony',(x-2.6,y-h*.3),(x,y-h),(x+2.6,y-h*.3))
@sc(13)
def zak(o):                                   # spodek nad piramidami i budka telefoniczna
    gwiazdy(o,[(2,1),(5,4),(38,2),(35,0),(31,3),(9,2)])
    o.E(20,2.4,4.2,1.9,'cyjan'); o.E(18.8,1.6,1,.45,'bialy')
    o.E(20,3.4,10,1.15,'szary'); o.E(20,3.1,8,.55,'bialy')
    for x,c in((12,'jczerwony'),(16,'zolty'),(20,'jzielony'),(24,'zolty'),(28,'jczerwony')): o.O(x,3.7,.9,c)
    for y in range(5,11):
        for x in range(17-(y-4)*5//7,23+(y-4)*5//7): o.Z(x,y,102,'zolty')
    o.P('zolty',(0,11),(6,6),(12,11)); o.P('braz',(6,6),(12,11),(8,11))
    o.P('zolty',(27,11),(31,7.4),(35,11)); o.P('braz',(31,7.4),(35,11),(32.5,11))
    o.R(0,11,40,13,'braz')
    for x in(1,9,14,24,30,33): o.R(x,11.9,x+3,12.15,'zolty')
    o.R(17,6,23,11,'czarny'); o.R(18,7,22,11.4,'czerwony'); o.R(18.6,7.9,21.4,10.6,'cyjan'); o.R(19.9,7.9,20.1,10.6,'czerwony'); o.R(18.6,9.1,21.4,9.3,'czerwony'); o.R(17.6,6.5,22.4,7.1,'jczerwony')
@sc(14)
def maniac(o):                                # dom na wzgorzu w nocy
    gwiazdy(o,[(2,1),(9,3),(15,0),(27,1),(38,6),(5,6)])
    o.O(33,2.6,4,'zolty'); o.O(35,2,3.4,'czarny')
    o.P(('zielony',1),(0,14),(0,13),(12,12),(28,12),(40,13),(40,14))
    o.R(9,7,24,12.2,'niebieski'); o.P('cszary',(7.5,7),(11,4.6),(22,4.6),(25.5,7))
    o.R(24,4,30,12.2,'jniebieski'); o.P('czerwony',(22.6,4),(27,.4),(31.4,4))
    o.R(13,3,15,5.4,'czerwony')
    for x,y in((13.5,2),(12.4,1),(13.6,.1)): o.O(x,y,1.1,'cszary')
    for x,y,c in((11,8,'zolty'),(15.5,8,'czarny'),(20,8,'zolty'),(11,10,'czarny'),(20,10,'jczerwony'),(25.8,5,'jzielony'),(25.8,8,'zolty')):
        o.R(x,y,x+2.4,y+1.2,c); o.R(x+1.1,y,x+1.3,y+1.2,'niebieski')
    o.R(15.5,10,18.5,12.2,'braz'); o.T(17,11,[46],'zolty')
    o.R(14.5,12.2,19.5,12.7,'szary'); o.R(14,12.7,20,13.2,'cszary')
    o.L('braz',.9,(4,13),(4,8.5)); o.L('braz',.5,(4,10),(1,7.6)); o.L('braz',.5,(4,9.5),(7,7.4)); o.L('braz',.4,(4,8.5),(3.4,6.6))
    for x in(33,35,37,39): o.R(x,11,x+.5,13,'bialy')
    o.R(32.5,11.5,40,11.8,'bialy')
@sc(14)
def turrican(o):                              # dzialo laserowe i maszyny
    gwiazdy(o,[(3,1),(12,0),(20,2),(30,0),(37,1),(25,4)])
    o.O(8,2.6,4,'roz'); o.R(1.5,2.4,14.5,2.75,'szary')
    o.R(0,12,40,14,'cszary')
    for x in range(0,40,4): o.R(x,12,x+3.6,12.5,'jniebieski'); o.R(x,13,x+3.6,13.4,'niebieski')
    o.R(3,10,15,11,'szary'); o.R(2,10.9,16,12,'cszary')
    for x in(4,7.4,10.8,14): o.O(x,11.4,1.4,'bialy'); o.O(x,11.4,.7,'czarny')
    o.E(9,9,4.5,1.6,'jniebieski'); o.R(9,7.9,18,8.7,'bialy'); o.R(17,7.6,18.6,9,'szary'); o.R(6.4,8.4,8.4,9.1,'jczerwony')
    for y,k in((8,0),(6.6,-1),(9.4,1)):
        for i in range(3): o.O(21+i*3.4,8.3+k*(i+.7)*.85,.95,'zolty')
    o.E(35,4,3.6,1.5,'czerwony'); o.O(34,4,1.5,'zolty'); o.O(33.7,4,.6,'czarny'); o.P('szary',(33,2.8),(35,1.2),(36.5,2.8))
    o.E(35,9.8,3.6,1.5,'zielony'); o.O(34,9.6,1.5,'zolty'); o.O(33.7,9.6,.6,'czarny')
    for a in(32.5,35,37.5): o.L('jzielony',.7,(a,11),(a-.8,12))
@sc(14)
def bubble(o):                                # jaskinia pelna baniek
    for x in(0,38):
        for y in range(14): o.R(x,y,x+1.85,y+.9,'roz' if y%2 else 'niebieski')
    for x0,x1,y in((2,11,9),(29,38,9),(14,26,6),(2,38,13)):
        for x in range(x0,x1): o.R(x,y,x+.85,y+.8,'jzielony' if y<13 else 'roz')
    for x,y,r,c in((7,6,3.4,'cyjan'),(20,2.8,3.8,'jzielony'),(32,5.6,3.6,'cyjan'),(20,10.2,3.6,'cyjan'),(13,2,1.8,'cyjan'),(27,8.4,1.7,'jzielony'),(27.4,1.6,1.4,'cyjan'),(12.4,11.6,1.6,'jzielony'),(35,1.6,1.7,'jzielony')): banka(o,x,y,r,c)
    o.E(7,6.1,1.4,.7,'jczerwony'); o.L('zielony',.4,(7,5.6),(7.8,4.9))                 # owoce w bankach
    o.P('zolty',(18.4,2.4),(21.6,2.4),(20,4)); o.R(18.3,2,21.7,2.5,'roz')
    o.P('zolty',(30.6,5.3),(33.4,5.3),(32,6.6)); o.P('bialy',(30.6,5.3),(31.3,4.7),(32.7,4.7),(33.4,5.3))
    for x in(4,5,6,34,35): o.T(x,8,[90],'zolty')
    for x in(31,33,35): o.T(x,12,[90],'cyjan')
@sc(14)
def mission(o):                               # podziemne pokoje, windy, robot straznik
    for x0,x1,y in((0,14,4),(26,40,4),(0,8,8.5),(13,27,8.5),(32,40,8.5),(0,17,13),(23,40,13)):
        o.R(x0,y,x1,y+.4,'zolty'); o.R(x0,y+.4,x1,y+.75,'braz')
    for x in(10.5,29.5): o.R(x-.2,4.8,x+.2,13,'cszary')
    o.R(8.4,8.5,12.6,8.9,'jzielony'); o.R(27.4,10.6,31.6,11,'jzielony')
    def robot(x,y,m):
        o.P('cyjan',(x-1.8,y-.5),(x-1.2,y-1.7),(x+1.2,y-1.7),(x+1.8,y-.5)); o.R(x-2,y-.6,x+2,y,'szary'); o.R(x-.15,y-2.5,x+.15,y-1.7,'bialy'); o.O(x,y-2.5,.5,'jczerwony'); o.R(min(x,x+m*1.2),y-1.4,max(x,x+m*1.2),y-1,'czarny')
    robot(4,4,1); robot(35,13,-1); robot(17.5,8.5,1)
    for i in range(20,26): o.T(i,7,[64],'bialy' if i%2 else 'jczerwony')
    o.R(31,1.4,36,4,'jczerwony'); o.R(31.4,1.8,35.6,2.6,'czerwony'); o.R(31.4,2.9,35.6,3.7,'czerwony'); o.R(33,2.1,34,2.3,'zolty'); o.R(33,3.2,34,3.4,'zolty')
    o.R(1,5.9,6,8.5,'szary'); o.R(1.5,6.3,5.5,7.5,'niebieski'); o.R(2,6.6,4,6.8,'cyjan'); o.R(2,7,5,7.2,'jzielony')
    o.R(1,11,8,12,'jniebieski'); o.R(1,10.2,1.5,13,'szary'); o.R(7.6,11,8.1,13,'szary')
    o.R(18,1,22,3,'niebieski'); o.R(18.4,1.2,21.6,2.8,'czarny'); o.T(18,1,'5:59','jczerwony'); 
    o.R(25,11,27,13,'braz'); o.R(25.4,11.4,26.6,12.6,'zolty')
@sc(14)
def giana(o):                                 # kraina krysztalow
    o.R(0,12.5,40,14,'braz')
    for x in range(0,40,4): o.R(x+3.7,12.5,x+4,14,'czarny')
    o.R(0,12.2,40,12.6,'jzielony')
    for x,y in((6,1.8),(31,1.4)): o.E(x,y,4,.8,'bialy'); o.E(x+1.5,y-.5,2.2,.7,'bialy')
    for x0,x1,y in((3,13,8),(16,25,5.5),(28,38,8.5)):
        o.R(x0,y,x1,y+.45,'jzielony'); o.R(x0+.5,y+.45,x1-.5,y+1,'braz')
    def krysztal(x,y,r,c,d): o.P(c,(x-r,y),(x,y-r*.65),(x+r,y),(x,y+r*.65)); o.P(d,(x,y-r*.65),(x+r,y),(x,y+r*.65)); 
    for x,y,c,d in((5,6.8,'cyjan','jniebieski'),(8,6.8,'cyjan','jniebieski'),(11,6.8,'cyjan','jniebieski'),(30.5,7.2,'cyjan','jniebieski'),(35,7.2,'cyjan','jniebieski')): krysztal(x,y,1.3,c,d)
    krysztal(20.5,3,3.4,'roz','jczerwony')
    for x,h,c in((4,2.6,'jczerwony'),(9,1.8,'zolty'),(36,2.6,'jczerwony')):
        o.R(x-.7,12.2-h*.6,x+.7,12.2,'bialy'); o.P(c,(x-2.4,12.2-h*.5),(x-1.4,12.2-h),(x+1.4,12.2-h),(x+2.4,12.2-h*.5)); o.R(x-1,12.2-h*.8,x-.4,12.2-h*.65,'bialy')
    drzewo(o,15,12.2,4.5); drzewo(o,29,12.2,3.4)
    o.R(20,9.2,24,12.2,'cszary'); o.E(22,9.4,2,1,'cszary'); o.E(22,9.8,1.2,.7,'zolty'); o.R(20.8,9.8,23.2,12.2,'zolty'); o.R(22.4,11,22.8,11.3,'czarny')
def maszt(o,x,y,m,c='jczerwony',g=1):          # wlasny robot: kula na trojnogu
    o.O(x,y-.6,2.9*g,c)
    o.L('szary',.6,(x,y+.4),(x-2.2,y+2.6)); o.L('szary',.6,(x,y+.4),(x+2.2,y+2.6)); o.L('szary',.6,(x,y+.4),(x,y+2.6))
    o.O(x,y-.6,2.9,c); o.R(x-2.9,y-.75,x+2.9,y-.5,'czarny'); o.O(x+m*1.1,y-.8,1.1,'bialy'); o.O(x+m*1.4,y-.8,.5,'czarny')
    o.L('szary',.35,(x,y-1.8),(x-m*1,y-2.8)); o.O(x-m*1,y-2.8,.5,'zolty')
def magazyn(o):
    krata(o,2,13,'cszary')
    for x in range(0,40,2):
        for y in(0,1,13): o.R(x+(y%2),y,x+1.8+(y%2),y+.85,'czerwony')
    o.R(17,0,23,2,'szary'); o.R(19.9,0,20.1,2,'czarny')
    def skrzynia(x,y): o.R(x,y,x+5,y+2.5,'braz'); o.R(x+.5,y+.25,x+4.5,y+2.25,'czarny'); o.L('zolty',.5,(x+.8,y+.4),(x+4.2,y+2.1)); o.L('zolty',.5,(x+4.2,y+.4),(x+.8,y+2.1))
    skrzynia(1,2.5); skrzynia(1,9.5); skrzynia(34,9.8)
    o.R(33,2.3,39,5,'szary'); o.R(33.6,2.7,38.4,4,'czarny'); o.L('jzielony',.4,(34,3.6),(35.4,3),(36.4,3.7),(38,3))
@sc(14)
def robots(o):
    magazyn(o)
    o.R(6,3,14,13,'czarny') if 0 else None
    # czlowiek widziany z gory pod katem
    o.R(9.5,5.4,14.5,11.4,'czarny'); o.O(12,6.2,1.7,'jczerwony'); o.R(10.3,5.3,13.7,5.9,'zolty'); o.R(10,7,14,9.3,'jniebieski'); o.R(10.4,9.3,11.7,11.2,'szary'); o.R(12.3,9.3,13.6,11.2,'szary'); o.R(13.5,7.5,17,8,'bialy')
    for x in range(17,25): o.T(x,7,[64],'jzielony')
    o.R(23,3,33,12,'czarny'); maszt(o,28,7.8,-1,g=1.3)
@sc(14)
def alien8(o):                                # pokoj izometryczny
    def szescian(x,y,c1,c2,c3): o.P(c1,(x,y-.85),(x+2.9,y),(x,y+.85),(x-2.9,y)); o.P(c2,(x-2.9,y),(x,y+.85),(x,y+2.55),(x-2.9,y+1.7)); o.P(c3,(x+2.9,y),(x,y+.85),(x,y+2.55),(x+2.9,y+1.7))
    o.P('niebieski',(2,6),(20,.6),(20,3),(2,8.4)); o.P('jniebieski',(38,6),(20,.6),(20,3),(38,8.4)); o.R(19.6,0,20.4,3,'czarny')
    for i in range(1,5): o.L('czarny',.4,(2+i*3.6,6-i*1.08),(2+i*3.6,8.6-i*1.08)); o.L('czarny',.4,(38-i*3.6,6-i*1.08),(38-i*3.6,8.6-i*1.08))
    for i in range(5):
        for j in range(5):
            if (i+j)%2==0: x,y=20+(i-j)*3.5,4.6+(i+j)*1.02; o.P('cyjan',(x,y-.95),(x+3.2,y),(x,y+.95),(x-3.2,y))
    def szescian(x,y,c1,c2,c3):
        o.P('czarny',(x,y-1.3),(x+4,y-.2),(x+4,y+2.4),(x,y+3.6),(x-4,y+2.4),(x-4,y-.2))
        o.P(c1,(x,y-.95),(x+3.2,y),(x,y+.95),(x-3.2,y)); o.P(c2,(x-3.3,y+.3),(x-.2,y+1.2),(x-.2,y+3),(x-3.3,y+2.1)); o.P(c3,(x+3.3,y+.3),(x+.2,y+1.2),(x+.2,y+3),(x+3.3,y+2.1))
    szescian(9.5,5.6,'bialy','szary','cszary'); szescian(30.5,5.6,'zolty','braz','czerwony'); szescian(20,9.4,'jzielony','zielony','zielony')
    o.R(16,3,24,8.5,'czarny'); o.O(20,4.6,2.8,'jczerwony'); o.R(17.2,4.6,22.8,5,'czarny'); o.R(18,4.6,19,5,'bialy'); o.R(21,4.6,22,5,'bialy'); o.R(19.75,3,20.25,3.6,'zolty')
    o.R(17,6,23,7.4,'szary'); o.R(18,6.4,22,7,'zolty'); o.R(16,6.2,16.6,7.6,'szary'); o.R(23.4,6.2,24,7.6,'szary'); o.R(17,7.6,19.6,8.4,'cszary'); o.R(20.4,7.6,23,8.4,'cszary')
@sc(14)
def amaurote(o):                              # miasto i wielki owad
    def dom(x,y,h,c1,c2,c3):
        o.P(c1,(x,y-h-.8),(x+3,y-h),(x,y-h+.8),(x-3,y-h)); o.P(c2,(x-3,y-h),(x,y-h+.8),(x,y+.8),(x-3,y)); o.P(c3,(x+3,y-h),(x,y-h+.8),(x,y+.8),(x+3,y))
        for k in range(int(h)): o.R(x-2.2,y-h+1+k,x-1.2,y-h+1.35+k,'zolty'); o.R(x+1.2,y-h+1+k,x+2.2,y-h+1.35+k,'zolty')
    for y in range(4,14):
        for x in range(y%2,40,2): o.Z(x,y,102 if (x//2+y)%5==0 else 46,'zielony')
    o.R(0,0,40,4,'czarny')
    for a in((4,6,4,'bialy','szary','cszary'),(12,5.4,3,'bialy','szary','cszary'),(36,6,5,'bialy','szary','cszary'),(28,5.4,2.5,'bialy','szary','cszary'),(5,12.6,3,'bialy','szary','cszary')): dom(*a)
    x,y=21,9
    for s in(-1,1):
        for a,b in((3,-1.8),(5,.6),(4,3)): o.L('jczerwony',.6,(x+s*1.5,y),(x+s*(a+2),y+b-1.4),(x+s*(a+4),y+b))
        o.L('jczerwony',.4,(x+s*.7,y-2),(x+s*2.4,y-3.6))
    o.E(x,y+1.6,3.2,2,'czerwony'); o.E(x,y-.6,2,1,'jczerwony'); o.E(x,y-1.8,1.6,.8,'czerwony'); o.R(x-1.3,y-2,x-.5,y-1.6,'zolty'); o.R(x+.5,y-2,x+1.3,y-1.6,'zolty'); o.R(x-2.5,y+1.4,x+2.5,y+1.65,'czarny'); o.R(x-2.2,y+2.4,x+2.2,y+2.65,'czarny')
    o.O(35,11.6,2.2,'jniebieski'); o.L('szary',.5,(35,12),(32.4,13.6)); o.L('szary',.5,(35,12),(37.6,13.6)); o.R(33.8,11,36.2,11.4,'bialy')
@sc(14)
def boulders(o):                              # gra typu breakout: mur z cegielek, paletka i pilka
    o.R(0,0,40,.5,'szary'); o.R(0,0,1,14,'szary'); o.R(39,0,40,14,'szary')
    for x in(6,18,30): o.R(x,0,x+4,.5,'bialy')
    for y in(3,8): o.R(0,y,1,y+2,'bialy'); o.R(39,y,40,y+2,'bialy')
    wzor=['ccccccccc','rrr.rrrrr','zzz..zzzz','ggg..gGgg','bbbB.b.bb','.mmm...m.']
    kol=dict(c='jczerwony',r='zolty',z='jzielony',g='cyjan',b='jniebieski',m='roz')
    for i,w in enumerate(wzor):
        for j,z in enumerate(w):
            x,y=2+j*4,2+i
            if z.isupper(): [o.Z(x+k,y,102,kol[z.lower()]) for k in range(3)]      # pekajaca cegielka
            elif z!='.': o.R(x,y,x+3,y+.75,kol[z])
    for x,y,c in((15,9,'jniebieski'),(17.5,8.5,'jniebieski'),(13,10.5,'jniebieski'),(23.5,8,'cyjan'),(26,9.5,'cyjan'),(24,10,'cyjan')): o.R(x,y,x+.5,y+.5,c)
    o.R(19,6,21,6.75,'bialy')
    for x,y in((22,7),(24,8),(26,9),(28,10),(30,11)): o.T(x,y,[46],'szary')
    o.R(27,12,36,12.75,'bialy'); o.R(27,12,29,12.75,'jczerwony'); o.R(34,12,36,12.75,'jczerwony')
@sc(13)
def flappy(o):                                # ptak nad miastem kominow
    for x,y in((4,1.5),(20,1),(33,2.2)): o.E(x,y,3.2,.6,'bialy'); o.E(x+1,y-.35,1.8,.55,'bialy')
    o.P('niebieski',(0,12),(7,8),(14,12)); o.P('niebieski',(28,12),(35,7.6),(40,11),(40,12))
    def komin(x,y0,y1,d):
        for i,y in enumerate(range(int(y0),int(y1))):
            o.R(x,y,x+4.8,y+1,'czerwony'); o.R(x,y+.85,x+4.8,y+1,'czarny'); o.R(x+(1.4 if i%2 else 3),y,x+(1.6 if i%2 else 3.2),y+.85,'czarny')
        yy=y1-.6 if d else y0; o.R(x-.8,yy,x+5.6,yy+.7,'jczerwony')
    komin(9,8,12,0); komin(25,0,4,1); komin(25,9,12,0); komin(9,0,2,1)
    o.R(0,12,40,13,'zielony'); o.R(0,12,40,12.3,'jzielony')
    x,y=18.4,5.6
    o.P('jniebieski',(x-2,y),(x-6,y-1),(x-5.4,y+.7)); o.E(x,y,3.3,1.25,'jniebieski'); o.E(x+.4,y+.6,2.2,.6,'bialy'); o.P('cyjan',(x-1.8,y),(x+1.4,y),(x-2.4,y-2.4)); o.O(x+2.8,y-.7,1.7,'jniebieski'); o.O(x+3.3,y-.9,.7,'bialy'); o.O(x+3.5,y-.9,.3,'czarny'); o.P('zolty',(x+4.2,y-.9),(x+6.4,y-.4),(x+4.2,y-.1))
@sc(14)
def mappy(o):                                 # dom w przekroju z trampolinami
    o.P('czerwony',(1,3),(6,.4),(34,.4),(39,3))
    for x in range(4,37,4): o.R(x,1.6,x+2.6,1.8,'jczerwony')
    o.R(2,3,2.8,14,'braz'); o.R(37.2,3,38,14,'braz')
    for a,b in((2.8,10),(16,25),(31,37.2)):
        for y in(5.6,9.2): o.R(a,y,b,y+.4,'braz')
    o.R(2.8,13,37.2,14,'braz')
    for x,c in((11,'cyjan'),(26,'zolty')): 
        o.R(x-.2,11.2,x+.2,13,'szary'); o.R(x+3.8,11.2,x+4.2,13,'szary'); o.L(c,.6,(x,11.2),(x+2,12),(x+4,11.2))
    # sprzety: obraz, telewizor, radio, sejf, lampa
    o.R(4,3.7,8.6,5.1,'zolty'); o.R(4.5,3.9,8.1,4.9,'jniebieski'); o.P('jzielony',(4.5,4.9),(6,4.2),(8.1,4.9))
    o.R(17,3.4,23,5.6,'szary'); o.R(17.6,3.7,21.2,5.2,'cyjan'); o.R(21.8,3.9,22.4,4.2,'jczerwony')
    o.R(32,7,36.4,9.2,'cszary'); o.O(34.2,8.1,1.2,'bialy'); o.O(34.2,8.1,.5,'czarny')
    o.R(4,7.7,9,9.2,'braz'); o.O(5.6,8.5,1,'zolty'); o.R(7,8,8.4,8.8,'zolty'); o.L('szary',.3,(8,7.7),(9.4,6.4))
    o.R(17,7,20,9.2,'jzielony'); o.O(19.3,8.2,.35,'zolty'); o.R(22,8.4,24.5,9.2,'jczerwony')
    o.R(33.8,3.8,34.2,5.6,'szary'); o.P('zolty',(32,4.2),(33,3.2),(35,3.2),(36,4.2))
    o.R(17,11,24,12.4,'roz'); o.R(16.4,11.6,17.6,13,'roz'); o.R(23.4,11.6,24.6,13,'roz'); o.R(17.6,12,23.4,12.2,'czerwony')
    o.R(32,10.8,36,13,'jniebieski'); o.R(32.4,11.2,35.6,12.9,'niebieski'); o.R(4,11,8,13,'jniebieski'); o.R(4.4,11.4,7.6,12.9,'niebieski'); o.O(7,12.2,.3,'zolty')
def korytarz(o,c1,c2,c3):
    o.P(c1,(0,0),(8,2),(8,11.2),(0,14)); o.P(c1,(40,0),(32,2),(32,11.2),(40,14))
    o.P(c2,(8.6,2.2),(14,3.9),(14,9.2),(8.6,11)); o.P(c2,(31.4,2.2),(26,3.9),(26,9.2),(31.4,11))
    o.P(c3,(14.5,4),(17,4.8),(17,8.3),(14.5,9)); o.P(c3,(25.5,4),(23,4.8),(23,8.3),(25.5,9))
    for u in(.25,.5,.75):
        for s in(0,1):
            f=lambda x:40-x if s else x
            o.L('czarny',.3,(f(0),14*u),(f(8),2+9.2*u)); o.L('czarny',.3,(f(8.6),2.2+8.8*u),(f(14),3.9+5.3*u))
    for s in(0,1):
        f=lambda x:40-x if s else x
        o.L('czarny',.3,(f(4),1),(f(4),4)); o.L('czarny',.3,(f(2),3.9),(f(2),7)); o.L('czarny',.3,(f(4.6),6.9),(f(4.6),9.6)); o.L('czarny',.3,(f(2.4),10),(f(2.4),13))
@sc(14)
def crawl(o):
    korytarz(o,'niebieski','jniebieski','cszary')
    o.E(20,5.4,3,1.7,'bialy'); o.R(17,5.4,23,8.4,'bialy')
    for i in range(3): o.P('czarny',(17+i*2,8.5),(18+i*2,7.8),(19+i*2,8.5))
    o.E(18.8,5.4,.7,.5,'czarny'); o.E(21.2,5.4,.7,.5,'czarny'); o.E(20,6.8,.7,.4,'czarny')
    o.P('jzielony',(17,11.6),(18.6,10.8),(21.4,10.8),(23,11.6),(20,13.2)); o.P('zielony',(20.4,10.8),(21.4,10.8),(23,11.6),(20,13.2))
@sc(14)
def eob(o):                                   # loch z pochodniami i zelaznymi drzwiami
    korytarz(o,'cszary','cszary','cszary')
    o.R(17.4,4.6,22.6,8.6,'braz'); o.E(20,4.7,2.6,.9,'braz')
    for x in(18.4,19.9,21.4): o.R(x,4.2,x+.3,8.6,'czarny')
    o.O(21.6,6.6,.4,'zolty')
    for x in(11.3,28.7):
        o.R(x//1-2,2,x//1+3,9,'czarny'); o.R(x-.4,6,x+.4,8,'braz'); o.P('jczerwony',(x-1.5,5.4),(x,2.8),(x+1.5,5.4),(x,6.2)); o.P('zolty',(x-.8,5.4),(x,3.8),(x+.8,5.4),(x,6))
    o.R(15,11.4,25,13.4,'braz'); o.E(20,11.4,5,1,'braz'); o.R(15,11.8,25,12.05,'zolty'); o.R(19.2,11.4,20.8,12.6,'zolty'); o.R(19.8,11.9,20.2,12.2,'czarny')
F={'A':"111 101 111 101 101",'C':"111 100 100 100 111",'E':"111 100 110 100 111",'G':"111 100 101 101 111",'R':"110 101 110 101 101",'Y':"101 101 111 010 010",'1':"010 110 010 010 111",'2':"111 001 111 100 111",'4':"101 101 111 001 001",'6':"111 100 111 101 111",'8':"111 101 111 101 111",'+':"000 010 111 010 000"}
def litery(o,x,y,t,c,w=1.25,h=.62):
    for z in t:
        for j,r in enumerate(F[z].split()):
            for i,b in enumerate(r):
                if b=='1': o.R(x+i*w,y+j*h,x+i*w+w,y+j*h+h,c)
        x+=3*w+1
@sc(12)
def glowna(o):                                # napis GRY i automat
    for i,(z,c) in enumerate(zip('GRY',('jczerwony','zolty','jzielony'))): litery(o,3+i*8,0,z,c,2,1)
    litery(o,3,6,'C64','cyjan',1,.5); litery(o,17,6,'+','bialy',1,.5); litery(o,10.5,9,'C128','roz',1,.5)
    # automat do gier
    o.P('czerwony',(29,0),(38,0),(38,12),(29,12)); o.R(29.6,.3,37.4,1.4,'zolty'); o.R(30,2,37,6,'szary'); o.R(30.5,2.3,36.5,5.7,'czarny')
    o.O(33.5,3.6,1.1,'zolty'); o.R(31,5,33,5.3,'jzielony'); o.R(34.4,4.4,36,4.7,'jzielony'); o.O(35.4,3,.4,'cyjan')
    o.P('cszary',(29.6,7),(37.4,7),(39,8.6),(28,8.6)); o.R(31.2,6.4,31.6,7.8,'bialy'); o.O(31.4,6.5,.8,'jczerwony'); o.O(34,7.8,.7,'zolty'); o.O(36.2,7.8,.7,'jzielony')
    o.R(32,9.4,35,11,'cszary'); o.R(33.3,9.8,33.7,10.6,'zolty')
@sc(11)
def c64(o):                                   # komputer z klawiatura, telewizor, joystick
    o.R(9,0,28,6.6,'braz'); o.R(10.4,.5,23.4,6,'czarny'); o.R(10.8,.7,23,5.8,'jniebieski'); o.R(12,1.3,21.8,5.2,'niebieski'); 
    o.T(13,2,'READY.','cyjan'); o.T(13,3,[32],'cyjan',1); o.O(25.7,1.6,1.1,'szary'); o.O(25.7,3.2,1.1,'szary'); o.R(24.6,4.4,26.8,5.6,'cszary')
    o.P('szary',(5,8),(7,7.2),(30,7.2),(32,8),(33,11),(4,11)); o.R(7,8,29,10.5,'braz')
    for j in range(4):
        for i in range(20): o.R(8+i,8+j*.5,8.75+i,8.375+j*.5,'czarny')
    o.R(12,10,24,10.25,'czarny'); o.R(29,8,31,10,'czarny')
    o.R(35,8.8,40,11,'cszary'); o.R(37.2,5.6,37.9,8.8,'szary'); o.O(37.5,5.4,1.2,'jczerwony'); o.O(38.9,9.4,.6,'jczerwony')
@sc(11)
def c128(o):                                  # komputer, stacja, dwa monitory
    def monitor(x,w,c,d): o.R(x,0,x+w,5.7,'szary'); o.R(x+.8,.4,x+w-.8,4.9,'czarny'); o.R(x+1,.55,x+w-1,4.75,c); o.R(x+w/2-2,5.7,x+w/2+2,6.2,'cszary')
    monitor(2,16,'niebieski',0); monitor(22,16,'czarny',0)
    o.T(5,1,'40',"cyjan"); o.R(5,2.5,8,3,'jzielony'); o.R(9,3.3,14,3.8,'jczerwony'); o.O(12,2,.9,'zolty')
    o.T(24,1,'80','bialy'); 
    for i,(a,b) in enumerate(((24,35),(24,33),(24,36))): o.R(a,2.3+i*.8,b,2.6+i*.8,('jzielony','cyjan','jzielony')[i])
    o.P('bialy',(3,7.6),(6,6.7),(34,6.7),(37,7.6),(38,11),(2,11)); o.R(5,8,26,10.5,'czarny'); o.R(28,8,35,10.5,'czarny')
    for j in range(4):
        for i in range(20): o.R(5.25+i,8.125+j*.5,6+i,8.5+j*.5,'bialy')
        for i in range(6): o.R(28.25+i,8.125+j*.5,29+i,8.5+j*.5,'bialy')
    o.R(9,10.125,21,10.375,'bialy')
