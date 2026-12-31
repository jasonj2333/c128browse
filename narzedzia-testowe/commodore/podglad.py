import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','gry'))
import sceny; from pet import podglad,Image
L=sys.argv[2:] or list(sceny.SC); K=3; im=Image.new('RGB',(K*330,((len(L)+K-1)//K)*280),(60,60,60))
for i,n in enumerate(L):
    g=podglad(sceny.SC[n]().pola()); im.paste(g.resize((320,g.height*320//g.width)),(i%K*330,i//K*280))
im.save(sys.argv[1])
