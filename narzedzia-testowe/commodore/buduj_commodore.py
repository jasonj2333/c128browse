# Buduje witryne commodore/ (moje komputery i akcesoria). Uzycie: python3 buduj_commodore.py folder_wyjsciowy
# CHARGEN = plik chargen-390059-01.bin z emulatora VICE. Rysunki: sceny.py, zamiana na PETSCII: ../gry/pet.py
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','gry'))
from pet import html
from sceny import SC
W=sys.argv[1]; os.makedirs(W,exist_ok=True)
k=lambda c:'<petscii%'+c+'>'
CY,BI,ZI,SZ=map(k,('9f','05','99','9b'))
PASEK='<petscii%8e'+''.join('%'+c+'%a2'*10 for c in('96','9e','99','9a'))+'%0d%0e%05>'      # cztery kolory, jak pasek na obudowie
MENU=[('index.html','Start'),('komputery.html','Komputery'),('akcesoria.html','Akcesoria')]
def strona(plik,tytul,tresc,rys,lewo=None,prawo=None):
    m=' &nbsp;'.join('<a href="%s">%s</a>'%a for a in MENU if a[0]!=plik)
    d=[]
    if lewo: d.append('<a href="%s">&lt; %s</a>'%lewo)
    if prawo: d.append('<a href="%s">%s &gt;</a>'%prawo)
    t='<!doctype html>\n<html>\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n</head>\n<body>\n'%tytul
    if plik!='index.html': t+=m+'<br>\n'
    t+=html(SC[rys]().pola())+'\n'+PASEK+'\n'+tresc+'\n'+PASEK+'\n'
    if d: t+=' &nbsp;'.join(d)+'<br>\n'
    if plik!='index.html': t+=m+'\n'
    open(W+'/'+plik,'w',encoding='utf-8',newline='\n').write(t+'</body>\n</html>\n')
# Zdjecia wlasne sa w commodore/zdjecia, cudze to tylko odsylacze (plikow nie kopiujemy). Adres musi konczyc sie na .jpg/.png, wtedy przegladarka puszcza go przez posrednika.
_M='https://upload.wikimedia.org/wikipedia/commons/'; _C='https://www.c64-wiki.com/images/'; _K='https://codeberg.org/KimJorgensen/'
_U='https://ultimate64.com/Ultimate64_data/Ultimate64/media/products/'; _B='https://breadbox64.com/wp-content/uploads/2015/08/'; _P='https://breadbox64.com/wp-content/uploads/2018/12/'
def _T(p): return _M+'thumb/'+p+'/960px-'+p.split('/')[-1]      # miniatura 960 punktow: szybsza, a oryginaly Wikimedia czasem odmawia
wm=lambda autor:'Wikimedia Commons, '+autor
_Z='zdjecia/'; MOJE='zdjęcie własne'; KARTY=(_Z+'carty.jpg','Zdjęcie: WiC64, Ultimate i TeensyROM obok siebie',MOJE)      # karta-*.jpg to wycinki z carty.jpg
ZDJECIA=dict(
 c64=[(_T('e/e9/Commodore-64-Computer-FL.jpg'),'Zdjęcie: pierwsza wersja C64',wm('autor: Evan-Amos')),(_C+'c/c9/Einschaltmeldung_C64.jpg','Zdjęcie: ekran startowy','C64-Wiki')],
 c64c=[(_Z+'c64c.jpg','Zdjęcie: mój C64C z joystickiem Joycart',MOJE)],
 c64g=[(_Z+'c64g.JPG','Zdjęcie: mój C64G z magnetofonem i grami',MOJE)],
 dcr=[(_Z+'c128_2.jpg','Zdjęcie: mój C128 DCR z klawiaturą',MOJE),(_Z+'c128.jpg','Zdjęcie: C128 DCR, na ekranie menu TeensyROM',MOJE)],
 c64u=[(_Z+'c64ultimate.jpg','Zdjęcie: mój C64 Ultimate',MOJE)],
 thec64=[(_Z+'c64maxi.jpg','Zdjęcie: mój THEC64 Maxi',MOJE)],
 mps803=[(_C+'6/64/Printer-MPS803.jpg','Zdjęcie: MPS 803','C64-Wiki'),(_T('b/be/Commodore_Matrixdrucker_MPS-803.jpg'),'Zdjęcie: MPS 803 w jasnej obudowie',wm('autor: RetroK'))],
 mps1230=[(_C+'6/6d/MPS1230.jpg','Zdjęcie: MPS 1230','C64-Wiki'),(_T('0/00/Commodore_MPS_1230.jpg'),'Zdjęcie: MPS 1230 na biurku',wm('autor: Wojciech Pędzich, CC BY-SA 4.0'))],
 sd2iec=[('https://www.tfw8b.com/wp-content/uploads/2023/11/TFW8b_SD2IEC_IMG_20200427_120055_edit.jpg','Zdjęcie: SD2IEC w obudowie','sklep The Future Was 8 bit'),(_C+'7/71/SD2IEC.jpg','Zdjęcie: sama płytka','C64-Wiki')],
 pi1541=[(_P+'IMG_8063.jpg','Zdjęcie: Pi1541 jak mała stacja dysków','breadbox64.com'),(_P+'IMG_6941.jpg','Zdjęcie: ekranik i przyciski z góry','breadbox64.com')],
 easyflash3=[(_B+'IMG_2963.jpg','Zdjęcie: EasyFlash 3 z bliska','breadbox64.com'),(_B+'IMG_2954.jpg','Zdjęcie: cały kartridż','breadbox64.com')],
 kungfu=[(_K+'KungFuFlash/media/branch/master/pics/cartridge_case2.jpg','Zdjęcie: Kung Fu Flash','strona projektu'),(_K+'KungFuFlash2/media/branch/main/pics/cartridge_case.jpg','Zdjęcie: Kung Fu Flash 2','strona projektu'),(_K+'KungFuFlash2/media/branch/main/pics/launcher.jpg','Zdjęcie: menu z plikami','strona projektu')],
 u2l=[(_Z+'karta-ultimate.jpg','Zdjęcie: moja karta Ultimate',MOJE),KARTY],
 wic64=[(_Z+'karta-wic64.jpg','Zdjęcie: mój WiC64',MOJE),KARTY],
 teensyrom=[(_Z+'karta-teensyrom.jpg','Zdjęcie: mój TeensyROM',MOJE),KARTY,(_Z+'c128.jpg','Zdjęcie: menu TeensyROM na ekranie C128',MOJE)],
 u64=[(_Z+'ultimate64.png','Zdjęcie: mój Ultimate 64 v1.2 w przezroczystej obudowie',MOJE)],
)
wiki='https://www.c64-wiki.com/wiki/'
# plik, rysunek i zdjecia (ta sama nazwa), tytul, krotka nazwa, dane, opis na liscie, akapity, punkty, (adres, napis)
KOMP=[
('c64','Commodore 64: pierwsza wersja','C64','1982, Commodore','od niego wszystko się zaczęło',
 ['Pokazany w styczniu 1982 roku na targach CES w Las Vegas, w sklepach od sierpnia. W USA kosztował 595 dolarów. Od zaokrąglonej, brązowej obudowy wziął przezwisko „chlebak” (po angielsku breadbin).',
  'Miał 64 KB pamięci, kolorową grafikę z duszkami i układ dźwiękowy SID, który potrafił grać na trzy głosy. Sprzedano go od 12,5 do 17 milionów sztuk, zależnie od tego, kto liczy.',
  'Tej wersji nie ma w moim zbiorze. Jest tutaj, bo od niej pochodzą wszystkie następne.'],
 ['procesor 6510, prawie 1 MHz','układ graficzny VIC-II: 16 kolorów, 8 duszków','dźwięk: SID 6581','BASIC V2 zaraz po włączeniu','produkcja, z kolejnymi wersjami, trwała do 1994 roku'],(wiki+'C64','Więcej w C64-Wiki')),
('c64c','Commodore 64C','C64C','1986, Commodore','płaska, jasna obudowa',
 ['Ten sam komputer w nowym ubraniu. Obudowa jest niższa i jasna, podobna do Commodore 128, a w środku zmieniały się kolejne płyty główne.',
  'Programy i gry działają tak samo. Różnicę można za to usłyszeć: późniejsze egzemplarze mają nowszy SID 8580. Inaczej brzmią w nim filtry, a nagrane próbki dźwięku, na przykład mowa, są bardzo ciche.'],
 ['z niektórymi zestawami dawano GEOS, system z oknami i myszą','w 1988 roku doszła pasująca stacja dysków 1541-II','część starych dodatków nie pasuje do niższej obudowy','znaki PETSCII są z przodu klawiszy, a w nowszych egzemplarzach na górze'],(wiki+'C64C','Więcej w C64-Wiki')),
('c64g','Commodore 64G','C64G','około 1988, Commodore','stary kształt, nowe wnętrze',
 ['Commodore wróciło do obudowy pierwszego C64, ale w jasnym kolorze. W środku siedzi nowsza, mała i tańsza w produkcji płyta główna, zwykle taka jak w późnych C64C.',
  'Sprzedawano go głównie w Europie, a na naklejce jest napis „Made in W. Germany”. Źródła podają różne lata premiery, najczęściej 1988.'],
 ['dźwięk: SID 8580','klawisze jasne albo ciemne, zależnie od egzemplarza','często w zestawie z grami, jako tani komputer do zabawy','programy i gry te same co na każdym C64'],('https://www.homecomputermuseum.nl/en/collectie/commodore/commodore-64g/','C64G w muzeum HomeComputerMuseum')),
('dcr','Commodore 128 DCR','C128 DCR','1986-1987, Commodore','trzy komputery w jednej metalowej skrzynce',
 ['Ostatnia odmiana Commodore 128. Ma metalową obudowę, na której można postawić monitor, osobną klawiaturę i wbudowaną stację dysków 1571. Litery CR oznaczają „cost reduced”, czyli tańszą w produkcji.',
  'Najważniejsza różnica jest w środku: układ VDC ma 64 KB własnej pamięci zamiast 16 KB. Korzystają z tego nowe programy, także przeglądarka stron WWW, dla której powstała ta witryna.'],
 ['128 KB pamięci, procesor 8502 do 2 MHz i drugi procesor Z80','trzy tryby pracy: C128, C64 i CP/M','dwa obrazy naraz: 40 kolumn (VIC-II) i 80 kolumn (VDC)','dyskietki 5,25 cala, po 340 KB','fabrycznie bez wentylatora, choć jest na niego miejsce'],(wiki+'C128DCR','Więcej w C64-Wiki'),
 'Na moim kanale jest film „Mój Commodore 128 DCR”: youtube.com/@jerzyjasonek'),
('c64u','Commodore 64 Ultimate','C64 Ultimate','2025, nowe Commodore','nowy C64 w obudowie chlebaka',
 ['Pierwszy komputer firmy Commodore po ponad 30 latach. Kształt jest ten sam co w 1982 roku, a w środku pracuje układ FPGA.',
  'FPGA to układ, któremu można zadać budowę. Tutaj odtwarza on działanie układów z C64, więc to nie jest program udający komputer. Dlatego działają stare kartridże, stacje dysków, drukarki i joysticki.',
  'Płyta pochodzi od Ultimate 64 Elite II, którą zaprojektował Gideon Zweijtzer.'],
 ['obraz przez HDMI (1080p) albo stare złącze wideo','szybkość od 1 do 64 MHz','rozszerzenie pamięci REU do 16 MB','dwie podstawki na prawdziwe układy SID','Wi-Fi, przewodowa sieć, USB i mechaniczna klawiatura'],('https://www.tomshardware.com/video-games/retro-gaming/commodore-64-ultimate-review','Recenzja w Tom\'s Hardware')),
('thec64','THEC64 Maxi','THEC64 Maxi','2019, Retro Games Ltd.','C64 prosto do telewizora',
 ['Wygląda jak C64 i ma prawdziwą klawiaturę, ale w środku jest mały współczesny komputer z emulatorem VICE. Emulator to program, który udaje inny komputer.',
  'To najprostszy sposób na gry z C64: kabel HDMI, joystick i gotowe menu. Własne gry wczytuje się z pamięci USB.'],
 ['64 gry na start','tryb C64, tryb VIC-20 i menu z grami','brak gniazd na kartridże, stację dysków i kasety','starych dodatków do C64 nie da się więc podłączyć','oficjalna nazwa to THEC64, a „Maxi” odróżnia go od wersji Mini'],(wiki+'THEC64','Więcej w C64-Wiki')),
]
DAWNE=[
('mps803','Drukarka Commodore MPS 803','MPS 803','połowa lat 80., Commodore','igłowa, siedem kropek na znak',
 ['Mała drukarka igłowa. Igły uderzają w taśmę z tuszem i składają literę z kropek, w siatce 6 na 7.',
  'Podłącza się ją tym samym kablem co stację dysków i nie trzeba żadnych sterowników. Zna znaki PETSCII, więc wydrukuje listing programu razem z grafiką.'],
 ['do 60 znaków na sekundę, 80 znaków w wierszu','głowica drukuje w obu kierunkach','zwykłe kartki, a papier ciągły po dołożeniu podajnika','mechanizm zrobiła firma Brother'],(wiki+'MPS_803','Więcej w C64-Wiki')),
('mps1230','Drukarka Commodore MPS 1230','MPS 1230','około 1989, Commodore','dziewięć igieł i dwa złącza',
 ['Następczyni prostych drukarek Commodore. Ma dziewięć igieł, więc litery są ładniejsze, a do pism służy tryb NLQ, czyli „prawie jak z maszyny do pisania”.',
  'Oprócz złącza dla C64 i C128 ma też złącze równoległe Centronics. Dzięki temu pracuje również z Amigą i z pecetem.'],
 ['120 znaków na sekundę w trybie szybkim, 24 w trybie NLQ','udaje drukarkę Commodore, Epson FX-80 i IBM','kartki albo papier ciągły'],(wiki+'MPS_1230','Więcej w C64-Wiki')),
]
NOWE=[
('sd2iec','SD2IEC','SD2IEC','od 2008','karta SD zamiast stacji dysków',
 ['Małe urządzenie, które podłącza się kablem do złącza stacji dysków. Pliki i obrazy dyskietek leżą na karcie SD.',
  'Komputer widzi je jako stację, ale to nie jest pełna kopia 1541. Gry z własnym, nietypowym szybkim wczytywaniem mogą nie ruszyć.'],
 ['obrazy D64, D71 i D81 oraz zwykłe pliki PRG','kilka popularnych systemów szybkiego wczytywania, na przykład JiffyDOS','przyciski do zmiany dyskietki w grach z kilku dysków','na C128 działa bez szybkiego trybu burst'],(wiki+'SD2IEC','Więcej w C64-Wiki')),
('pi1541','Pi1541','Pi1541','2018, Stephen White','Raspberry Pi w obudowie małej stacji',
 ['Raspberry Pi, czyli komputer wielkości karty płatniczej, który dokładnie udaje stację dysków 1541. Mój to Raspberry Pi 3B w obudowie wyglądającej jak miniaturowa stacja.',
  'Program odtwarza pracę procesora i układów z prawdziwej stacji, krok po kroku. Dlatego ruszają też gry z nietypowym szybkim wczytywaniem i z zabezpieczeniami, z którymi SD2IEC sobie nie radzi.',
  'Po włączeniu przegląda się listę plików na karcie SD. Dopiero po wybraniu dyskietki urządzenie zaczyna zachowywać się jak 1541.'],
 ['obrazy dyskietek D64, G64, NIB i NBZ, a po dodaniu stacji 1581 także D81','działa z C64, C128, VIC-20, C16 i Plus/4','podłącza się kablem do złącza stacji dysków','potrzebuje pliku z ROM-em stacji 1541','działa na Raspberry Pi 3B, 3B+ i kilku mniejszych, a modele 4 i 5 nie są obsługiwane'],('https://cbm-pi1541.firebaseapp.com/','Strona projektu')),
('easyflash3','EasyFlash 3','EasyFlash 3','Thomas Giesel (skoe)','siedem kartridży w jednym',
 ['Kartridż z pamięcią, do której samemu wgrywa się gry. Z menu wybierasz, który z zapisanych kartridży ma się uruchomić.',
  'Potrafi też podmienić KERNAL, czyli podstawowe programy komputera, na przykład na szybszą wersję. Nie trzeba przy tym niczego lutować.'],
 ['7 miejsc na kartridże EasyFlash','8 miejsc na KERNAL','działa też jako Action Replay i Super Snapshot 5','sprzedawca podaje C64, C64C i SX-64, a C128 nie ma na liście'],('https://store.go4retro.com/easyflash-3/','Opis w sklepie Go4Retro')),
('kungfu','Kung Fu Flash 1 i 2','Kung Fu Flash','od 2019, Kim Jørgensen','gry z karty microSD, dwie wersje',
 ['Kartridż z gniazdem na kartę microSD. Po włączeniu pokazuje listę plików i uruchamia to, co wybierzesz. Projekt jest otwarty, więc każdy może go zbudować sam.',
  '<b>Wersja 1</b> udaje ponad 30 rodzajów kartridży, wczytuje programy PRG i obrazy dyskietek.',
  '<b>Wersja 2</b> ma szybszy procesor i więcej pamięci. Duże gry startują szybciej, a dodatkowo udaje rozszerzenie pamięci REU 1 MB.'],
 ['pliki CRT, PRG, T64, D64, D71 i D81','działają z C64 i C128','dyskietki nie są udawane w całości, więc część gier z szybkim wczytywaniem nie ruszy','w wersji 2 zapisane wyniki z gier EasyFlash trzeba zachować przyciskiem'],(_K+'KungFuFlash2','Strona projektu Kung Fu Flash 2'),
 'Na moim kanale jest film „Kung Fu Flash 2 we współpracy z C128”: youtube.com/@jerzyjasonek'),
('u2l','Ultimate II+L','Ultimate II+L','2022, Gideon Zweijtzer','stacja, kartridże, pamięć i sieć w jednym',
 ['Najbardziej rozbudowana karta w tym dziale. W układzie FPGA odtwarza prawdziwą stację 1541, więc działają też gry z nietypowym wczytywaniem.',
  'Ma gniazdo sieciowe i umie łączyć się z internetem. Przez nią też da się otworzyć tę witrynę na prawdziwym Commodore 128.'],
 ['dwie stacje dysków naraz: 1541, 1571 albo 1581','kartridże z plików CRT','rozszerzenie pamięci REU do 16 MB','trzy gniazda USB, sieć przewodowa, a Wi-Fi z małym modułem','litera L oznacza wersję z układem FPGA firmy Lattice'],('https://ultimate64.com/U2PLTR','Strona producenta'),
 'Więcej o kartach z internetem: <a href="http://jasonek.pl/c128net/carty.html">Trzy carty, trzy drogi</a> na C128 NET.'),
('wic64','WiC64','WiC64','WiC64 Team, projekt otwarty','Wi-Fi dla C64 i C128',
 ['Moduł Wi-Fi, który wkłada się do user portu, a nie do gniazda kartridży. W środku pracuje układ ESP32, a mały ekran pokazuje adres IP i nazwę sieci.',
  'Zwykły modem wysyła dane bit po bicie. WiC64 wysyła od razu cały bajt, przez osiem linii, więc działa dużo szybciej.'],
 ['programy uruchamiane prosto z internetu','portal WiC64 z czatem, wiadomościami i grami dla wielu osób','radio z muzyką SID i telegazeta, także polska','otwiera adresy https','tylko Wi-Fi 2,4 GHz','nie udaje stacji dysków ani kartridży'],('https://wic64.net/','Strona projektu'),
 'Więcej na C128 NET: <a href="http://jasonek.pl/c128net/wic64.html">WiC64</a>. Przez ten moduł też działa przeglądarka C128.'),
('teensyrom','TeensyROM','TeensyROM','Travis Smith, projekt otwarty','programy, muzyka i sieć z płytki Teensy',
 ['Kartridż do C64 i C128 na bazie płytki Teensy 4.1. Jej procesor ma 816 MHz, czyli kilkaset razy więcej niż Commodore.',
  'Programy z karty SD albo pendrive\'a wczytuje w mgnieniu oka. Ma też własną przeglądarkę stron i to ona była wzorem dla przeglądarki C128.'],
 ['pliki PRG, CRT i SID, obrazki Koala, teksty i grafika PETSCII','przewodowa sieć i modem do łączenia się z BBS-ami','klawiatura MIDI na USB gra na układzie SID','programy C128 same włączają tryb 128','to nie stacja dysków: gry z kilku plików na D64 nie ruszą'],('https://github.com/SensoriumEmbedded/TeensyROM','Strona projektu'),
 'Więcej na C128 NET: <a href="http://jasonek.pl/c128net/teensyrom.html">TeensyROM</a>'),
('u64','Ultimate 64 v1.2','Ultimate 64','miałem od 2019, już sprzedany','płyta C64 zbudowana od nowa',
 ['Płyta główna w układzie FPGA, którą wkłada się do obudowy C64. Zaprojektował ją Gideon Zweijtzer, a wszystko, co umie karta Ultimate II+, jest wbudowane.',
  'Moja miała numer wersji 1.2. To starsza siostra płyty Elite II, która pracuje w C64 Ultimate.',
  'Nagrałem wiele odcinków o komputerze zbudowanym na tej płycie, a ostatnim z nich był film „Czy mój Ultimate64 niedomaga i trzeba kupić C64 Ultimate?”. Pokazuję w nim, co potrafi, czym różni się od wersji Elite i co mi na niej nie działa.'],
 ['obraz przez HDMI albo stare złącze wideo','szybkość do 48 MHz, a w C64 Ultimate do 64 MHz','podstawki na dwa układy SID','adres: youtube.com/watch?v=wecaxPdf0fo'],('https://ultimate64.com/Ultimate-64-Elite','Wersja Elite na stronie producenta')),
]
JEZYK='po angielsku'
def dzial(l,skad):
    for i,g in enumerate(l):
        p,t,kr,dane,_,ak,pk,adr=g[:8]
        o='<h1>%s</h1>\n%s%s%s<br>\n'%(t,CY,dane,BI)+''.join('<p>%s</p>\n'%a for a in ak)+'<ul>\n'+''.join('<li>%s</li>\n'%a for a in pk)+'</ul>\n'
        if len(g)>8: o+='<p>%s</p>\n'%g[8]
        o+=''.join('<p><a href="%s">%s</a><br>%s%s%s</p>\n'%(a,n,SZ,z,BI) for a,n,z in ZDJECIA[p])+'<p><a href="%s">%s</a> (%s)</p>'%(adr+(JEZYK,))
        s=lambda j:(l[j][0]+'.html',l[j][2])
        strona(p+'.html',t,o,p,s(i-1) if i else None,s(i+1) if i+1<len(l) else None)
dzial(KOMP,'komputery'); dzial(DAWNE+NOWE,'akcesoria')
def lista(l): return '<ul>\n'+''.join('<li><a href="%s.html">%s</a><br>%s%s%s</li>\n'%(g[0],g[1],SZ,g[4],BI) for g in l)+'</ul>\n'
strona('komputery.html','Moje komputery Commodore','<h1>Komputery</h1>\n<h2>Od czego się zaczęło</h2>\n'+lista(KOMP[:1])+'<h2>Z epoki</h2>\n'+lista(KOMP[1:4])+'<h2>Współczesne</h2>\n'+lista(KOMP[4:])+'<p>Jeden komputer odszedł do nowego właściciela: <a href="u64.html">Ultimate 64 v1.2</a>.</p>','komputery')
strona('akcesoria.html','Akcesoria do Commodore','<h1>Akcesoria</h1>\n<h2>Z epoki</h2>\n'+lista(DAWNE)+'<h2>Współczesne</h2>\n'+lista(NOWE[:-1])+'<h2>Sprzedane</h2>\n'+lista(NOWE[-1:]),'akcesoria')
strona('index.html','Moje Commodore','<h1>Moje Commodore</h1>\n<p>Komputery i dodatki z mojej kolekcji: od C64 z lat 80. po sprzęt, który powstał niedawno. Każda strona ma rysunek w znakach PETSCII i odsyłacze do zdjęć. Zdjęcie otwiera się na całym ekranie, dowolny klawisz wraca do strony.</p>\n<ul>\n<li><a href="komputery.html">Komputery</a><br>'+SZ+'C64C, C64G, C128 DCR, C64 Ultimate i THEC64 Maxi'+BI+'</li>\n<li><a href="akcesoria.html">Akcesoria</a><br>'+SZ+'drukarki, SD2IEC, Pi1541, EasyFlash 3, Kung Fu Flash, Ultimate II+L, WiC64, TeensyROM'+BI+'</li>\n</ul>\n<p>Zdjęcia z podpisem „zdjęcie własne” pokazują mój sprzęt. Pozostałe pochodzą z sieci i pokazują takie same modele.</p>\n<p>Zobacz też: <a href="http://jasonek.pl/c128net/">C128 NET</a> &nbsp;<a href="http://jasonek.pl/gry/">Gry na C64 i C128</a></p>','glowna')
