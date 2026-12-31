from pet import *
SC={}
def sc(H):
    def f(g):
        def n():
            o=Obraz(H); g(o); return o
        SC[g.__name__]=n; return n
    return f
def gwiazdy(o,l,c='szary'):
    for x,y in l: o.T(x,y,[46],c)
@sc(13)
def pirates(o):
    o.O(33,3,4.5,'zolty')
    for y,a,b in((9.5,0,40),(10,0,40)): pass
    o.R(0,10,40,13,'niebieski')
    for i in range(0,40,4): o.Z(i,11,99,'jniebieski'); o.Z(i+1,11,99,'jniebieski'); o.Z(i+2,12,99,'jniebieski'); o.Z(i+3,12,99,'jniebieski')
    o.P('braz',(5,8),(9,8.5),(24,8.5),(29,7),(26,11),(9,11))
    o.R(10,9.5,24,9.75,'zolty')
    for x in(11,15,19,23): o.R(x,10,x+1,10.5,'czarny')
    for x,t in((11,1.5),(18,.5),(24,2.5)): o.R(x-.25,t,x+.25,8.5,'braz')
    for x,y0,y1,w in((11,2,4.5,3),(11,5,8,4),(18,1.5,4,3),(18,4.5,8,3.4),(24,3,5,2.2),(24,5.5,8,2.6)):
        o.P('bialy',(x-w+.6,y0),(x+w-.6,y0),(x+w,(y0+y1)/2),(x+w-.3,y1),(x-w+.3,y1),(x-w,(y0+y1)/2))
    o.R(18.3,0,22,1,'czerwony')
    o.T(35,6,[86+0],'bialy'); o.T(32,7,[74,75],'bialy'); o.T(2,4,[74,75],'bialy')
def wojownik(o,x,y,c,m,kon):
    sk='jczerwony'
    for a in kon: o.L(c,1.5,*[(x+m*u,y+v) for u,v in a])
    o.O(x+m*0,y-3.6,1.35,sk)
@sc(13)
def ik(o):
    o.P('niebieski',(0,10),(0,8.4),(5,7.2),(12,8.6),(18,7.4),(26,9),(26,10))
    o.R(28,5.5,38.5,10,'braz'); o.R(29,6.5,32,10,'zolty'); o.R(34,6.5,37,10,'zolty'); o.R(30.4,6.5,30.7,10,'braz'); o.R(35.4,6.5,35.7,10,'braz'); o.R(29,8,37,8.2,'braz')
    o.P('czerwony',(26,5.5),(29,3.4),(37.5,3.4),(40,5.5)); o.R(29,3,37.5,3.4,'jczerwony')
    o.R(0,10,40,13,'zielony')
    for x in range(0,40): 
        if x%5==1: o.R(x,11.4,x+2,11.65,'jzielony')
    # kopniecie z wyskoku, garda, pad
    wojownik(o,16,6.5,'bialy',1,[[(0,-2.6),(-.5,0)],[(-.5,0),(6,-.8)],[(-.5,0),(-2,1),(-4.5,.5)],[(0,-2.2),(2,-1.4),(3,-2.2)],[(0,-2.2),(-2.6,-1.4)]])
    wojownik(o,26,8.3,'cyjan',-1,[[(0,-2.6),(0,.4)],[(0,.4),(1.8,2),(1.6,3.6)],[(0,.4),(-1.8,2),(-2.6,3.6)],[(0,-2.2),(2,-1.2),(2.6,-2.6)],[(0,-2.2),(1.4,-.8),(2.8,-1.2)]])
    wojownik(o,6,8.3,'jczerwony',1,[[(0,-2.6),(0,.4)],[(0,.4),(1.8,2),(1.6,3.6)],[(0,.4),(-1.8,2),(-2.6,3.6)],[(0,-2.2),(2,-1.2),(3.4,-2)],[(0,-2.2),(-1.6,-1),(0,-.6)]])
    o.O(6,4.7,1.35,'zolty')
    o.T(1,0,'001200','bialy'); o.T(17,0,'00:21','zolty'); o.T(33,0,'000800','cyjan')
@sc(14)
def ninja(o):
    o.O(5,2.6,3.8,'zolty')
    for x0,x1,y,c in((0,4,5,'niebieski'),(4,8,3,'jniebieski'),(8,11,6,'niebieski'),(24,28,4,'niebieski'),(28,32,6,'jniebieski'),(32,36,2.5,'niebieski'),(36,40,5,'jniebieski')):
        o.R(x0,y,x1,12,c)
        for yy in range(int(y)+1,12):
            for x in range(x0,x1):
                if (x*7+yy*5+x*yy)%4==0: o.T(x,yy,[108 if (x+yy)%2 else 123],'zolty',0)
    o.R(33.7,1,34.3,2.5,'niebieski')
    o.R(0,12,40,14,'cszary'); o.R(0,12,40,12.4,'szary')
    # ninja
    o.R(12,0,23.9,12,'czarny')
    o.L('szary',.9,(13.2,1),(17,5)); 
    o.P('cszary',(14.5,4.4),(22,4.4),(21.5,8),(15,8)); 
    o.E(18.2,2.8,2.9,1.45,'cszary'); o.R(15.9,2.4,20.8,3.1,'jczerwony'); o.R(16.8,2.55,17.6,2.95,'bialy'); o.R(19,2.55,19.8,2.95,'bialy')
    o.P('czerwony',(20.8,2),(24,2.6),(24,3.4),(20.8,2.8))
    o.L('cszary',1.8,(21.4,5),(24.6,6.4),(27,5.2)); o.L('cszary',1.8,(15,5),(12.6,7),(15,8.4))
    o.R(15,7.8,21.6,8.5,'czerwony'); o.L('cszary',2.2,(16.5,9),(14,10.6),(13.6,13)); o.L('cszary',2.2,(20.2,9),(22.4,10.6),(23,13))
    o.L('bialy',.7,(27.4,5),(32,0.6)); o.L('zolty',.9,(26.3,4.6),(28.7,5.7)); o.O(27,5.4,.9,'jczerwony')
def banka(o,x,y,r,c='cyjan'):
    o.O(x,y,r,c); o.O(x,y,r-.55,'czarny'); o.O(x-r*.4,y-r*.17,r*.18,'bialy')
@sc(14)
def elite(o):
    gwiazdy(o,[(2,1),(8,3),(33,1),(37,4),(5,7),(29,0),(16,1)],'bialy')
    o.O(32,5.4,5.2,'zielony'); o.O(32,5.4,4.7,'czarny'); o.L('zielony',.3,(27,5.4),(37,5.4)); 
    # wlasny statek: grot z trzech scian
    o.P('czarny',(16,1.2),(31,7.4),(16,9.6),(1,7.4))
    o.P('bialy',(15.6,1.6),(15.6,6.8),(3,7)); o.P('szary',(16.4,1.6),(16.4,6.8),(29,7)); o.P('jniebieski',(3,7.5),(15.6,7.3),(15.6,9.4)); o.P('niebieski',(29,7.5),(16.4,7.3),(16.4,9.4))
    o.R(12,4.8,14,5.6,'cyjan'); o.R(18,4.8,20,5.6,'cyjan'); o.R(8,8,9.4,8.4,'jczerwony'); o.R(22.6,8,24,8.4,'jczerwony')
    o.R(0,10,40,14,'czarny')
    o.E(20,12,9,1.7,'jzielony'); o.E(20,12,8.6,1.55,'czarny'); o.L('jzielony',.25,(12,12.45),(28,12.45)); o.L('jzielony',.25,(20.5,10.5),(20.5,13.5))
    o.R(22.6,11.2,23.4,11.6,'zolty'); o.R(16,12.4,16.8,12.8,'jczerwony')
    for i,(n,k) in enumerate((('FS',6),('AS',5),('FU',3))): o.T(1,10+i,n,'szary'); o.T(4,10+i,[121]*k,'jzielony' if i<2 else 'zolty')
    for i,(n,k) in enumerate((('SP',5),('LT',2),('AL',4))): o.T(37,10+i,n,'szary'); o.T(31,10+i,[121]*k,'jczerwony' if i==0 else 'cyjan')
