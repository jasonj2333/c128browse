# Rysunki do witryny commodore/ (komputery i akcesoria). Zamiana figur na PETSCII: ../gry/pet.py
from pet import *
from sceny1 import sc,SC as _S
from sceny2 import F
_S.clear(); SC=_S
TECZA=('jczerwony','zolty','jzielony','jniebieski')
F.update(M='10001 11011 10101 10001 10001',O='111 101 101 101 111',J='001 001 001 101 111',E='111 100 110 100 111',D='110 101 101 101 110')
TECZA=('jczerwony','zolty','jzielony','jniebieski')
for z,k in dict(M='101 111 111 101 101',O='111 101 101 101 111',J='001 001 001 101 111',E='111 100 110 100 111',C='111 100 100 100 111',D='110 101 101 101 110',R='110 101 110 101 101').items(): F.setdefault(z,k)
TECZA=('jczerwony','zolty','jzielony','jniebieski')
F.setdefault('D','110 101 101 101 110'); F.setdefault('O','111 101 101 101 111')
def klaw(o,x,y,w,h,c,jasne=0):                  # siatka klawiszy: ciemne (kolor obudowy w szparach) albo jasne
    for j in range(h):
        for i in range(w): o.T(x+i,y+j,[79],c,jasne)
def tecza(o,x,y,w=2,h=.5):
    for i,c in enumerate(TECZA): o.R(x+i*w,y,x+i*w+w,y+h,c)
def chlebak(o,y,ob,c,jasne=0,x=3):      # obudowa pierwszego C64 widziana z gory, 34 x 7 pol
    o.P(ob,(x+1.4,y),(x+32.6,y),(x+34,y+1),(x+34,y+6.4),(x+33,y+7),(x+1,y+7),(x,y+6.4),(x,y+1))
    tecza(o,x+3,y+1,1,1)
    klaw(o,x+3,y+2,21,3,c,jasne); klaw(o,x+7,y+5,13,1,c,jasne)
    klaw(o,x+28,y+2,3,4,c,jasne)
def ekran(o,x,y,w,h,ram,tlo,brz=None):          # monitor z obrazem
    o.R(x,y,x+w,y+h,ram); o.R(x+1,y+.5,x+w-1,y+h-.5,brz or tlo); 
    if brz: o.R(x+2,y+1,x+w-2,y+h-1,tlo)
def joystick(o,x,y): o.R(x-3,y-1,x+3,y,'cszary'); o.R(x-2,y-1.5,x+2,y-1,'cszary'); o.R(x-.5,y-3,x+.5,y-1.5,'szary'); o.R(x-1,y-3.5,x+1,y-3,'jczerwony')
def dyskietka(o,x,y,c='cszary',et='bialy'):     # 5,25 cala, 9 x 4
    o.R(x,y,x+9,y+4,c); o.R(x+1,y,x+8,y+1,et); o.O(x+4.5,y+2.4,1.1,'czarny'); o.R(x+4.1,y+3,x+4.9,y+3.8,'czarny')
@sc(13)
def glowna(o):                                  # napis i C64
    def napis(x,y,t,kol):
        for i,z in enumerate(t):
            for j,r in enumerate(F[z].split()):
                for k,b in enumerate(r):
                    if b=='1': o.R(x+k,y+j*.5,x+k+1,y+j*.5+.5,kol[i%len(kol)])
            x+=len(F[z].split()[0])+1
    napis(0,0,'MOJE',('bialy',)); napis(0,3,'COMMODORE',('jczerwony','zolty','jzielony','cyjan')); tecza(o,20,1,4,1)
    chlebak(o,6,'braz','braz')
@sc(14)
def komputery(o):                               # trzy obudowy na polkach
    def m(x,y,ob,c,j): 
        o.P(ob,(x+1,y),(x+17,y),(x+18,y+.6),(x+18,y+4),(x,y+4),(x,y+.6)); klaw(o,x+2,y+1,11,2,c,j); klaw(o,x+4,y+3,7,1,c,j); klaw(o,x+15,y+1,2,2,c,j)
    m(1,0,'braz','braz',0); m(21,0,'szary','bialy',1)
    o.R(0,4,40,4.5,'cszary')
    # C128 DCR
    o.R(1,5,19,7,'szary'); o.R(1.6,6,8,6.25,'cszary'); o.R(10,5.6,18,6.5,'czarny'); o.R(10.6,5.95,17,6.15,'cszary'); klaw(o,2,8,16,1,'bialy',1); o.R(1,7.5,19,9,'szary')
    m(21,5,'bialy','bialy',1)
    o.R(0,9,40,9.5,'cszary')
    dyskietka(o,2,10,'niebieski'); dyskietka(o,12,10,'cszary','zolty'); joystick(o,27,13.5); o.R(31,10.5,39,13.5,'bialy'); o.R(32,11,38,12,'jniebieski'); o.O(33.3,12.7,.9,'czarny'); o.O(36.7,12.7,.9,'czarny')
    o.R(0,13.6,40,14,'cszary')
@sc(14)
def c64(o):                                     # telewizor z ekranem startowym, przed nim brazowy C64
    ekran(o,8,0,24,6.5,'braz','niebieski','jniebieski');
    o.T(12,2,'64K RAM SYSTEM','cyjan'); o.T(11,3,'READY.','cyjan'); o.T(11,4,[32],'cyjan',1)
    chlebak(o,7,'braz','braz')
@sc(14)
def c64c(o):                                    # plaska obudowa, stacja 1541-II i monitor z oknami
    ekran(o,2,0,22,6.5,'szary','niebieski')
    o.R(4,1,13,4,'bialy'); o.R(4,1,13,2,'zolty'); o.R(5,2.5,8,3.5,'jczerwony'); o.R(9,2.5,12,3.5,'jzielony'); o.R(12,3,21,6,'cyjan'); o.R(12,3,21,4,'jczerwony'); o.R(13,4.5,19,5,'czarny')
    o.R(27,3,38,6.5,'szary'); o.R(28,3.8,37,4.5,'czarny'); o.R(31,4,34,4.3,'cszary'); o.O(28.9,5.6,.6,'jzielony'); o.O(31,5.6,.6,'jczerwony')
    o.P('szary',(5,7),(35,7),(38,14),(2,14))
    for i in range(3): o.R(7,7.4+i*.5,33,7.6+i*.5,'cszary')
    klaw(o,5,10,22,3,'bialy',1); klaw(o,9,13,13,1,'bialy',1); klaw(o,31,10,3,3,'bialy',1)
@sc(14)
def c64g(o):                                    # jasny "chlebak", kaseta i joystick
    chlebak(o,0,'szary','bialy',1)
    o.R(4,8.5,18,13.5,'cszary'); o.R(5,9,17,11.5,'bialy'); tecza(o,5,9,3,.4); o.R(8,10,14,11,'czarny'); o.O(9,10.5,.9,'szary'); o.O(13,10.5,.9,'szary'); o.P('szary',(7,13.5),(8,12.2),(14,12.2),(15,13.5))
    joystick(o,30,13.5); o.L('szary',.4,(27.4,13),(23,12.4),(22,9.4),(24,7))
@sc(14)
def dcr(o):                                     # monitor 80 kolumn, metalowa obudowa, osobna klawiatura
    ekran(o,8,0,24,6.6,'szary','czarny')
    o.T(11,1,'COMMODORE BASIC V7.0','cyjan'); o.T(11,2,'122365 BYTES FREE','cyjan'); o.T(11,4,'READY.','jzielony'); o.T(11,5,[32],'jzielony',1)
    o.R(3,7,37,10,'szary'); o.R(3,7,37,7.2,'bialy'); o.R(20,7.6,35,9.4,'cszary'); o.R(21,8.4,34,8.7,'czarny'); o.R(28,8,29,9,'szary'); o.O(22,9.1,.5,'jzielony'); tecza(o,5,8,1,1)
    o.P('bialy',(3,10.7),(37,10.7),(39,14),(1,14)); klaw(o,3,11,24,2,'szary',1); klaw(o,7,13,14,1,'szary',1); klaw(o,30,11,6,3,'szary',1)
@sc(14)
def c64u(o):                                    # telewizor HDMI, fale Wi-Fi i C64 Ultimate
    ekran(o,2,0,26,6,'cszary','jniebieski'); o.R(12,6,18,6.6,'cszary')
    o.P('zielony',(3,5.5),(9,3),(16,5.5)); o.P('zielony',(12,5.5),(20,2.6),(27,5.5)); o.O(23,1.6,1.4,'zolty'); o.T(4,1,'1080P','bialy')
    for i in range(5): o.R(30+i*2,4-i,31+i*2,5,'cyjan')
    o.T(32,5,'WI-FI','cyjan')
    chlebak(o,7,'szary','szary')
@sc(14)
def thec64(o):                                  # karuzela gier, joystick USB
    ekran(o,2,0,26,6,'cszary','niebieski')
    for i,c in enumerate(('jczerwony','jzielony','zolty','roz')): o.R(4+i*6,1.4,8+i*6,3.4,c); o.R(5+i*6,2,7+i*6,2.8,'czarny')
    o.R(9.4,1,14.6,1.25,'bialy'); o.R(9.4,3.6,14.6,3.85,'bialy'); o.T(12,4,'64 GRY','bialy') 
    joystick(o,34,5.5); o.L('szary',.4,(34,5.5),(34,7))
    chlebak(o,7,'braz','braz')
def papier(o,x0,x1,y0,y1):
    o.R(x0,y0,x1,y1,'bialy'); 
    for x in(x0,x1-1):
        for y in range(int(y0),int(y1)): o.T(x,y,[81],'bialy',1)
@sc(14)
def mps803(o):                                  # wydruk listingu, siedem igiel
    papier(o,8,32,0,7)
    for y,t in((1,'10 PRINT "COMMODORE"'),(2,'20 GOTO 10'),(4,'RUN'),(5,'COMMODORE')): o.T(10,y,t,'bialy',1)
    o.P('braz',(3,7),(37,7),(39,12),(1,12)); o.R(1,12,39,13.4,'braz'); o.R(6,7.4,34,8.8,'czarny'); o.R(6,8,34,8.2,'szary'); o.R(15,7.6,19,8.8,'jczerwony')
    tecza(o,4,10,1,1); o.T(9,10,'MPS 803','bialy'); o.R(32,10,33,11,'jzielony'); o.R(35,10,36,11,'jczerwony'); o.R(2,12.5,38,12.7,'czarny')
@sc(14)
def mps1230(o):                                 # papier ze skladanki i przelaczniki
    papier(o,8,32,0,6)
    for i,(a,c) in enumerate(((2,'jczerwony'),(3.4,'zolty'),(2.6,'jzielony'),(4.4,'jniebieski'))): o.R(21+i*2.4,5.6-a,22.8+i*2.4,5.6,c)
    o.T(10,1,'RAPORT','bialy',1); 
    for y,w in((2.4,9),(3.4,7),(4.4,9)): o.R(10,y,10+w,y+.3,'czarny')
    o.P('szary',(3,6),(37,6),(38,8),(2,8)); o.R(1,8,39,13.4,'bialy'); o.R(5,6.5,35,7.6,'cszary'); o.O(38.6,8.6,1.3,'cszary')
    o.R(3,9,29,11.6,'cszary'); 
    for i in range(12): o.R(4+i*2,9.4,5+i*2,11.2,'czarny')
    for i,c in enumerate(('jzielony','zolty','jczerwony')): o.R(31,9+i*.9,33,9.5+i*.9,c); o.R(34,9+i*.9,37,9.5+i*.9,'szary')
    tecza(o,3,12,1,1); o.T(8,12,'MPS 1230','bialy',1)
@sc(14)
def sd2iec(o):                                  # karta SD wchodzi do malego pudelka, obok stos dyskietek
    o.P('jniebieski',(4,1),(13,1),(15,2),(15,8),(4,8)); o.R(5,3.4,14,6.4,'bialy'); o.T(6,4,'SD CARD','bialy',1); 
    for i in range(5): o.R(5+i*1.7,1.3,5.9+i*1.7,2.5,'zolty')
    o.P('szary',(1,8),(18,8),(19,9),(19,12.6),(0,12.6),(0,9)); o.R(2,8.4,17,8.8,'czarny'); o.R(3,10,4,11,'jzielony'); o.R(5,10,6,11,'jczerwony'); o.R(11,10,13,11,'cszary'); o.R(14,10,16,11,'cszary')
    o.L('cszary',.8,(19,11),(23,11),(24,13.5),(39,13.5))
    o.T(20,5,'=','bialy')
    for i,c in enumerate(('jczerwony','jzielony','zolty','roz')): dyskietka(o,24+i*2,1+i*2.2,'cszary',c)
@sc(14)
def pi1541(o):                                  # mala stacja z ekranikiem i przyciskami, obok malina
    o.P('szary',(5,0),(24,0),(28,8),(1,8)); o.R(1,8,28,13,'bialy')
    for i in range(3): o.R(8,.5+i*.5,12,.7+i*.5,'cszary'); o.R(17,.5+i*.5,21,.7+i*.5,'cszary')
    o.R(9,2,20,5,'czarny'); o.T(10,3,'GRA.D64','cyjan')
    for i in range(4): o.R(9+i*3,5.5,11+i*3,6,'czarny')
    o.R(3,7,26,8,'czarny'); tecza(o,4,7,1,1); o.T(18,7,'PI1541','bialy')
    o.R(4,9,25,12,'czarny'); o.R(5,10,24,10.5,'cszary'); o.R(13,9,15,12,'cszary'); o.R(22,11,23,12,'jczerwony'); o.R(26,12,27,13,'jzielony')
    o.E(34,4.8,2,1.4,'jczerwony')
    for x,y in((34,3.5),(32,4.4),(36,4.4),(33,5.4),(35,5.4),(34,6.3)): o.O(x,y,1.5,'jczerwony')
    o.P('jzielony',(34,3),(30.5,1.4),(33.4,1.4)); o.P('jzielony',(34,3),(37.5,1.4),(34.6,1.4))
    o.T(30,9,'RASPBERRY','jczerwony'); o.T(33,10,'PI','jczerwony'); o.T(30,12,'= 1541','bialy')
def cart(o,x,y,w,h,c,g=1):                      # kartridz z zlaczem na dole
    o.P(c,(x+1,y),(x+w-1,y),(x+w,y+.5),(x+w,y+h),(x,y+h),(x,y+.5)); o.R(x+2,y+h,x+w-2,y+h+1,'zolty')
    for i in range(int(w-4)): o.R(x+2.7+i,y+h,x+3+i,y+h+1,'czarny')
@sc(14)
def easyflash3(o):                               # kartridz z trzema przyciskami, 7 miejsc
    for x in(5,10,15): o.R(x,.4,x+2,1.2,'szary')
    cart(o,1,1.2,20,10.8,'cszary'); o.R(2,2.4,20,5.6,'jczerwony'); o.T(6,3,'EASYFLASH','jczerwony',1); o.T(10,4,'3','jczerwony',1)
    for x,y,w,h in((3,6.6,6,2),(12,6.6,7,2),(4,9.6,4,1.4),(11,9.6,7,1.4)): o.R(x,y,x+w,y+h,'jzielony' if w==6 else 'czarny')
    for i in range(7):
        c=('jczerwony','zolty','jzielony','cyjan','jniebieski','roz','bialy')[i]
        o.T(25,1+i,str(i+1),'bialy'); o.R(27,1.15+i,38,1.85+i,c)
    o.T(25,9,'8 X KERNAL','zolty'); o.R(25,10.2,38,12,'szary'); 
    for i in range(6): o.R(26+i*2,12,27+i*2,12.6,'szary'); o.R(26+i*2,9.99,27+i*2,10.2,'szary')
@sc(14)
def kungfu(o):                                  # dwa kartridze i karty microSD
    for x,c,n in((2,'jczerwony','1'),(21,'zielony','2')):
        for d in(3,11,14): o.R(x+d,.4,x+d+1.4,1.2,'szary')
        cart(o,x,1.2,17,10.8,c); o.R(x+1.5,2.6,x+15.5,5.4,'bialy'); o.T(x+2,3,'KUNG FU','bialy',1); o.T(x+5,4,'FLASH','bialy',1); o.T(x+12,4,n,'bialy',1)
        o.R(x+6,1.2,x+10,2,'czarny'); o.P('jniebieski',(x+6.4,0),(x+9,0),(x+9.6,.5),(x+9.6,1.7),(x+6.4,1.7))
        o.R(x+1.5,7,x+15.5,7.3,'czarny'); o.R(x+1.5,8.4,x+15.5,8.7,'czarny'); o.R(x+1.5,9.8,x+15.5,10.1,'czarny')
@sc(14)
def wic64(o):                                   # modul do user portu z ekranikiem, fale WiFi i swiat
    o.P('jczerwony',(2,2),(4,1),(20,1),(22,2),(22,10),(20,11),(4,11),(2,10)); o.R(5,2,14,5,'czarny'); o.T(6,3,'WIC64','cyjan'); o.T(6,4,'ONLINE','cyjan')
    for i in range(3): o.R(16,2+i,17,2.5+i,('jzielony','zolty','bialy')[i])
    for i in range(3): o.R(5,6.5+i,14,6.8+i,'czarny')
    o.O(18,7,1,'czarny'); o.O(18,9,1,'czarny'); o.R(4,11,20,13,'jniebieski')
    for i in range(12): o.T(6+i,12,[87],'jniebieski',1)
    for i in range(5): o.R(25+i*2,6-i,26+i*2,7,'cyjan')
    o.T(26,8,'WIFI','cyjan'); o.O(35.5,10,4,'jniebieski'); o.P('jzielony',(33,8.8),(36,8.6),(35.4,10.2),(33.6,10.6)); o.P('jzielony',(36.4,10),(38.6,9.6),(37.6,11.4)); o.T(25,11,'WWW','bialy'); o.T(25,12,'RADIO','bialy')
@sc(14)
def teensyrom(o):                               # zielony kartridz z gniazdem sieci, obok klawisze i nuty
    cart(o,1,1,20,11,'zielony'); o.R(3,0,8,3,'cszary'); o.R(4,.5,7,2,'czarny'); o.R(9,4,14,6,'czarny')
    for i in range(5): o.R(9.2+i,4,9.6+i,6,'szary')
    o.R(15,2,16,3,'cyjan'); o.R(18,2,19,3,'czarny'); o.R(19,5,21,8,'szary'); o.R(5,8,17,10,'czarny'); o.T(7,9,'TEENSYROM','jzielony')
    o.R(24,1,39,5,'cszary'); o.R(25,1.5,38,4.5,'niebieski'); o.T(26,2,'PRG CRT SID','cyjan'); o.T(26,3,'KOALA TXT','zolty')
    o.R(24,8,39,13,'bialy')
    for i in range(1,7): o.R(24+i*2.14,8,24.25+i*2.14,13,'czarny')
    for i in(1,2,4,5,6): o.R(23.6+i*2.14,8,24.7+i*2.14,11,'czarny')
    o.T(24,6,'MIDI','roz')
    for x in(30,34): o.O(x,6.8,.9,'roz'); o.R(x+.4,5.4,x+.8,6.8,'roz')
@sc(14)
def u2l(o):                                     # karta w srodku, wokol to, co udaje
    cart(o,10,2,20,10,'zolty'); o.R(12,3,28,5.4,'czarny'); o.T(13,3,'ULTIMATE II+L','zolty'); tecza(o,14,4,3,1)
    o.R(15,6.4,20,8.6,'czarny'); o.R(22,6.4,27,8.6,'jzielony'); o.R(13,9.4,27,10.8,'czarny')
    for i in range(3): o.R(12+i*4,.8,15+i*4,2,'jniebieski' if i else 'cyjan'); o.R(12.6+i*4,1.1,14.4+i*4,1.5,'bialy')
    o.R(24.6,.6,28.6,2,'szary'); o.R(25.6,.6,27.6,1.4,'czarny')
    dyskietka(o,0,1,'cszary','jczerwony'); dyskietka(o,0,7,'cszary','jzielony'); 
    o.T(1,12,'STACJE','bialy'); o.T(32,1,'REU','cyjan'); o.T(32,2,'16 MB','cyjan'); o.T(32,5,'2 X SID','jzielony'); o.T(32,8,'KARTY','jczerwony'); o.T(32,9,'CRT','jczerwony'); o.T(32,12,'SIEC','zolty')
    for y in(3.4,6.4,10.4): o.R(30.6,y,38,y+.2,'cszary')
@sc(14)
def u64(o):                                     # plytka z FPGA i tabliczka SPRZEDANE
    o.P('zielony',(1,2),(39,2),(39,10),(30,10),(30,12),(1,12)); o.R(1,2,39,2.3,'jzielony')
    o.R(15,4,23,8,'szary'); o.R(16,4.4,22,7.6,'czarny'); o.T(17,5,'FPGA','bialy')
    for x in(3,8): o.R(x,4,x+3,8.6,'czarny'); [ (o.R(x-.6,4.3+i*.8,x,4.6+i*.8,'szary'),o.R(x+3,4.3+i*.8,x+3.6,4.6+i*.8,'szary')) for i in range(5)]
    o.T(3,6,'SID','bialy'); o.T(8,6,'SID','bialy')
    for x,w,c in((3,4,'szary'),(9,3,'zolty'),(14,5,'szary'),(21,3,'jczerwony'),(26,4,'szary'),(32,5,'bialy')): o.R(x,1,x+w,2.6,c)
    for x,y in((25,4),(25,6),(29,4),(29,6)): o.R(x,y,x+3,y+1.2,'czarny')
    for x in range(2,29,3): o.R(x,11,x+1.4,11.5,'zolty')
    o.R(21,8.5,39,13.5,'zolty'); o.R(21.6,8.75,38.4,13.25,'czarny'); o.T(24,10,'SPRZEDANY','zolty'); tecza(o,24,12,3,.5)
@sc(13)
def akcesoria(o):                               # drukarka, dyskietka, kartridz, karta SD
    o.R(4,0,16,4,'bialy'); 
    for i in range(3): o.R(6,.6+i,14-i,.9+i,'czarny')
    o.P('szary',(1,4),(19,4),(20,8),(0,8)); o.R(3,4.4,17,5.4,'czarny'); o.O(16.6,7,.7,'jzielony'); tecza(o,3,6,1,1)
    cart(o,24,0,14,6.5,'jczerwony'); o.R(26,1.4,36,3.4,'bialy'); o.R(27,2,35,2.4,'czarny'); 
    o.R(0,8,40,8.4,'braz'); dyskietka(o,3,9,'niebieski'); dyskietka(o,15,9,'cszary','zolty'); 
    o.P('cyjan',(28,9),(34,9),(35.6,9.8),(35.6,13),(28,13)); o.R(29,10.6,34.6,12.4,'bialy'); o.T(30,11,'SD','bialy',1)
    for i in range(4): o.R(28.6+i*1.5,9.2,29.4+i*1.5,9.9,'zolty')
