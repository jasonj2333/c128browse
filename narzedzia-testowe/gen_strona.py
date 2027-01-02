import re,os
S='/tmp/lar/telegazeta-c128/strony/'; D='/mnt/project-files/przegladarkaC128/strona/'
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
M={'110':'kanal.html','111':'filmy.html','112':'tematy.html','120':'projekt.html','121':'dzialanie.html','122':'projekt.html','123':'zrodla.html','124':'c64.html','130':'carty.html','131':'carty.html','132':'carty.html','133':'carty.html','140':'wlasna.html','150':'vermeer.html','200':'carty.html','210':'wic64.html','220':'ultimate.html','230':'teensyrom.html','240':'porownanie.html','100':'index.html','101':'index.html'}
def strona(plik,tytul,tresc,wroc='<a href="index.html">Strona główna</a>',nast=None):
    nav=wroc+(' &nbsp;<a href="%s">%s &gt;</a>'%nast if nast else '')
    open(D+plik,'w').write(f'<!doctype html>\n<html>\n<head>\n<meta charset="utf-8">\n<title>{tytul}</title>\n</head>\n<body>\n{nav}\n<hr>\n{tresc}\n<hr>\n{nav}\n</body>\n</html>\n')
def tekst(nr,pomin=()):
    out=[];akt=None;typ=None
    def koniec():
        nonlocal akt,typ
        if akt is None: return
        t=esc(akt).replace('\x01','<b>').replace('\x02','</b>')
        t=re.sub(r'(?:na )?stron(?:ie|a) (\d{3})',lambda m:'na stronie <a href="%s">%s</a>'%(M[m[1]],nr_tyt.get(m[1],m[1])) if m[1] in M else m[0],t)
        out.append((typ,t)); akt=None
    for l in open(S+nr+'.txt').read().split('\n'):
        if l.startswith('przyciski') or l.startswith('|') : continue
        if l=='---' or not l.strip(): koniec(); continue
        n=re.sub(r'\{\d+\}(\{bialy\})?\d/\d$','',l); n=re.sub(r'stron(a|ie) \{zolty\}(\d{3})(\{bialy\})?',r'stron\1 \2',n)
        wys='{wysokie}' in n and '{tlo' in n
        h=re.match(r'^\{zielony\}([^{]+)$',n); 
        poz=re.match(r'^\{zolty\}(\*|\d)\{bialy\}\{3\}(.*)$',n)
        dal=re.match(r'^\{3\}(.*)$',n)
        zz=re.match(r'^\{zolty\}([^{]+)$',n)
        czy=lambda s:re.sub(r'\{[^}]*\}','',re.sub(r'\{zolty\}([^{]+)\{bialy\}',lambda m:'\x01'+m[1]+'\x02',s)).strip()
        if wys: koniec(); out.append(('h1',esc(czy(n)))); continue
        if h: koniec(); out.append(('h2',esc(czy(n)))); continue
        if poz: koniec(); typ='li' if poz[1]=='*' else 'nr'; akt=(poz[1]+'. ' if typ=='nr' else '')+czy(poz[2]); continue
        if dal and akt is not None: akt+=' '+czy(dal[1]); continue
        if zz:
            if typ=='b' and akt is not None: akt+=' '+czy(n)
            else: koniec(); typ='b'; akt=czy(n)
            continue
        if re.match(r'^\{blekitny\}(Plik|Start)',n): koniec(); typ='p'; akt=re.sub(r'\{8\}',' ',n); akt=czy(akt); continue
        if akt is None or typ!='p': koniec(); typ='p'; akt=czy(n)
        else: akt+=' '+czy(n)
    koniec()
    s='';lista=False
    for i,(t,x) in enumerate(out):
        if t=='h1' and x in pomin: continue
        if t!='li' and lista: s+='</ul>\n'; lista=False
        if t=='li' and not lista: s+='<ul>\n'; lista=True
        s+={'h1':'<h1>%s</h1>\n','h2':'<h2>%s</h2>\n','li':'<li>%s</li>\n','nr':'<p>%s</p>\n','p':'<p>%s</p>\n','b':'<p><b>%s</b></p>\n'}[t]%x
    return s+('</ul>\n' if lista else '')
nr_tyt={'130':'o trzech cartach','124':'o wersji na C64','200':'o cartach'}
# --- grafika z klockow: 2x2 piksele na znak
Q={0:(0,0x20),1:(0,0xac),2:(0,0xbb),3:(0,0xa2),4:(0,0xbc),5:(1,0xa1),6:(0,0xbf)and(1,0xbf),8:(0,0xbe),9:(0,0xbf),10:(0,0xa1)}
Q[7]=(1,0xbe);Q[11]=(1,0xbc);Q[13]=(1,0xbb);Q[14]=(1,0xac);Q[12]=(1,0xa2);Q[15]=(1,0x20)
K={'1':'96','2':'99','3':'9e','4':'9a','5':'9c','6':'9f','7':'05'}
def grafika(w,szer=0):
    w=[x+'.'*80 for x in w]
    if len(w)%2: w.append('.'*80)
    o=''
    for y in range(0,len(w),2):
        r='';kol=None;neg=0
        for x in range(0,szer or 78,2):
            c=[w[y][x],w[y][x+1],w[y+1][x],w[y+1][x+1]]
            m=sum(b for b,z in zip((8,4,2,1),c) if z!='.'); n,z=Q[m]
            f=[a for a in c if a!='.']
            if f:
                k=max(dict.fromkeys(f),key=f.count)
                if k!=kol: r+='%'+K[k]; kol=k
            if n!=neg: r+='%12' if n else '%92'; neg=n
            r+='%%%02x'%z
        r=r if szer else re.sub(r'(%20)+$','',r)if not neg else r
        o+='<petscii'+r+'%0d>\n'
    return o
G={'C':'.######. ######## ##....## ##...... ##...... ##....## ######## .######.',
'1':'...##... ..###... .####... ...##... ...##... ...##... .######. .######.',
'2':'.######. ######## ##....## .....### ..####.. .###.... ######## ########',
'8':'.######. ######## ##....## .######. .######. ##....## ######## .######.',
'N':'##....## ###...## ####..## ##.##.## ##..#### ##...### ##....## ##....##',
'E':'######## ######## ##...... ######.. ######.. ##...... ######## ########',
'T':'######## ######## ...##... ...##... ...##... ...##... ...##... ...##...'}
def napis(t):
    w=['....']*8;kol='1324561';i=0
    for z in t:
        if z==' ': w=[x+'....' for x in w]; continue
        for y,x in enumerate(G[z].split()): w[y]+=x.replace('#',kol[i%7])+'..'
        i+=1
    w=[x[:-2] for x in w]; print('\n'.join(w)); return w,len(w[0])
bl=[];b=[]
for l in open(S+'100.txt').read().split('\n')+['']:
    if l.startswith('|'): b.append(l[1:])
    elif b: bl.append(b); b=[]
logo,zycz=bl
strona('zyczenia.html','Szczęśliwego Nowego Roku!',grafika(zycz)+'''<petscii%05>
<h1>Szczęśliwego Nowego Roku 2027!</h1>
<p>Dużo zdrowia, spokoju i czasu na hobby, dyskietek bez błędów odczytu i Commodore, które zawsze wita: READY.</p>
<p>życzy Jerzy Jasonek</p>''')
idx='''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>C128 NET - Jerzy Jasonek</title>
</head>
<body>
<petscii%0e>
'''+grafika(*napis('C128 NET'))+'''<br>
<petscii%05>Własne strony na Commodore 128 w trybie 80 kolumn.
<h2>Kanał na YouTube</h2>
<ul>
<li><a href="kanal.html">O kanale</a></li>
<li><a href="filmy.html">Filmy o Commodore 128</a></li>
<li><a href="tematy.html">Co jeszcze na kanale</a></li>
</ul>
<h2>Polska telegazeta</h2>
<ul>
<li><a href="projekt.html">O projekcie</a></li>
<li><a href="zrzuty.html">Zrzuty ekranu z programu</a></li>
<li><a href="dzialanie.html">Jak to działa</a></li>
<li><a href="c64.html">Wersja na C64</a></li>
<li><a href="wlasna.html">Zrób własną telegazetę</a></li>
<li><a href="zrodla.html">Na czym się opiera</a></li>
</ul>
<h2>Przeglądarka C128</h2>
<ul>
<li><a href="przegladarka.html">O projekcie</a></li>
<li><a href="przegladarka-obsluga.html">Uruchomienie i klawisze</a></li>
<li><a href="przegladarka-dzialanie.html">Jak to działa</a></li>
<li><a href="html.html">HTML dla C128: jak pisać strony</a></li>
<li><a href="kolory.html">Kolory na stronach: przykłady</a></li>
<li><a href="testy.html">Strony testowe</a></li>
</ul>
<h2>Carty z internetem</h2>
<ul>
<li><a href="carty.html">Trzy carty, trzy drogi</a></li>
<li><a href="wic64.html">WiC64</a></li>
<li><a href="ultimate.html">Ultimate II+</a></li>
<li><a href="teensyrom.html">TeensyROM</a></li>
<li><a href="porownanie.html">Porównanie w tabeli</a></li>
<li><a href="wszystko.html">Wszystko o cartach na jednej długiej stronie</a></li>
</ul>
<h2>Gra i zabawa</h2>
<ul>
<li><a href="http://jasonek.pl/gry/">Gry na C64 i C128</a></li>
<li><a href="http://jasonek.pl/commodore/">Moje Commodore: komputery i akcesoria</a></li>
<li><a href="vermeer.html">Vermeer po polsku</a></li>
<li><a href="zyczenia.html">Życzenia noworoczne w PETSCII</a></li>
</ul>
</body>
</html>
'''
open(D+'index.html','w').write(idx)
strona('kanal.html','O kanale',tekst('110'),nast=('filmy.html','Filmy'))
strona('filmy.html','Filmy o Commodore 128',tekst('111'),nast=('tematy.html','Inne tematy'))
strona('tematy.html','Co jeszcze na kanale',tekst('112'),nast=('vermeer.html','Vermeer'))
p=tekst('120')
p=re.sub(r'<p>Dalszy ciąg.*?</p>\n','',p); p=p.replace('<h1>O PROJEKCIE</h1>\n','').replace('<h2>Co jest potrzebne</h2>','<p>Tak to wygląda: <a href="zrzuty.html">zrzuty ekranu z programu</a></p>\n<h2>Co jest potrzebne</h2>')
strona('projekt.html','O projekcie','<h1>O PROJEKCIE</h1>\n'+p,nast=('dzialanie.html','Jak to działa'))
# zrzuty.html (zrzuty telegazety) poprawia się ręcznie, ten skrypt jej nie tworzy
strona('dzialanie.html','Jak to działa','''<h1>JAK TO DZIAŁA</h1>
<pre><petscii%96%12> 1 NADAWCA   <petscii%92%05>   Strona telegazety leży w internecie jako obrazek.
<petscii%9e>      |
<petscii%99%12> 2 KONWERTER <petscii%92%05>   Program w PHP rozpoznaje na obrazku litery, kolory i grafikę.
<petscii%9e>      |<petscii%05>         Składa z nich pakiet dla C128.
<petscii%9f%12> 3 CART      <petscii%92%05>   Pobiera pakiet z sieci: zawsze 6656 bajtów.
<petscii%9e>      |
<petscii%9e%12> 4 C128      <petscii%92%05>   Wgrywa znaki do układu VDC i rysuje stronę.
</pre>
<h2>Po co konwerter?</h2>
<p>Rozpoznawanie obrazka byłoby dla C128 bardzo powolne. Serwer robi to za niego i dla każdej strony przygotowuje osobny zestaw 256 znaków.</p>
<h2>A w tej przeglądarce?</h2>
<p>Tu serwer wysyła zwykłą stronę HTML, a znaczniki, kolory i łamanie wierszy opracowuje sam C128.</p>''',nast=('c64.html','Wersja na C64'))
strona('c64.html','Wersja na C64',tekst('124').replace('<h2>Co jest potrzebne</h2>','<p><a href="zrzuty.html">Zrzuty ekranu z programu</a></p>\n<h2>Co jest potrzebne</h2>'),nast=('wlasna.html','Zrób własną'))
strona('wlasna.html','Zrób własną telegazetę','''<h1>ZRÓB WŁASNĄ TELEGAZETĘ</h1>
<p>Własna stacja to zwykłe pliki tekstowe w katalogu "strony" konwertera.</p>
<p>1. Utwórz plik, na przykład 300.txt. Nazwa to numer strony.</p>
<p>2. Wpisz do 24 wierszy po 40 znaków.</p>
<p>3. Kolory podaj w nawiasach klamrowych: {zielony}, {zolty}...</p>
<p>4. Wgraj plik na serwer i gotowe.</p>
<h2>Przykład</h2>
<pre>{tlo niebieski}{wysokie}{zolty} MOJA STRONA

{zielony}Lista zakupów
{zolty}*{bialy}{3}dyskietki 5,25 cala
{zolty}*{bialy}{3}joystick</pre>
<h2>Strona dla tej przeglądarki</h2>
<p>Jest jeszcze prościej: wystarczy zwykły plik HTML w kodowaniu UTF-8, bez CSS i JavaScriptu.</p>
<p>Tekst i tło mogą mieć kolory: <a href="kolory.html">przykłady</a>.</p>
<p>Wszystkie znaczniki opisuje instrukcja <a href="html.html">HTML dla C128</a>.</p>
<pre>&lt;html&gt;
&lt;head&gt;&lt;title&gt;Moja strona&lt;/title&gt;&lt;/head&gt;
&lt;body&gt;
&lt;h1&gt;Witaj&lt;/h1&gt;
&lt;p&gt;Tu jest &lt;b&gt;ważny&lt;/b&gt; tekst.&lt;/p&gt;
&lt;a href="index.html"&gt;Strona główna&lt;/a&gt;
&lt;/body&gt;
&lt;/html&gt;</pre>''',nast=('zrodla.html','Źródła'))
def vermeer():
    t=tekst('150').replace('<p>VERMEER Ariolasoft','<p>Ariolasoft')
    t,n=re.subn(r'<p>Wersje po polsku.*?</p>','<p>Są trzy wersje po polsku: na C64, na C64 z pamięcią REU i na Commodore 128. Ich opisy są niżej.</p>',t)
    assert n==1; return t.replace('Do pobrania: vermeer.jasonek.pl','Do pobrania: <a href="https://vermeer.jasonek.pl/">vermeer.jasonek.pl</a>')
def zrodla():
    t=tekst('123')
    for a in ('Pomysł, czcionka','Obsługa WiC64','Obsługa sieci','Modem i sieć'): assert ' '+a in t; t=t.replace(' '+a,'<br>'+a)
    return t.replace('<p>Dziękujemy!</p>','<p><b>Dziękujemy!</b></p>')
# obraz robi petscii_obraz.py (zdjecie z Wikimedia Commons, domena publiczna)
OBRAZ=open('/mnt/project-files/przegladarkaC128/narzedzia-testowe/dziewczyna.petscii').read()
strona('vermeer.html','Vermeer po polsku',OBRAZ+'<p>Jan Vermeer, <b>Dziewczyna z perłą</b>, około 1665. Tutaj w znakach PETSCII.</p>\n'+vermeer())
strona('zrodla.html','Na czym się opiera',zrodla())
W={n:tekst(n) for n in ('131','132','133','210','220','230')}
W['230']=W['230'].replace('jest na stronie 5/5','jest w części o wersji z plusem')
gl='<a href="index.html">Strona główna</a> &nbsp;<a href="carty.html">Carty</a>'
strona('carty.html','Trzy carty, trzy drogi','''<h1>TRZY CARTY, TRZY DROGI</h1>
<p>Strona jest zawsze ta sama. Różni się to, ile pracy bierze na siebie cart.</p>
'''+W['131']+'<p><a href="wic64.html">Więcej o WiC64</a></p>\n'+W['132'].replace('<p>Wersja dla trybu 64: stronie','<p>Wersja dla trybu 64: na stronie')+'<p><a href="ultimate.html">Więcej o Ultimate II+</a></p>\n'+W['133']+'<p><a href="teensyrom.html">Więcej o TeensyROM</a></p>',nast=('porownanie.html','Porównanie'))
strona('wic64.html','WiC64',W['210'],gl,('ultimate.html','Ultimate II+'))
strona('ultimate.html','Ultimate II+',W['220'],gl,('teensyrom.html','TeensyROM'))
strona('teensyrom.html','TeensyROM',W['230'],gl,('porownanie.html','Porównanie'))
T=[l.split('|') for l in '''Miejsce|user port|expansion port|expansion port
Sieć|WiFi|kabel, II+L także WiFi|kabel
Stacja dysków|nie|tak|nie
Szybkie PRG|z sieci|tak|tak
Cartridge CRT|nie|tak|tak
Freezery|nie|tak|tylko TeensyROM+
REU|nie|do 16 MB|tylko TeensyROM+
Magnetofon|nie|tak, z przejściówką|nie
Dodatkowy SID|nie|tak|nie
MIDI przez USB|nie|nie|tak
Modem do BBS|własny program Telnet|tak|tak
Adres https|tak|nie|nie'''.split('\n')]
kol=lambda s:'96' if s.startswith('nie') else '99' if s.startswith(('tak','do 16')) else '9e'
t='<petscii%9f>'+''.join(x.ljust(w) for x,w in zip(['','WiC64','Ultimate II+','TeensyROM'],[16,23,24,16])).rstrip()+'\n'
for r in T: t+='<petscii%05>'+r[0].ljust(16)+''.join('<petscii%%%s>%s'%(kol(x),x.ljust(w)) for x,w in zip(r[1:3],[23,24]))+'<petscii%%%s>%s\n'%(kol(r[3]),r[3])
strona('porownanie.html','Porównanie cartów','<h1>PORÓWNANIE CARTÓW</h1>\n<pre>'+t+'<petscii%05></pre>\n<p>WiC64 zajmuje inny port niż pozostałe.</p>',gl)
strona('wszystko.html','Wszystko o cartach','<h1>WSZYSTKO O CARTACH</h1>\n<p>Ta strona jest celowo bardzo długa. Klawisze N i P przełączają jej części, a CLR przechodzi na koniec bieżącej części.</p>\n'+''.join(W[n] for n in ('131','210','132','220','133','230'))+vermeer()+'<h1>O PROJEKCIE</h1>\n'+p+tekst('124')+zrodla()+'<p><b>To już naprawdę koniec.</b></p>',gl)
# --- projekt przegladarki
PR='<a href="index.html">Strona główna</a> &nbsp;<a href="przegladarka.html">Przeglądarka C128</a>'
TE='<a href="index.html">Strona główna</a> &nbsp;<a href="testy.html">Strony testowe</a>'
strona('przegladarka.html','Przeglądarka C128','''<h1>PRZEGLĄDARKA C128</h1>
<p>Strony WWW na Commodore 128, w 80 kolumnach i z polskimi literami. Właśnie jej używasz, jeśli czytasz ten tekst na C128.</p>
<p>Pomysł wziął się z przeglądarki wbudowanej w TeensyROM. Ta wersja działa z kartą Ultimate II+ i jest napisana od nowa w asemblerze 6502, z pomocą Claude Code.</p>
<h2>Więcej o projekcie</h2>
<ul>
<li><a href="przegladarka-obsluga.html">Uruchomienie i klawisze</a></li>
<li><a href="przegladarka-dzialanie.html">Jak to działa</a></li>
<li><a href="html.html">HTML dla C128: jak pisać strony</a></li>
<li><a href="testy.html">Strony testowe</a></li>
</ul>
<h2>Co potrafi</h2>
<ul>
<li>pokazuje nagłówki, listy, tabele, odsyłacze i zwykłe pliki tekstowe</li>
<li>rozumie znacznik petscii z TeensyROM, więc strona może mieć kolory i grafikę</li>
<li>wyświetla polskie litery zapisane w UTF-8</li>
<li>otwiera odsyłacze po wpisaniu ich numeru</li>
<li>zapisuje zakładki na dyskietce</li>
<li>pozwala wpisać własną stronę domową i adres pośrednika (klawisz A)</li>
<li>pamięta 12 ostatnich adresów, do których można wrócić</li>
<li>dzieli bardzo długie strony na części</li>
<li>przełącza szerokość strony między 80 a 40 kolumnami</li>
</ul>
<h2>Czego nie potrafi</h2>
<ul>
<li>otwierać stron z adresem https bez pomocy pośrednika na komputerze</li>
<li>wysyłać formularzy i pobierać plików</li>
<li>pokazywać zdjęć, zamiast nich widać opis obrazka</li>
<li>uruchamiać skryptów JavaScript</li>
</ul>
<h2>Co jest potrzebne</h2>
<ul>
<li>Commodore 128 z 64 KB pamięci VDC, na przykład C128 DCR</li>
<li>monitor 80-kolumnowy (RGBI)</li>
<li>Ultimate II+ albo II+L podłączony do sieci</li>
</ul>''')
strona('przegladarka-obsluga.html','Uruchomienie i klawisze','''<h1>URUCHOMIENIE I KLAWISZE</h1>
<h2>Uruchomienie</h2>
<p>1. W ustawieniach Ultimate włącz Command Interface i zapisz ustawienia.</p>
<p>2. Zamontuj dyskietkę przegladarka.d64 opcją Mount Disk. Opcja Run Disk przełącza C128 w tryb 64.</p>
<p>3. W trybie 128 wpisz <b>RUN"PRZEGLADARKA"</b></p>
<p>4. Przełącz monitor na 80 kolumn.</p>
<h2>Klawisze</h2>
<pre><petscii%9e>kursor dół, góra    <petscii%05>przewijanie o wiersz
<petscii%9e>spacja albo F7, F1  <petscii%05>następny, poprzedni ekran
<petscii%9e>HOME, CLR           <petscii%05>początek, koniec strony
<petscii%9e>kursor prawo, lewo  <petscii%05>następny, poprzedni odsyłacz
<petscii%9e>numer i RETURN      <petscii%05>otwórz odsyłacz o tym numerze
<petscii%9e>RETURN              <petscii%05>otwórz zaznaczony odsyłacz
<petscii%9e>B albo DEL          <petscii%05>wstecz
<petscii%9e>U                   <petscii%05>wpisz adres
<petscii%9e>H                   <petscii%05>strona startowa
<petscii%9e>R                   <petscii%05>odśwież stronę
<petscii%9e>D                   <petscii%05>dodaj stronę do zakładek
<petscii%9e>Z                   <petscii%05>lista zakładek
<petscii%9e>K                   <petscii%05>usuń zakładkę zaznaczoną na liście
<petscii%9e>L                   <petscii%05>pokaż albo ukryj numery odsyłaczy
<petscii%9e>N, P                <petscii%05>następna, poprzednia część długiej strony
<petscii%9e>F                   <petscii%05>szerokość: 80 albo 40 kolumn
<petscii%9e>STOP                <petscii%05>przerwij pobieranie
<petscii%9e>A                   <petscii%05>ustawienia
<petscii%9e>? albo HELP         <petscii%05>pomoc
<petscii%9e>X                   <petscii%05>koniec (reset C128)
</pre>
<h2>Ustawienia</h2>
<p>Klawisz <b>A</b> otwiera ustawienia. Możesz tam wpisać:</p>
<ul>
<li>stronę domową, która otwiera się na początku i po naciśnięciu H</li>
<li>adres pośrednika, czyli programu na serwerze, który otwiera strony https i obrazki</li>
<li>hasło pośrednika, jeśli je ma</li>
</ul>
<p>Naciśnij cyfrę, popraw tekst i naciśnij RETURN. Klawisz SHIFT z CLR kasuje cały tekst, a ESC rezygnuje ze zmiany.</p>
<p>Cyfra 4 ustawia jako domową stronę, którą właśnie oglądasz. Cyfra 5 przywraca adresy, z którymi powstała dyskietka.</p>
<p>Ustawienia zapisują się na dyskietce w pliku USTAWIENIA.</p>
<h2>Zakładki</h2>
<p>Przeglądarka zapisuje je na dyskietce, z której została uruchomiona. Mieści się ich 16. Dyskietka nie może być zabezpieczona przed zapisem.</p>''',wroc=PR,nast=('przegladarka-dzialanie.html','Jak to działa'))
strona('przegladarka-dzialanie.html','Jak działa przeglądarka','''<h1>JAK DZIAŁA PRZEGLĄDARKA</h1>
<pre><petscii%96%12> 1 ADRES     <petscii%92%05>   Wybierasz odsyłacz albo wpisujesz adres.

<petscii%9e%12> 2 KARTA     <petscii%92%05>   Ultimate II+ łączy się z serwerem przez sieć.

<petscii%99%12> 3 POBRANIE  <petscii%92%05>   Serwer odsyła stronę, czyli zwykły tekst HTML.

<petscii%9f%12> 4 ZNACZNIKI <petscii%92%05>   C128 czyta znaczniki i składa z nich gotowe wiersze.

<petscii%9c%12> 5 EKRAN     <petscii%92%05>   Układ VDC pokazuje wiersze w 80 kolumnach.
</pre>
<h2>Gdzie mieści się strona</h2>
<p>Gotowa strona leży w pamięci układu VDC. Dlatego potrzebne są 64 KB, a przewijanie nie wymaga ponownego pobierania.</p>
<p>W pamięci mieści się 320 wierszy. Jeśli strona jest dłuższa, klawisz <b>N</b> pobiera ją jeszcze raz i pokazuje następną część.</p>
<h2>Skąd polskie litery</h2>
<p>C128 nie ma polskich liter, więc program rysuje własne kształty znaków i wpisuje je do pamięci VDC.</p>
<h2>Strony https</h2>
<p>Adres https oznacza szyfrowane połączenie. Karta go nie obsługuje, więc takie strony pobiera i upraszcza pośrednik, czyli skrypt PHP na komputerze w domu.</p>''',wroc=PR,nast=('testy.html','Strony testowe'))
strona('testy.html','Strony testowe','''<h1>STRONY TESTOWE</h1>
<p>Na tych stronach można sprawdzić, czy przeglądarka działa poprawnie.</p>
<ul>
<li><a href="test-znaczniki.html">Znaczniki i polskie litery</a></li>
<li><a href="test-petscii.html">Kolory i znaki PETSCII</a></li>
<li><a href="test-adresy.html">Rodzaje odsyłaczy i błędy</a></li>
<li><a href="tekst.txt">Zwykły plik tekstowy</a></li>
<li><a href="wszystko.html">Długa strona w dwóch częściach</a></li>
<li><a href="porownanie.html">Szeroka tabela w kolorach</a></li>
<li><a href="zyczenia.html">Grafika PETSCII</a></li>
</ul>
<h2>Strona na innym serwerze</h2>
<ul>
<li><a href="http://teensy.jasonek.pl/">teensy.jasonek.pl</a>, przygotowana dla TeensyROM</li>
</ul>''',wroc=PR)
strona('test-znaczniki.html','Test: znaczniki','''<h1>Nagłówek h1</h1>
<h2>Nagłówek h2</h2>
<h3>Nagłówek h3</h3>
<h4>Nagłówek h4</h4>
<h5>Nagłówek h5</h5>
<h6>Nagłówek h6</h6>
<p>Zwykły akapit. <b>Tekst w znaczniku b</b> i <strong>w znaczniku strong</strong>, a potem znowu zwykły.</p>
<p>Zwykłe litery, <font size="7">duże Żółć</font> i znowu zwykłe.</p>
<p>Małe litery: ą ć ę ł ń ó ś ź ż. Wielkie: Ą Ć Ę Ł Ń Ó Ś Ź Ż.<br>
Zażółć gęślą jaźń. PCHNĄĆ W TĘ ŁÓDŹ JEŻA LUB OŚM SKRZYŃ FIG.</p>
<p>Encje: &lt; &gt; &amp; &quot; &copy; &deg; &hellip; &bdquo;cudzysłów&rdquo; &ndash; myślnik, &#261; &#x142;. Znaki: @ # $ % ^ * ( ) [ ] { } \\ | ~ ` _</p>
<hr>
<h2>Listy</h2>
<ul>
<li>krótki punkt</li>
<li>punkt tak długi, że nie mieści się w jednym wierszu na ekranie, więc jego dalszy ciąg powinien się zacząć równo pod pierwszym słowem, a nie pod gwiazdką</li>
<li>punkt z <a href="index.html">odsyłaczem</a> w środku</li>
</ul>
<h2>Tabela</h2>
<table>
<tr><th>Komputer</th><th>Rok</th></tr>
<tr><td>C64</td><td>1982</td></tr>
<tr><td>C128</td><td>1985</td></tr>
</table>
<h2>Program w znaczniku pre</h2>
<pre>10 FOR I=1 TO 10
20   PRINT "C128",I
30 NEXT I</pre>
<h2>Obrazek i bardzo długie słowo</h2>
<img src="brak.png" alt="tu byłby obrazek">
<p>KonstantynopolitańczykowianeczkaKonstantynopolitańczykowianeczkaKonstantynopolitańczykowianeczka</p>
<script>if (1 < 2) document.write("<b>Tego nie powinno być widać</b>");</script>
<style>b { color: red }</style>
<!-- tego też nie widać -->
<p>Powyżej jest jeszcze skrypt, arkusz stylów i komentarz. Nie powinno być po nich śladu.</p>''',wroc=TE,nast=('test-petscii.html','PETSCII'))
N=[('05','biały'),('1c','czerwony'),('9f','błękitny'),('9c','fioletowy'),('1e','zielony'),('1f','niebieski'),('9e','żółty'),('81','pomarańczowy'),('95','brązowy'),('96','jasnoczerwony'),('97','ciemnoszary'),('98','szary'),('99','jasnozielony'),('9a','jasnoniebieski'),('9b','jasnoszary')]
hx=lambda a,b:''.join('%%%02x'%i for i in range(a,b))
strona('test-petscii.html','Test: PETSCII','<h1>Kolory</h1>\n<pre>'+''.join('<petscii%%%s%%12%%20%%20%%20%%20%%20%%20%%92> %s\n'%n for n in N)+'''</pre>
<h2>Znaki graficzne: wielkie litery i grafika</h2>
<petscii%8e%05'''+hx(0xa0,0xc0)+'%0d'+hx(0xc0,0xe0)+'''%0d>
<h2>Znaki graficzne: małe i wielkie litery</h2>
<petscii%0e%05'''+hx(0xa0,0xc0)+'%0d'+hx(0xc0,0xe0)+'''%0d>
<h2>Ramka na 40 kolumn</h2>
<petscii%8e%9f%b0'''+'%c0'*38+'%ae%0d%dd'+'%20'*38+'%dd%0d%ad'+'%c0'*38+'''%bd%0d%0e%05>
<p>Ramka powinna być na środku ekranu i domknięta z każdej strony. Klawisz F przełącza stronę na 40 kolumn.</p>''',wroc=TE,nast=('test-adresy.html','Odsyłacze'))
strona('test-adresy.html','Test: odsyłacze','''<h1>Rodzaje odsyłaczy</h1>
<ul>
<li><a href="index.html">zwykły względny</a></li>
<li><a href="./index.html">z kropką</a></li>
<li><a href="../strona/index.html">przez katalog wyżej</a></li>
<li><a href="index.html?k=1&amp;s=100">z parametrami</a></li>
<li><a href="http://teensy.jasonek.pl/c128.html">na inny serwer</a></li>
</ul>
<h2>Te powinny skończyć się komunikatem</h2>
<ul>
<li><a href="nie-ma-takiej.html">strona, której nie ma</a> (kod 404)</li>
<li><a href="http://nie-ma-takiego-serwera.invalid/">serwer, którego nie ma</a></li>
<li><a href="mailto:ktos@example.com">adres e-mail</a></li>
<li><a href="https://github.com/">strona tylko z HTTPS</a></li>
</ul>''',wroc=TE)
open(D+'tekst.txt','w').write('''ZWYKŁY PLIK TEKSTOWY

Przeglądarka pokazuje go bez żadnych zmian: ze spacjami   w środku,
    z wcięciami i ze znakami < > & zamiast znaczników.

Kolumna A       Kolumna B       Kolumna C
---------       ---------       ---------
C64             1982            40 kolumn
C128            1985            80 kolumn

Klawisz B wraca do poprzedniej strony.
''')
