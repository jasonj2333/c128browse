from pet import *
from sceny1 import sc,SC,gwiazdy
from sceny2 import drzewo,litery
# Rysunki do dzialu "Moje ulubione gry". Wlasne tematy, bez postaci i ekranow z oryginalow.
def serce(o,x,y,r,c): o.O(x-r*.5,y,r*.62,c); o.O(x+r*.5,y,r*.62,c); o.P(c,(x-r*1.05,y+r*.08),(x+r*1.05,y+r*.08),(x,y+r*.6))
SERCE='.aa.aa.\naaaaaaa\n.aaaaa.\n..aaa..\n...a...'
MROWKA='......a.\naa..aaa.\naaaaaaaa\n.a.a.a..'
NARCIARZ='.........hh\n.........hh\n......kkk..\n....kkkkk..\n..nnnkk....\n.nn........\nd..........\n.ddddd.....\n......dddd.'
def kolo(o,x,y,r,c='bialy'): o.O(x,y,r,'cszary'); o.O(x,y,r*.55,c)
@sc(13)
def ulubione(o):                                # polka z dyskietkami i sercem
    serce(o,20,3,6.5,'jczerwony'); o.O(17,2.4,1,'bialy')
    for x,c in((1,'jniebieski'),(6,'jzielony'),(29,'zolty'),(34,'roz')):
        o.R(x,1.5,x+5,4,c); o.R(x+1,1.75,x+4,2.5,'bialy'); o.O(x+2.5,3.2,.8,'czarny')
    o.R(0,7,40,7.5,'braz')
    for i,c in enumerate(('jczerwony','cyjan','zolty','jzielony','roz','jniebieski','bialy','jczerwony','zolty','cyjan','jzielony','roz')):
        x=1+i*3; h=(4,3.5,4,3,4,3.5)[i%6]; o.R(x,12-h,x+2.6,12,c); o.R(x+.5,12-h+.5,x+2.1,12-h+1,'czarny')
    o.R(0,12,40,12.5,'braz'); o.R(1,12.5,2,13,'braz'); o.R(38,12.5,39,13,'braz')
@sc(14)
def flimbo(o):                                  # laka, chatka czarodzieja, zwoje i serca
    o.O(5,2,3,'zolty'); o.E(16,1.6,3.6,.7,'bialy'); o.E(18,1.1,2,.6,'bialy')
    o.P('niebieski',(0,12),(0,9),(7,6),(16,10),(24,12)); o.R(0,12,40,14,'zielony'); o.R(0,12,40,12.4,'jzielony')
    o.R(26,6,36,12,'szary'); o.P('roz',(24,6),(31,1),(38,6)); o.R(33,1,35,4,'cszary')
    o.R(29.5,8.5,33,12,'braz'); o.O(32.3,10.4,.4,'zolty'); o.R(27,7,29,8.4,'zolty'); o.R(34,7,35.4,8.4,'zolty'); o.O(31,4.4,1.5,'cyjan')
    for x,y in((9,7),(15,5),(21,7)):
        o.R(x-2,y-.6,x+2,y+1,'bialy'); o.R(x-2.6,y-.9,x+2.6,y-.5,'braz'); o.R(x-2.6,y+1,x+2.6,y+1.4,'braz')
    for x,y,z in((9,7,'A'),(15,5,'B'),(21,7,'C')): o.T(x-1,y,z,'bialy',1)
    for x,c in((8,'jczerwony'),(15.0,'cyjan'),(22,'zolty')): o.S(int(x)-3,9.5,SERCE,{'a':c})
    drzewo(o,2,12,4)
@sc(14)
def lemmings(o):                                # mrowki budowniczowie na urwisku
    for y in range(6,14):
        for x in range(40):
            if x<13 or x>27 or y>11: o.Z(x,y,102,'braz')
    o.R(0,6,13,6.4,'jzielony'); o.R(28,6,40,6.4,'jzielony'); o.R(13,12,28,12.4,'cyjan')
    for i in range(8): o.R(13+i*1.9,5.8+i*.05,14.7+i*1.9,6.2+i*.05,'zolty')
    o.P('czarny',(3,10),(13,10),(13,11.6),(3,11.6)); o.R(4,8,6,10.5,'czarny')
    for y in range(4): o.R(4,6.6+y,6,6.8+y,'szary')
    for x,y in((0,4),(9,4),(18,4),(5,9.5)): o.S(x,y,MROWKA,{'a':'jczerwony'})
    o.P('braz',(28,6),(33,2),(37,2),(40,5),(40,6)); o.E(35,5.2,1.6,.9,'czarny'); o.R(33.4,5.2,36.6,6,'czarny'); o.R(35,0,35.4,2,'szary'); o.P('jczerwony',(35.4,0),(39,.6),(35.4,1.2))
    o.R(34,8,38,10,'bialy'); o.T(34,8,'STOP','bialy',1); o.R(35.7,10,36.3,12,'szary')
    o.T(17,0,'RAZEM!','zolty')
@sc(14)
def boulderdash(o):                             # skarbiec gornika: kilof, lampa i stos klejnotow
    for x in(1,35): o.R(x,1,x+3,13,'braz'); o.R(x+1.4,1,x+1.7,13,'czarny')
    o.R(0,0,40,1.4,'braz'); o.R(0,.7,40,.85,'czarny')
    o.L('szary',.3,(20,1.4),(20,3)); o.R(18,3,22,3.5,'cszary'); o.R(18.4,3.5,21.6,5.4,'zolty'); o.R(18,5.4,22,5.9,'cszary')
    for x,y in((15.4,3),(14.6,4.5),(15.4,6),(24.2,3),(25,4.5),(24.2,6)): o.T(int(x),int(y),[64],'zolty')
    def klejnot(x,y,r,c,d): o.P(c,(x-r,y),(x-r*.5,y-r*.42),(x+r*.5,y-r*.42),(x+r,y),(x,y+r*.6)); o.P(d,(x+r*.1,y-r*.42),(x+r*.5,y-r*.42),(x+r,y),(x,y+r*.6))
    A=('cyjan','jniebieski'); B=('roz','jczerwony'); D=('jzielony','zielony')
    for x,y,r,c in((14,8,3,A),(22,8,3,B),(10,10.8,3,B),(18,10.8,3,D),(26,10.8,3,A)): klejnot(x,y,r,*c)
    o.R(5,12.9,35,14,'cszary'); 
    for x,y,r in((31.6,11.6,3.2),(7,12.4,1.8)): o.O(x,y,r,'szary'); o.E(x-r*.3,y-r*.18,r*.35,r*.12,'bialy')
    o.L('braz',.9,(27.5,9),(33,3.4)); o.P('szary',(28.6,3.6),(31.6,2.4),(34.4,3),(35,5.4),(33,4),(31,3.6))
@sc(14)
def winter(o):                                  # skocznia, gory, bobslej
    gwiazdy(o,[(3,1),(9,0),(16,2),(24,0),(28,3),(20,4),(12,4)],'bialy')
    o.P('jniebieski',(12,10),(22,4),(32,10)); o.P('bialy',(18.7,6),(22,4),(25.3,6),(23.4,6.7),(21.6,6),(20.2,6.8))
    o.R(0,10,40,14,'bialy')
    o.P('szary',(34,1),(40,1),(40,10),(37,10)); o.P('bialy',(39,1.4),(33,5.5),(26,8.2),(23,8.6),(23,9.2),(28,8.9),(35,6.3),(40,2.6)); o.R(35,.2,40,1.2,'jczerwony')
    o.S(5,4,NARCIARZ,{'h':'zolty','k':'jczerwony','n':'jzielony','d':'cyjan'})
    drzewo(o,3,11,4.5); drzewo(o,30,11.4,3); drzewo(o,36,12,3.6)
    o.R(6,11.6,26,13.6,'cszary'); o.E(16,12.4,8,1.1,'jczerwony'); o.R(8,12.4,24,13.1,'jczerwony'); o.R(7,13.1,25,13.4,'szary')
    for x in(12,16): o.O(x,11.4,1.2,'zolty')
@sc(14)
def stuntcar(o):                                # tor na wysokich slupach, skok
    o.R(0,11,40,14,'zielony'); o.P('niebieski',(0,11),(8,8),(16,11)); o.P('niebieski',(22,11),(32,7.6),(40,11))
    for x,y in((2,6.6),(7,6),(12,5),(30,5.6),(35,6.6),(39,6.6)): o.R(x-.5,y,x+.5,13,'szary')
    o.P('jczerwony',(0,6),(6,5.6),(14,3.6),(14,4.6),(6,6.8),(0,7.2)); o.P('jczerwony',(27,4.6),(33,6),(40,6),(40,7.2),(33,7.2),(27,5.8))
    for x,y in((1,6.2),(5,5.9),(9,5.1),(12.4,4.2),(29,5.2),(33,6.2),(37,6.2)): o.R(x,y,x+1.4,y+.4,'bialy')
    o.P('zolty',(15.5,2),(25,1.4),(25.6,2.6),(16,3.3)); o.P('cyjan',(18,1.9),(19.4,.9),(22.4,.7),(23.4,1.5)); kolo(o,17.6,3.4,1.7); kolo(o,24.3,2.9,1.7)
    o.P('jczerwony',(15.4,2.2),(12.6,2),(15.5,2.9)); 
    for x in range(0,40,4): o.Z(x+1,12,99,'jzielony'); o.Z(x+3,13,99,'jzielony')
@sc(14)
def agentusa(o):                                # pociag przez prerie i krysztaly
    o.O(33,3,3.6,'jczerwony'); o.P('braz',(0,9),(2,5.5),(8,5.5),(10,9)); o.P('braz',(24,9),(26,6.6),(31,6.6),(33,9))
    o.R(0,9,40,11,'zielony') if 0 else None
    for x,y,r in((7,2,1.6),(10.5,1.4,2),(14.6,.9,2.4)): o.O(x,y,r,'bialy')
    o.R(3,3.4,5.2,6.2,'cszary'); o.R(2.4,3,5.8,3.6,'szary'); o.R(2,6,13,9.4,'jniebieski'); o.R(12,4.2,18.4,9.4,'jczerwony'); o.R(11.4,3.8,19,4.3,'szary'); o.R(13.4,5,17,6.6,'zolty'); o.P('szary',(0,10.4),(2,8.4),(2,10.4)); o.O(2.4,7,.8,'zolty'); o.R(7,5.2,9,6,'zolty')
    for x0,c in((20,'jzielony'),(30.4,'zolty')):
        o.R(x0,5.4,x0+9.4,9.4,c); o.R(x0-.4,5,x0+9.8,5.4,'szary')
        for i in range(3): o.R(x0+1+i*2.9,6.2,x0+2.8+i*2.9,7.6,'cyjan')
    for x in(4,8,12.4,16.4,22,27.4,32.4,37.6): o.O(x,9.8,1.5,'szary'); o.O(x,9.8,.6,'czarny')
    o.R(0,10.6,40,10.9,'bialy')
    for x in range(0,40,2): o.R(x,10.9,x+1.2,11.3,'braz')
    for x,h,c in((3,2,'cyjan'),(6,1.4,'roz'),(16,2,'jzielony'),(20,1.5,'cyjan'),(31,1.5,'roz'),(35,2,'cyjan')): o.P(c,(x-1,14),(x-1,14-h*.7),(x,14-h),(x+1,14-h*.7),(x+1,14))
@sc(14)
def pitstop(o):                                 # bolid u mechanikow
    for x in range(0,40,2):
        for y in range(2): o.R(x+y%2,y*.5,x+1+y%2,y*.5+.5,'bialy')
    o.R(0,11,40,14,'cszary'); o.R(0,10.6,40,11,'jczerwony')
    for x in range(1,40,8): o.R(x,12.8,x+4,13.1,'bialy')
    o.P('zolty',(5,8.6),(13,7.6),(17,6.2),(25,6.2),(31,7.6),(36,8.6),(36,10),(5,10)); o.R(3,9.4,10,10.1,'jczerwony'); o.R(33,5.4,38,6.2,'jczerwony'); o.R(35,6.2,36.4,8.8,'szary')
    o.O(20.6,5.7,1.7,'jniebieski'); o.R(19,5.5,21,6,'cyjan'); o.R(22.8,7.4,27.4,9,'bialy'); o.T(24,8,'7','bialy',1)
    kolo(o,10.5,10,3.2,'szary'); kolo(o,30.5,9.8,3.7,'szary')
    o.R(1,3,5,8,'jczerwony'); o.R(1.6,3.5,4.4,4.8,'bialy'); o.L('szary',.5,(5,5),(7.4,4),(9,6),(12,7.4)); o.R(0,8,6,8.5,'szary')
    kolo(o,34,2.6,2.6,'szary'); kolo(o,28,2.6,2.6,'szary')
    o.T(9,2,'PIT 00:07','zolty'); o.T(9,4,'PALIWO','szary')
    for i in range(6): o.T(16+i,4,[121],'jzielony' if i<4 else 'jczerwony')
@sc(14)
def rick(o):                                    # swiatynia w dzungli i dynamit
    for x,h in((2,7),(37,8)): o.R(x-.7,12-h,x+.7,12,'braz'); [o.P('zielony',(x,12-h),(x+a,12-h+b),(x+a*.5,12-h+b+.7)) for a,b in((-5,-.6),(-4.4,1),(5,-.6),(4.4,1),(0,-1.6))]
    o.P('szary',(8,12),(8,9.4),(12,9.4),(12,6.6),(16,6.6),(16,4),(24,4),(24,6.6),(28,6.6),(28,9.4),(32,9.4),(32,12)); o.R(17,1.6,23,4,'cszary'); o.P('cszary',(16,1.6),(20,.2),(24,1.6))
    for y in(5,6,8,9,11): o.R(8+(max(0,(9.4-y)))*1.4,y,32-(max(0,(9.4-y)))*1.4,y+.12,'czarny')
    o.R(17.4,7.5,22.6,12,'czarny'); o.R(18.4,2.2,19.4,3,'jczerwony'); o.R(20.6,2.2,21.6,3,'jczerwony'); o.R(18.8,9,19.4,9.4,'zolty'); o.R(20.6,9,21.2,9.4,'zolty')
    o.R(0,12,40,14,'braz'); o.R(0,12,40,12.35,'jzielony')
    for i in range(3): o.R(10+i*1.6,9.8,11.4+i*1.6,12,'jczerwony')
    o.R(10,10.6,14.6,10.9,'bialy'); o.L('szary',.4,(12.3,9.8),(13,8.8),(14.6,8.6)); o.P('zolty',(14,8.6),(15,7.9),(16.4,8.6),(15,9.2))
    o.P('zolty',(25,12),(26,10),(28,11),(29.5,9.6),(31,11),(33,10),(34,12)); o.O(29.5,11.3,.8,'jczerwony')
@sc(14)
def oneonone(o):                                # podworkowy kosz wieczorem
    for x0,x1,y in((0,5,5),(5,10,3),(10,15,6),(15,20,4)):
        o.R(x0,y,x1-.2,10,'niebieski')
        for yy in range(y+1,10,2):
            for x in range(x0+1,x1-1,2): o.T(x,yy,[108],'zolty')
    o.R(0,10,40,14,'braz'); o.R(0,12,40,12.25,'bialy'); o.R(12,10,12.5,12,'bialy'); o.R(28,10,28.5,12,'bialy')
    o.R(35,2,36.4,12,'szary'); o.R(31,1.6,35,2.2,'szary') if 0 else None
    o.R(24,.5,35,5,'bialy'); o.R(24.6,.75,34.4,4.75,'czarny'); o.R(27,2,32,4,'jczerwony'); o.R(27.6,2.25,31.4,3.75,'czarny')
    o.R(25.6,4.6,33.4,5,'jczerwony')
    for i in range(4): o.L('bialy',.3,(26.4+i*2,5),(27.4+i*1.4,7.4)); o.L('bialy',.3,(32.6-i*2,5),(31.6-i*1.4,7.4))
    o.O(18.4,2,2.6,'jczerwony'); o.R(15,2,22,2.125,'czarny')
    for x,y in((14.4,3.5),(11.4,5.2),(9,7.4)): o.O(x,y,.45,'szary')
    o.T(1,0,'24','jczerwony'); o.T(4,0,'10:08','zolty'); 
@sc(14)
def sonic(o):                                   # kartridz, stoper i blyskawica: szybkosc
    for i,(y,a,b,c) in enumerate(((1.2,0,9,'cyjan'),(3,0,6,'jniebieski'),(5,0,10,'cyjan'),(7,0,7,'jniebieski'),(9,0,10,'cyjan'),(11,0,6,'jniebieski'))): o.R(a,y,b,y+.4,c)
    o.R(11,2,25,11,'cszary'); o.R(12,2.6,24,8.4,'szary'); o.R(12.8,3,23.2,8,'niebieski'); o.R(13,11,23,12.4,'zolty')
    for x in range(13,23): o.R(x+.7,11,x+1,12.4,'czarny')
    o.P('zolty',(19,3.2),(14.5,6),(17.4,6),(16,7.9),(21.6,5),(18.6,5),(21,3.2))
    o.O(33,7,6,'szary'); o.O(33,7,4.8,'bialy'); o.R(32,3.4,34,4.5,'szary'); o.R(31,3,35,3.5,'jczerwony')
    o.L('czarny',.6,(33,7),(33,5.6)); o.L('jczerwony',.6,(33,7),(35.6,7.8)); o.O(33,7,.6,'czarny')
    o.T(13,9,'REU 256 KB','zolty')
@sc(14)
def mario(o):                                   # pad podlaczony do C64, dwa uklady SID
    o.P('szary',(3,2),(5,1),(24,1),(26,2),(27,5.4),(2,5.4)); o.R(5,1.9,20,4.4,'braz'); o.R(21,2,24,4.4,'czarny')
    for j in range(4):
        for i in range(14): o.R(5.5+i,2.1+j*.5,6.25+i,2.45+j*.5,'czarny')
    o.R(8,4.55,18,4.85,'czarny')
    o.L('cszary',.6,(27,4),(30,4),(30,6.6),(20,6.6),(20,8.6))
    o.R(8,8.5,32,13.5,'szary'); o.O(8.5,11,4,'szary'); o.O(31.5,11,4,'szary')
    o.R(10,9.6,12,12.4,'czarny'); o.R(7.6,10.5,14.4,11.5,'czarny'); o.R(17,11,19,11.4,'cszary'); o.R(21,11,23,11.4,'cszary'); o.O(27.4,11.4,1.5,'jczerwony'); o.O(31.4,10.6,1.5,'jczerwony')
    for y in(1,3.5): 
        o.R(32,y,38,y+1.5,'cszary'); o.T(34,int(y+.5),'SID','bialy',0)
        for x in range(32,38): o.R(x+.2,y-.4,x+.7,y,'szary'); o.R(x+.2,y+1.5,x+.7,y+1.9,'szary')
