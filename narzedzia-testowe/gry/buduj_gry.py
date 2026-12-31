# Buduje witryne gry/ (strony i grafiki PETSCII). Uzycie: python3 buduj_gry.py folder_wyjsciowy
import sys,os
from pet import html
import sceny1,sceny2,sceny3
SC={**sceny1.SC,**sceny2.SC,**sceny3.SC}
W=sys.argv[1]; os.makedirs(W,exist_ok=True)
k=lambda c:'<petscii%'+c+'>'
CY,BI,ZO,ZI,SZ,RO=map(k,('9f','05','9e','99','9b','9c'))
PASEK='<petscii%8e'+''.join('%'+c+'%a2'*8 for c in('96','9e','99','9f','9c'))+'%0d%0e%05>'
def strona(plik,tytul,tresc,rys=None,lewo=None,prawo=None,menu=True):
    m=[('index.html','Start'),('c64.html','Gry na C64'),('c128.html','Gry na C128'),('ulubione.html','Ulubione')]
    m=' &nbsp;'.join('<a href="%s">%s</a>'%a for a in m if a[0]!=plik)
    d=[]
    if lewo: d.append('<a href="%s">&lt; %s</a>'%lewo)
    if prawo: d.append('<a href="%s">%s &gt;</a>'%prawo)
    t='<!doctype html>\n<html>\n<head>\n<meta charset="utf-8">\n<title>%s</title>\n</head>\n<body>\n'%tytul
    if plik!='index.html': t+=m+'<br>\n'
    if rys: t+=html(SC[rys]().pola())+'\n'
    t+=PASEK+'\n'+tresc+'\n'+PASEK+'\n'
    if d: t+=' &nbsp;'.join(d)+'<br>\n'
    if plik!='index.html': t+=m+'\n'
    open(W+'/'+plik,'w',encoding='utf-8',newline='\n').write(t+'</body>\n</html>\n')
wiki='https://www.c64-wiki.com/wiki/'
# plik, rysunek, tytul, dane, opis na liscie, akapity, punkty, (adres, napis)
C64=[
('pirates','pirates','Pirates!','1987, MicroProse. Autor: Sid Meier','kapitan na Karaibach',
 ['Jesteś kapitanem na Karaibach między rokiem 1560 a 1700. Napadasz na statki i miasta, handlujesz i służysz jednemu z czterech państw albo wszystkim po trochu.','Nie ma jednej drogi do wygranej. Sam decydujesz, kiedy zakończyć karierę, a gra ocenia, czego się dorobiłeś.'],
 ['bitwy morskie, pojedynki na szpady i walki na lądzie','tytuły szlacheckie, aż do księcia','poszukiwanie porwanej rodziny i skarbów z kawałków mapy'],wiki+'Pirates!'),
('zak','zak','Zak McKracken and the Alien Mindbenders','1988, Lucasfilm Games. Autorzy: David Fox, Matthew Kane, Ron Gilbert','dziennikarz kontra kosmici',
 ['Kosmici zbudowali maszynę, która ogłupia ludzi. Dziennikarz Zak i trójka jego znajomych próbują ją powstrzymać.','To przygodówka obsługiwana kursorem: wybierasz czasownik, a potem przedmiot na ekranie.'],
 ['podróże między innymi do Egiptu, Meksyku i na Marsa','czworo bohaterów, między którymi się przełączasz','ten sam system SCUMM co w Maniac Mansion'],wiki+'Zak_McKracken_and_the_Alien_Mindbenders'),
('maniac','maniac','Maniac Mansion','1987, Lucasfilm Games. Autorzy: Ron Gilbert, Gary Winnick','nocna wyprawa do domu szaleńca',
 ['Doktor Fred porwał Sandy. Jej chłopak Dave wchodzi do domu doktora razem z dwójką przyjaciół, których wybierasz z grupy.','Każdy umie coś innego, więc inna drużyna oznacza inne zagadki i inne zakończenie.'],
 ['kilka różnych rozwiązań tej samej historii','pierwsza gra na systemie SCUMM','muzyka: Chris Grigg'],wiki+'Maniac_Mansion'),
('ik','ik','IK+ (International Karate +)','1987, System 3. Autor: Archer Maclean','karate dla trzech zawodników naraz',
 ['Na macie walczą trzy osoby jednocześnie. Kto pierwszy zdobędzie sześć punktów, wygrywa rundę, a najsłabszy odpada.','Możesz grać sam przeciw dwóm przeciwnikom komputera albo z drugą osobą.'],
 ['co dwie rundy etap premiowy: odbijanie piłek tarczą','muzyka: Rob Hubbard','następca International Karate, z nowymi ciosami'],wiki+'IK%2B'),
('ninja2','ninja','Last Ninja 2','1988, System 3. Kod: John Twiddy, grafika: Hugh Riley','ninja w Nowym Jorku',
 ['Ninja Armakuni trafia do współczesnego Nowego Jorku, śladem swojego wroga Kunitokiego.','Świat oglądasz w rzucie ukośnym. Oprócz walki trzeba szukać przedmiotów i domyślać się, do czego służą.'],
 ['Central Park, ulice, kanały i laboratorium','muzyka: Matt Gray','sporo zagadek jak na grę o walce'],wiki+'Last_Ninja_2'),
('turrican2','turrican','Turrican II','1991, Rainbow Arts. Autor: Manfred Trenz z zespołem','wielkie poziomy i dużo strzelania',
 ['Biegasz i strzelasz na rozległych poziomach, pełnych ukrytych przejść i premii.','Część etapów to klasyczna kosmiczna strzelanina z lotem w bok.'],
 ['11 poziomów w 5 światach','trzy bronie: rozproszona, laser i odbijająca się','muzyka: Markus Siebold i Stefan Hartwig'],wiki+'Turrican_II'),
('bubble','bubble','Bubble Bobble','1987, Firebird. Kod wersji na C64: Stephen Ruddy','bańki dla dwojga',
 ['Dwa małe smoki łapią potwory w bańki. Przebita bańka zamienia potwora w premię.','Najlepiej grać we dwoje naraz. Zbyt długie ociąganie się przywołuje przeciwnika, którego nie da się pokonać.'],
 ['100 jaskiń, każda na jednym ekranie','jeden albo dwóch graczy jednocześnie','muzyka: Peter Clarke'],wiki+'Bubble_Bobble'),
('elite','elite','Elite','1985 na C64, Firebird. Autorzy: David Braben, Ian Bell','handel i walka w kosmosie',
 ['Latasz statkiem w grafice 3D, handlujesz między układami gwiezdnymi i bronisz się przed piratami. Możesz też zostać piratem.','Gra nie ma końca ani limitu czasu. Celem jest coraz lepszy statek i coraz wyższa ranga.'],
 ['osiem galaktyk','handel, łowienie nagród, kopanie asteroid','istnieje nieoficjalna przeróbka, która korzysta z 2 MHz w C128'],wiki+'Elite'),
('mission','mission','Impossible Mission','1984, Epyx. Autor: Dennis Caswell','agent w podziemnej bazie',
 ['Agent przeszukuje meble w pokojach pilnowanych przez roboty i zbiera 36 kawałków układanki. Z nich składa hasło do laboratorium.','Masz sześć godzin czasu gry, a każda śmierć zabiera dziesięć minut.'],
 ['mowa z głośnika już w 1984 roku','roboty wyłącza się hasłami z terminali','płynna animacja biegu i salta'],wiki+'Impossible_Mission'),
('giana','giana','The Great Giana Sisters','1987, Rainbow Arts. Kod: Armin Gessert, grafika: Manfred Trenz','platformówka wycofana ze sklepów',
 ['Giana biega, skacze i zbiera kryształy w krainie snu. Gra była tak podobna do Super Mario Bros., że po sprzeciwie Nintendo zniknęła ze sprzedaży.','Dzięki temu stała się jedną z najbardziej znanych platformówek na C64.'],
 ['33 poziomy','muzyka: Chris Hülsbeck','planowana druga część wyszła jako Hard\'n\'Heavy'],wiki+'The_Great_Giana_Sisters'),
]
C128=[
('robots','robots','Attack of the PETSCII Robots','2021, 8-Bit Productions. Autor: David Murray (The 8-Bit Guy)','C128, 40 kolumn i mapa na 80',
 ['Chodzisz po bazie widzianej z góry, przeszukujesz skrzynie, zbierasz broń i niszczysz roboty. Trzeba oszczędzać amunicję i myśleć, a nie tylko strzelać.','Gra zaczęła się na PET, VIC-20 i C64. Wersja na C128 ma kolorową grafikę bitmapową, a na monitorze 80 kolumn pokazuje na żywo mapę.'],
 ['14 map i trzy poziomy trudności','klawiatura albo pad SNES (przez przejściówkę)','obrazy D64, D71 i D81; wersja do pobrania kosztowała 10 dolarów'],'https://www.the8bitguy.com/product/petscii-robots-for-commodore-128/','Strona gry'),
('amaurote','amaurote','Amaurote Isometric 128','2022, grupa Elysium. Kod: Brush i YTM','C128, wersje na 40 i 80 kolumn',
 ['Miasto opanowały wielkie owady. Jeździsz po dzielnicach pojazdem na nogach i je oczyszczasz.','To nowa wersja gry z 1987 roku, w rzucie ukośnym. Na C128 są dwa osobne obrazy dyskietek: dla układu VIC (40 kolumn) i VDC (80 kolumn).'],
 ['wersja 80-kolumnowa działa z szybkością 2 MHz','wstęp w dużej rozdzielczości wymaga 64 KB pamięci VDC, czyli np. C128 DCR','gra jest darmowa'],'https://elysium64.itch.io/amaurote','Strona gry'),
('alien8','alien8','Alien 8','2020, przeróbka fanów. Oryginał: Ultimate Play the Game, 1985','C128, wersje na 40 i 80 kolumn',
 ['Robot na pokładzie statku kosmicznego chodzi po pokojach w rzucie ukośnym, przestawia klocki i rozwiązuje zagadki.','Gry nie było na C64 w latach 80. Fani przenieśli ją dopiero teraz, także na C128 i Plus/4.'],
 ['osobne wersje dla VIC-II i VDC','wersja 1.20 z poprawkami wyszła w czerwcu 2020','muzyka: Saul Cross'],'https://www.indieretronews.com/2020/06/alien-8-ultimate-play-game-classic-on.html','Artykuł o grze'),
('crawl','crawl','Crawl 128','2025, Goodwell','C128, monitor 80 kolumn',
 ['Labirynt widziany oczami bohatera. Zbierz wszystkie klejnoty, zanim dopadną cię duchy.','Gra powstała na konkurs Dungeon Crawler Game Jam 2025 i dalej jest rozwijana.'],
 ['działa w trybie C128 na układzie VDC','chodzenie: W A S D, krok w bok: Q i E','atak: F, mapa: M'],'https://goodwell.itch.io/crawl128','Strona gry'),
('flappy80','flappy','Flappy80','2026, Lukasz Dziwosz','C128, monitor 80 kolumn',
 ['Ptak leci między przeszkodami, a ty tylko machasz skrzydłami. Prosta zasada, trudna gra.','Wszystko jest narysowane znakami na ekranie 80x25. Co dziesięć punktów gra przyspiesza.'],
 ['spacja albo joystick w porcie 2','wymaga 64 KB pamięci VDC, czyli np. C128 DCR','kod źródłowy i gotowy program są na GitHubie'],'https://github.com/LukaszDziwosz/Flappy80','Kod i program'),
('boulders','boulders','Busted Boulders','2026, Richard Goedeken','C128, 80 kolumn, typu Arkanoid',
 ['Odbijasz piłkę paletką i rozbijasz nią kolorowe cegiełki, jak w Arkanoidzie.','Gra używa układu VDC w trybie 640x480 i 16 kolorach. To rozdzielczość znana z kart VGA w pecetach. Wczesną wersję autor pokazał na zlocie CLASS 2026, a gotowa wyszła w grudniu 2026.'],
 ['26 poziomów, trzy stopnie trudności, siedem premii','sterowanie paddle albo myszą 1351','64 KB pamięci VDC przydaje się, ale wystarczy 16 KB','nie działa w emulatorach VICE i MAME','gra jest płatna'],'https://sirrichard42.itch.io/busted-boulders','Strona gry'),
('mappy','mappy','Mappy','2026, Carlo Gerla','C128, ekran 40 kolumn',
 ['Dom pełen kotów-złodziei widać w przekroju. Skaczesz po trampolinach między piętrami, odzyskujesz skradzione rzeczy i uderzasz koty drzwiami.','To przeniesiony na C128 klasyk z automatów.'],
 ['16 domów, a potem kolejne, coraz szybsze rundy','płynne przewijanie, PAL i NTSC','joystick w porcie 2 albo klawiatura'],'https://charger0277.itch.io/mappy-c128','Strona gry'),
]
OBA=('eob','eob','Eye of the Beholder','2022, zespół Andreasa Larssona (JackAsser)','C64, na C128 dodatkowa mapa',
 ['Przeniesienie znanej gry RPG z pecetów. Drużyna schodzi w podziemia, walczy i szuka drogi.','To jedna gra na oba komputery, a nie osobny tytuł dla C128. Na C128 daje jednak dwa dodatki, dlatego jest na tej liście.'],
 ['na C128 szybkość 2 MHz, włączana klawiszem F3','na C128 mapa na żywo na drugim monitorze','obsługa myszy 1351'],'https://csdb.dk/release/?id=226060','Strona gry w CSDb')
ULUB=[
('flimbo','flimbo',"Flimbo's Quest",'1990, System 3. Autorzy: Laurens van der Donk, Dave Hogendorf, Patrick Witteman','kolorowa platformówka',
 ['Flimbo rusza na ratunek ukochanej, którą porwał szalony naukowiec Franz Dandruff.','Z pokonanych przeciwników wypadają zwoje. Zanosisz je czarodziejowi, a on składa z nich zaklęcie, które otwiera drogę dalej.'],
 ['siedem krain, od łąki po laboratorium','muzyka: Reyn Ouwehand i Johannes Bjerregård','gra była na kartridżu dołączanym do konsoli C64 GS'],"https://c64-wiki.com/wiki/Flimbo's_Quest"),
('lemmings','lemmings','Lemmings','1994 na C64, Psygnosis. Muzyka: Jeroen Tel','prowadź tłum do wyjścia; jest też nowa wersja Reloaded',
 ['Małe stworki idą przed siebie i zawracają dopiero na przeszkodzie. Przydzielasz im zadania, na przykład kopanie albo budowę mostu, żeby jak najwięcej doszło do wyjścia.','W wersji na C64 jest osiem umiejętności i cztery stopnie trudności, a do gotowego poziomu wraca się hasłem.',
  '<b>Lemmings Reloaded</b> to darmowa wersja fanów dla C64, bliższa oryginałowi z Amigi. Wyszła w sierpniu 2026, a w grudniu dostała rozszerzenie Plus. Zrobił ją zespół Lunatic Lab.'],
 ['Reloaded Plus: 127 poziomów, w tym 4 świąteczne','35 utworów na układ SID','plik kartridża EasyFlash albo GMod2, tylko PAL','najlepiej grać myszą 1351'],'https://lunaticlab.itch.io/lemmings-reloaded','Strona Lemmings Reloaded'),
('boulderdash','boulderdash','Boulder Dash','1984, First Star Software. Autor: Peter Liepa','diamenty i spadające głazy',
 ['Kopiesz tunele, zbierasz diamenty i pilnujesz, żeby nie spadł na ciebie głaz. Gdy masz ich dość, otwiera się wyjście.','Głazy są też bronią: spuszczone na motyla zamieniają go w diamenty.'],
 ['16 jaskiń i pięć stopni trudności','co cztery jaskinie krótka łamigłówka','jeden gracz albo dwóch na zmianę'],wiki+'Boulder_Dash'),
('winter','winter','Winter Games','1985, Epyx','zimowe zawody dla paczki znajomych',
 ['Siedem konkurencji zimowych: skoki narciarskie, biathlon, bobsleje, jazda szybka, dwie konkurencje jazdy figurowej i akrobacje na nartach.','W jednych liczy się szybkie ruszanie joystickiem, w innych spokój i wyczucie chwili.'],
 ['do ośmiu graczy na zmianę','w niektórych konkurencjach dwóch graczy naraz'],wiki+'Winter_Games'),
('stuntcar','stuntcar','Stunt Car Racer','1989, MicroStyle. Autor: Geoff Crammond','wyścigi na torze bez barierek',
 ['Jedziesz po torze zawieszonym wysoko nad ziemią, pełnym skoczni i stromych zjazdów. Barierek nie ma, więc łatwo spaść.','Grafika 3D z wypełnionych płaszczyzn i zachowanie zawieszenia robiły na C64 duże wrażenie.'],
 ['osiem torów w czterech ligach','twarde lądowania uszkadzają samochód','w mistrzostwach do ośmiu graczy na zmianę'],'https://c64-wiki.com/wiki/Stunt_Car_Racer'),
('agentusa','agentusa','Agent USA','1984, Scholastic. Autor: Leonard Bertoni','pociągiem przez całe Stany',
 ['Po Stanach Zjednoczonych rozchodzi się tajemnicza zaraza. Agent jeździ pociągami od miasta do miasta i szuka jej źródła.','To gra zręcznościowa, która przy okazji uczy geografii i czytania rozkładu jazdy.'],
 ['kryształy leczą zarażonych, a zasadzone na ziemi się mnożą','do zwycięstwa potrzeba ich około stu','informacje dostaje się w stolicach stanów'],wiki+'Agent_USA'),
('pitstop','pitstop','Pitstop','1983, Epyx. Autorzy: Jamie Faye Fenton, Randy Glover','wyścigi z wymianą opon',
 ['Wyścigi, w których liczy się też postój. Opony się zużywają, paliwo ubywa, a w boksie sam kierujesz mechanikami.','Gra jest dla jednej osoby albo dla czterech, które jadą po kolei. Można wybrać jeden tor, trzy losowe albo wszystkie sześć.'],
 ['sześć torów, między innymi Monako i Le Mans','kolor opony pokazuje zużycie, a zdarta może pęknąć','kto przeleje paliwo, tankuje od nowa'],wiki+'Pitstop'),
('rick','rick','Rick Dangerous','1989, Firebird. Studio: Core Design','poszukiwacz przygód i mnóstwo pułapek',
 ['Rick zwiedza starożytne budowle pełne pułapek. Większości nie widać, dopóki się nie włączą, więc drogę trzeba zapamiętać.','Gra jest trudna, ale uczciwa pod jednym względem: pułapki są zawsze w tych samych miejscach.'],
 ['cztery poziomy i 80 komnat','pistolet, dynamit i kij','muzyka: Dave Pridmore'],'https://c64-wiki.com/wiki/Rick_Dangerous'),
('oneonone','oneonone','One on One','1984 na C64, Electronic Arts. Autor: Eric Hammond','koszykówka jeden na jednego',
 ['Pojedynek dwóch gwiazd koszykówki: Juliusa Ervinga (Dr. J) i Larry\'ego Birda. Erving jest szybszy i wyżej skacze, Bird lepiej rzuca z daleka.','Trzeba pilnować zmęczenia, bo zawodnik bez sił zwalnia.'],
 ['cztery stopnie trudności','gra na czas albo do ustalonej liczby punktów','jeden albo dwóch graczy'],wiki+'One_on_One:_Julius_Erving_and_Larry_Bird'),
('sonic','sonic','Sonic the Hedgehog na C64','2021, przeróbka fanów. Kod: Mr. SID','znany z konsol SEGA, wymaga REU',
 ['Fani przenieśli na C64 szybką platformówkę z konsol SEGA.','Żeby ekran przesuwał się tak szybko, gra korzysta z rozszerzenia pamięci REU. Kartę REU umie udawać na przykład Ultimate II+.'],
 ['potrzebne REU, co najmniej 256 KB','działa na C64 i C128','wersja 1.2 poprawiła błędy'],'https://indieretronews.com/2021/12/sonic-hedgehog-c64c128-is-due-for.html','Artykuł o grze'),
('mario','mario','Super Mario Bros. na C64','2019, przeróbka fana. Autor: ZeroPaige','siedem lat pracy, kilka dni w sieci',
 ['Przeniesienie gry z konsoli NES z 1985 roku, bardzo wierne oryginałowi. Autor pracował nad nim siedem lat i pokazał je w kwietniu 2019.','Po kilku dniach pliki znikały ze stron, a Nintendo wysłało żądania usunięcia. Dlatego jest tu tylko artykuł, bez odsyłacza do gry.'],
 ['wykrywa niektóre przyspieszacze','obsługuje dwa układy SID'],'https://torrentfreak.com/nintendo-targets-amazing-c64-port-of-super-mario-bros-after-7-years-development-190423/','Artykuł o grze'),
]
# zrzuty ekranu: tylko odsylacze do stron zrodlowych, plikow nie kopiujemy (plik: [(adres, zrodlo, napis)])
_W,_L,_T='https://www.c64-wiki.com/images/','https://images.launchbox-app.com/','https://img.itch.zone/'
def _z(baza,zrodlo,**k): return {p:[(baza+a,zrodlo,'Zrzut ekranu z gry')] for p,a in k.items()}
ZRZUTY={**_z(_W,'C64-Wiki',
  maniac='2/23/ManiacMansion_Animation2.gif',
  ik='b/bf/IK%2B_Animation1.gif',ninja2='c/c8/LastNinja2StartLevel1.png',turrican2='1/19/Turrican2_Animation1.gif',
  elite='f/f1/Elite_Andocken1.gif',
  lemmings='a/a1/Lemmings-screenshot1.gif',
  boulderdash='2/25/Boulderdash_Animation.gif',stuntcar='f/f5/StuntCarRacer_Rennanimation.gif',
  rick='7/78/RickDangerous_Animation1.gif',oneonone='a/ad/One_game.png'),
 **_z(_L,'LaunchBox Games Database',
  robots='c1c7ea2d-7b0f-45e4-8c0f-58b244bc228b.png',
  alien8='dccc7de9-1eb1-41f4-81c2-b3e486aca93c.png',
  ),
 **_z('https://pdroms.de/wp-content/uploads/2026/','PDRoms',
  flappy80='10/Flappy80-Lukasz-Dziwosz-Commodore-128.png',mappy='11/Mappy-Carlo-Gerla-Commodore-128.png'),
 **_z(_T,'strona gry na itch.io',crawl='aW1hZ2UvMzQ2OTc3MC8yMDgxNzA4OC5wbmc=/original/NnKDS2.png')}
# nieruchome zrzuty 320x200: animacje GIF maja czesto okrojona palete i na C128 wychodza szaro
ZRZUTY.update(_z('https://c64.krissz.hu/images/','c64.krissz.hu',giana='giana-sisters.png',flimbo='flimbo-s-quest.png',mario='super-mario-bros.png',
  eob='eye-of-the-beholder.png',winter='winter-games.png',agentusa='agent-usa.png',pirates='pirates.png',bubble='bubble-bobble.png',
  mission='impossible-mission.png',zak='zak-mckracken-and-the-alien-mindbenders.png'))
ZRZUTY.update(_z(_T,'strona gry na itch.io',amaurote='aW1hZ2UvMTQxMDI1NS84MzM5NzUyLnBuZw==/original/cTaFB4.png'))
ZRZUTY.update(_z('https://media.invisioncic.com/r322239/monthly_2021_12/','forum AtariAge',sonic='sonic_2.png.7b3978cc53277ffc776d4b418fb70d11.png'))
ZRZUTY.update(_z(_T,'strona gry na itch.io',boulders='aW1hZ2UvNTY4OTQ0OS8zNDQ1OTA0Ny5wbmc=/original/NNLzMS.png'))
ZRZUTY['pitstop']=[(_W+'3/3c/Pitstop_Animation.gif','C64-Wiki','Zrzut z wyścigu'),(_W+'4/4d/Pitstop14.png','C64-Wiki','Zrzut z boksu')]
ZRZUTY['flimbo'].append((_W+'0/05/FlimbosQuestShop.png','C64-Wiki','Zrzut ze sklepu'))
ZRZUTY['lemmings'].append(('https://c64.krissz.hu/images/lemmings-reloaded-plus.png','c64.krissz.hu','Zrzut z Lemmings Reloaded'))
def zrzuty(p): return ''.join('<p><a href="%s">%s</a> (%s)</p>\n'%(a,n,z) for a,z,n in ZRZUTY.get(p,[]))
def gry(lista,skad):
    for i,g in enumerate(lista):
        p,r,t,dane,kr,ak,pk,adr=g[:8]; nap=g[8] if len(g)>8 else 'Więcej w C64-Wiki'
        o='<h1>%s</h1>\n%s%s%s<br>\n'%(t,CY,dane,BI)
        if skad=='c128': o+='%s%s%s<br>\n'%(ZI,kr,BI)
        o+=''.join('<p>%s</p>\n'%a for a in ak)+'<ul>\n'+''.join('<li>%s</li>\n'%a for a in pk)+'</ul>\n'+zrzuty(p)+'<p><a href="%s">%s</a> (po angielsku)</p>'%(adr,nap)
        s=lambda j:(lista[j][0]+'.html',lista[j][2].split(' (')[0].split(' and ')[0].split(' na C64')[0])
        strona(p+'.html',t,o,r,s(i-1) if i else None,s(i+1) if i+1<len(lista) else None)
gry(C64,'c64'); gry(ULUB,'ulubione'); gry(C128+[OBA],'c128')
def lista(l): return '<ul>\n'+''.join('<li><a href="%s.html">%s</a><br>%s%s, %s%s</li>\n'%(g[0],g[2],SZ,g[3][:4],g[4],BI) for g in l)+'</ul>\n'
strona('c64.html','Najlepsze gry na C64','<h1>Najlepsze gry na C64</h1>\n<p>Dziesięć tytułów z czołówek dwóch list, na których głosują gracze: C64-Wiki i Lemon64. Kolejność nie jest rankingiem.</p>\n'+lista(C64)+'<p>Pełna lista: <a href="https://c64-wiki.com/wiki/C64-Wiki:TOP100">100 najlepszych gier według C64-Wiki</a></p>','c64')
strona('c128.html','Nowe gry na C128','<h1>Nowe gry na C128</h1>\n<p>Commodore 128 ma dwa układy graficzne. VIC-II daje 40 kolumn, a VDC daje 80 na osobnym monitorze. W latach 80. mało która gra z tego korzystała. Nowe gry nadrabiają zaległości.</p>\n'
 '<h2>W stylu PETSCII Robots</h2>\n<p>Chodzenie po mapie, szukanie i walka.</p>\n'+lista(C128[:4])+'<h2>Zręcznościowe</h2>\n'+lista(C128[4:])+'<h2>Na C64, ale z dodatkami dla C128</h2>\n'+lista([OBA]),'c128')
GIANA=next(g for g in C64 if g[0]=='giana')
strona('ulubione.html','Moje ulubione gry','<h1>Moje ulubione gry</h1>\n<p>Gry na C64, do których chętnie wracam.</p>\n'+lista(ULUB[:9]+[GIANA])+'<h2>Współczesne przeróbki z konsol</h2>\n<p>Zrobili je fani, wiele lat po oryginałach.</p>\n'+lista(ULUB[9:]),'ulubione')
strona('index.html','Gry na C64 i C128','<h1>Gry na C64 i C128</h1>\n<p>Klasyka z lat 80. i 90. oraz nowe gry, które powstały dla Commodore 128. Każda ma własny rysunek w znakach PETSCII, a także odsyłacz do zrzutu ekranu. Zrzut otwiera się na całym ekranie, dowolny klawisz wraca do strony.</p>\n<ul>\n<li><a href="c64.html">Najlepsze gry na C64</a><br>'+SZ+'dziesięć klasyków'+BI+'</li>\n<li><a href="c128.html">Nowe gry na C128</a><br>'+SZ+'Attack of the PETSCII Robots i inne'+BI+'</li>\n<li><a href="ulubione.html">Moje ulubione gry</a><br>'+SZ+'od Boulder Dash do Lemmings Reloaded'+BI+'</li>\n</ul>\n<p>Rysunki to ilustracje zrobione dla tej strony, a nie zrzuty z gier.</p>\n<p>Zobacz też: <a href="http://jasonek.pl/c128net/">C128 NET</a></p>','glowna')
