# Instrukcja HTML dla przegladarki C128: strona/html*.html. Uruchamiac w glownym folderze projektu.
# Przyklady (pr) sa pisane raz: ten sam kod trafia do ramki "Kod" i na strone jako wynik.
import html
E = html.escape
R = [('html.html', 'Spis treści'), ('html-start.html', 'Pierwsza strona'), ('html-tekst.html', 'Tekst'),
     ('html-listy.html', 'Listy i tabele'), ('html-linki.html', 'Odsyłacze i obrazki'), ('html-kolory.html', 'Kolory'),
     ('html-petscii.html', 'Znaki PETSCII'), ('html-sciaga.html', 'Ściąga: wszystkie znaczniki'), ('html-cwiczenia.html', 'Ćwiczenia')]

def kod(t):
    t = t.strip('\n')
    for w in t.split('\n'):
        assert len(w) <= 79, w
    return '<pre><font color="lime">' + html.escape(t, quote=False) + '</font></pre>\n'

def pr(t, wynik=True):
    return kod(t) + ('<p><font color="silver">Wynik:</font></p>\n' + t.strip('\n') + '\n' if wynik else '')

def strona(plik, tresc):
    i = [p for p, _ in R].index(plik)
    n = ['<a href="index.html">Strona główna</a>'] + ([] if i == 0 else ['<a href="html.html">Spis treści</a>'])
    if i > 1:
        n.append(f'<a href="{R[i-1][0]}">&lt; Wstecz</a>')
    if 0 < i < len(R) - 1:
        n.append(f'<a href="{R[i+1][0]}">{R[i+1][1].split(":")[0]} &gt;</a>')
    nawig = ' &nbsp;'.join(n)
    tyt = 'HTML dla C128' if i == 0 else 'HTML: ' + R[i][1].split(':')[0]
    open('strona/' + plik, 'w', encoding='utf-8', newline='\n').write(f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>{tyt}</title>
</head>
<body>
{nawig}
<hr>
{tresc.strip()}
<hr>
{nawig}
</body>
</html>
''')

strona('html.html', '''
<h1>HTML DLA C128</h1>
<p>Instrukcja pisania stron, które otworzy ta przeglądarka. Opisuje <b>wszystkie</b> znaczniki, które program rozumie.</p>
<p>HTML to zwykły tekst ze znacznikami. Znacznik mówi, czym jest dany kawałek strony: nagłówkiem, akapitem, odsyłaczem.</p>
<h2>Rozdziały</h2>
<ul>
''' + ''.join(f'<li><a href="{p}">{t}</a>{o}</li>\n' for (p, t), o in zip(R[1:], [
    ', czyli jak napisać i uruchomić stronę', ': nagłówki, akapity, znaki specjalne', '', '', ' tekstu i całej strony',
    ', czyli grafika i negatyw', '', ' do samodzielnego zrobienia'])) + '''</ul>
<h2>Jak czytać przykłady</h2>
<p>Kod do przepisania jest zielony. Pod nim widać wynik, czyli to, co pokaże przeglądarka.</p>
<p>Prawie wszystko z tej instrukcji działa też w Chrome i Firefoksie. Wyjątkiem jest znacznik petscii, który rozumieją tylko przeglądarki na Commodore.</p>
''')

strona('html-start.html', '''
<h1>PIERWSZA STRONA</h1>
<h2>Kod strony</h2>
<p>Przepisz ten tekst w edytorze, na przykład w Notatniku albo VS Code:</p>
''' + kod('''
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Moja strona</title>
</head>
<body>
<h1>Witaj</h1>
<p>To moja pierwsza strona na C128.</p>
</body>
</html>''') + '''
<h2>Co jest czym</h2>
<ul>
<li><b>doctype</b> mówi, że to HTML. Program go pomija, ale zwykłe przeglądarki go potrzebują.</li>
<li><b>html</b> obejmuje całą stronę.</li>
<li><b>head</b> to informacje o stronie, a <b>body</b> to jej widoczna treść.</li>
<li><b>meta charset</b> podaje sposób zapisu polskich liter.</li>
<li><b>title</b> to tytuł. Widać go na górnym pasku i w zakładkach. Mieści się 46 znaków.</li>
</ul>
<h2>Budowa znacznika</h2>
''' + kod('<a href="druga.html">Druga strona</a>') + '''
<ul>
<li>&lt;a ...&gt; otwiera znacznik, a &lt;/a&gt; go zamyka.</li>
<li>href to <b>atrybut</b>, czyli dodatkowa informacja.</li>
<li>Wartość atrybutu piszemy w cudzysłowie.</li>
<li>Wielkość liter w nazwach nie ma znaczenia, ale przyjęło się pisać małymi.</li>
</ul>
<h2>Jak uruchomić stronę</h2>
<p>1. Zapisz plik jako index.html w kodowaniu <b>UTF-8</b>.</p>
<p>2. Wgraj go na serwer WWW. Do prób wystarczy komputer z programem Laragon albo XAMPP w tej samej sieci.</p>
<p>3. Na C128 naciśnij <b>U</b> i wpisz adres, na przykład http://10.0.1.5/index.html</p>
<p>4. Po każdej zmianie w pliku naciśnij <b>R</b>, czyli odśwież.</p>
<p>Serwer powinien odpowiadać po zwykłym http. Strony https przechodzą przez pośrednik, który je upraszcza i usuwa z nich kolory.</p>
<h2>Komentarz</h2>
<p>Komentarza nie widać na stronie. Służy do notatek w kodzie.</p>
''' + kod('<!-- tu będzie menu -->') + '''
<h2>Ekran ma swoje granice</h2>
<ul>
<li>Wiersz ma 80 znaków. Dłuższy tekst sam przechodzi do następnego wiersza, bez dzielenia słów.</li>
<li>Klawisz F zmienia szerokość na 40 znaków.</li>
<li>Naraz widać 23 wiersze, a w pamięci mieści się 320. Dalszy ciąg pokazuje klawisz N.</li>
</ul>
''')

strona('html-tekst.html', '''
<h1>TEKST</h1>
<h2>Akapit i nowy wiersz</h2>
<p>Znacznik <b>p</b> to akapit, z pustym wierszem nad i pod nim. Znacznik <b>br</b> tylko zaczyna nowy wiersz i nie ma zamknięcia.</p>
''' + pr('''
<p>Pierwszy akapit.</p>
<p>Drugi akapit,<br>
a to jego drugi wiersz.</p>''') + '''
<h2>Spacje i entery w kodzie</h2>
<p>Kilka spacji albo enterów w kodzie daje na stronie <b>jedną</b> spację:</p>
''' + pr('''
<p>Ala     ma
kota</p>''') + '''
<h2>Nagłówki</h2>
<p>Nagłówki to znaczniki od h1 (najważniejszy) do h6. W zwykłej przeglądarce różnią się wielkością. C128 ma tylko dwie wielkości liter, więc poziomy różnią się też wyglądem:</p>
<ul>
<li><b>h1</b> to duże litery na pasku przez cały ekran</li>
<li><b>h2</b> ma kreskę pod spodem</li>
<li><b>h3</b> to żółty tekst</li>
<li><b>h4</b>, <b>h5</b> i <b>h6</b> mają inne kolory: zielony, fioletowy i szary</li>
</ul>
''' + pr('''
<h1>Moje komputery</h1>
<h2>Commodore 128</h2>
<p>Kupiony w 1987 roku.</p>
<h3>Stacja dysków</h3>
<h4>Dyskietki</h4>
<h5>Gry</h5>
<h6>Przygodowe</h6>''') + '''
<p>Tytuł strony daj w h1, a jej części w h2. Poziomy wybieraj według ważności, a nie dla wyglądu.</p>
<p>W h1 mieści się w wierszu około 39 liter. Dłuższy tytuł przejdzie do następnego wiersza.</p>
<h2>Duże litery</h2>
<p>Dowolny tekst powiększysz znacznikiem <b>font</b> z atrybutem <b>size</b>. Liczby od 1 do 4 dają zwykłe litery, a od 5 do 7 litery dwa razy większe.</p>
''' + pr('<p>Cena: <font size="7">100 zł</font> za sztukę</p>') + '''
<ul>
<li>Działa też size="+2", czyli o 2 więcej niż zwykłe 3.</li>
<li>Można podać naraz wielkość i kolor: size="7" color="lime".</li>
<li>Znaki z petscii zostają zwykłej wielkości.</li>
<li>To stary HTML. Dziś wielkość ustawia się w CSS, własnością font-size.</li>
</ul>
<h2>Wyróżnienie</h2>
<p>Znacznik <b>b</b> wyróżnia tekst kolorem żółtym, a <b>strong</b> jasnoczerwonym. Strong znaczy, że tekst jest naprawdę ważny, na przykład ostrzeżenie. W zwykłej przeglądarce oba są pogrubione.</p>
''' + pr('<p>Weź <b>dyskietkę</b>. <strong>Nie dotykaj krążka!</strong></p>') + '''
<h2>Linia</h2>
<p>Znacznik <b>hr</b> rysuje linię przez cały ekran. Nie ma zamknięcia.</p>
''' + pr('''
<p>Nad linią</p>
<hr>
<p>Pod linią</p>''') + '''
<h2>Tekst przepisany dokładnie</h2>
<p>W znaczniku <b>pre</b> zostają wszystkie spacje i entery. Przydaje się do programów i do równych kolumn.</p>
''' + pr('''
<pre>10 FOR I=1 TO 3
20   PRINT "C128"
30 NEXT I</pre>''') + '''
<h2>Blok tekstu</h2>
<p>Znacznik <b>div</b> zaczyna nowy wiersz, ale bez pustego wiersza. Tak samo działa <b>center</b>, bo program nie wyśrodkowuje tekstu.</p>
''' + pr('''
<div>Pierwszy blok</div>
<div>Drugi blok</div>''') + '''
<h2>Znaki specjalne</h2>
<p>Znaku &lt; nie wolno wpisać wprost, bo zaczyna znacznik. Zamiast niego piszemy <b>encję</b>, czyli nazwę między &amp; i średnikiem:</p>
''' + pr('<p>5 &lt; 10 &amp; 10 &gt; 5</p>') + '''
<p>Encje, które zna program:</p>
<pre>''' + '\n'.join('  '.join(f'&amp;{n + ";":<8}&{n};' + ' ' * (4 if n != 'hellip' else 2) for n in w) for w in [
    ('lt', 'gt', 'amp', 'quot', 'apos'), ('copy', 'reg', 'deg', 'sect', 'middot'), ('laquo', 'raquo', 'ldquo', 'rdquo', 'bdquo'),
    ('lsquo', 'rsquo', 'ndash', 'mdash', 'hellip'), ('bull', 'times', 'euro', 'trade', 'larr'), ('rarr', 'oacute', 'Oacute', 'eacute', 'szlig'),
    ('auml', 'ouml', 'uuml')]) + '''</pre>
<p>Część z nich to najbliższy znak, jaki ma C128, na przykład E zamiast znaku euro.</p>
<ul>
<li>&amp;nbsp; to twarda spacja: nie skleja się z innymi i nie łamie wiersza.</li>
<li>Działa też numer znaku: &amp;#261; albo &amp;#x105; to litera &#261;.</li>
</ul>
<h2>Polskie litery</h2>
<p>Wpisuj je normalnie: ą ć ę ł ń ó ś ź ż. Plik musi być zapisany w UTF-8.</p>
<p>Litery z innych języków tracą ogonki i kropki, a znaki, których C128 nie ma, na przykład emoji, zamieniają się w znak zapytania.</p>
''')

strona('html-listy.html', '''
<h1>LISTY I TABELE</h1>
<h2>Lista punktowana</h2>
<p>Znacznik <b>ul</b> to cała lista, a <b>li</b> to jeden punkt.</p>
''' + pr('''
<ul>
<li>dyskietki</li>
<li>joystick</li>
<li>kabel do monitora</li>
</ul>''') + '''
<p>Długi punkt zawija się równo pod tekstem, a nie pod gwiazdką.</p>
<h2>Lista numerowana</h2>
<p>Znacznik <b>ol</b> to lista numerowana. Na C128 zamiast numerów są gwiazdki, więc jeśli numery są ważne, wpisz je sam:</p>
''' + pr('''
<p>1. Włącz monitor.<br>
2. Włącz stację dysków.<br>
3. Włącz komputer.</p>''') + '''
<h2>Lista w liście</h2>
<p>Program nie robi wcięć dla listy umieszczonej w innej liście. Lepiej podzielić ją nagłówkami.</p>
<h2>Lista pojęć</h2>
<p>Znacznik <b>dl</b> to lista, <b>dt</b> to pojęcie, a <b>dd</b> jego opis. Każde zaczyna się w nowym wierszu.</p>
''' + pr('''
<dl>
<dt><b>VDC</b></dt>
<dd>układ obrazu 80 kolumn</dd>
<dt><b>VIC</b></dt>
<dd>układ obrazu 40 kolumn</dd>
</dl>''') + '''
<h2>Tabela</h2>
<p><b>table</b> to tabela, <b>tr</b> to wiersz, <b>th</b> to komórka nagłówka, a <b>td</b> to zwykła komórka.</p>
''' + pr('''
<table>
<tr><th>Komputer</th><th>Rok</th></tr>
<tr><td>C64</td><td>1982</td></tr>
<tr><td>C128</td><td>1985</td></tr>
</table>''') + '''
<p>Komórki oddzielają dwie spacje, ale kolumny <b>nie są wyrównane</b>.</p>
<h2>Równe kolumny</h2>
<p>Równą tabelę zrobisz znacznikiem <b>pre</b>, dopisując spacje:</p>
''' + pr('''
<pre><b>Komputer  Rok   Pamięć</b>
C64       1982   64 KB
C128      1985  128 KB
Amiga     1985  256 KB</pre>''') + '''
''')

strona('html-linki.html', '''
<h1>ODSYŁACZE I OBRAZKI</h1>
<h2>Odsyłacz</h2>
<p>Znacznik <b>a</b> z atrybutem <b>href</b> prowadzi do innej strony.</p>
''' + pr('<p>Zobacz <a href="kolory.html">stronę o kolorach</a>.</p>') + '''
<p>Program podkreśla odsyłacz i dopisuje przed nim numer. Wpisujesz numer i RETURN albo wybierasz odsyłacz kursorem.</p>
<h2>Rodzaje adresów</h2>
<pre><font color="lime">druga.html            </font>plik w tym samym folderze
<font color="lime">zdjecia/kot.html      </font>plik w folderze zdjecia
<font color="lime">../index.html         </font>plik o folder wyżej
<font color="lime">/index.html           </font>plik w głównym folderze serwera
<font color="lime">http://serwer.pl/x    </font>strona na innym serwerze
<font color="lime">https://serwer.pl/x   </font>to samo, ale przez pośrednik</pre>
<ul>
<li>Adres może mieć najwyżej około 240 znaków.</li>
<li>Odsyłacz może też prowadzić do zwykłego pliku tekstowego .txt.</li>
<li>W jednej części strony mieści się 250 odsyłaczy.</li>
</ul>
<h2>Czego nie ma</h2>
<ul>
<li>odsyłaczy do miejsca na tej samej stronie, czyli href="#koniec"</li>
<li>adresów mailto:, tel: i ftp:</li>
<li>pobierania plików, na przykład .zip albo .d64</li>
</ul>
<h2>Obrazek</h2>
<p>Znacznik <b>img</b> nie ma zamknięcia. Atrybut <b>src</b> to adres obrazka, a <b>alt</b> to jego opis.</p>
''' + pr('''
<p><img src="https://vermeer.jasonek.pl/img/ekrany/03_tytul.png"
alt="ekran gry Vermeer"></p>''') + '''
<p>Na stronie jest odsyłacz z opisem, a obrazek otwiera się na całym ekranie. Do strony wraca dowolny klawisz.</p>
<ul>
<li>Działają formaty JPG, PNG, GIF i WebP. Zamienia je pośrednik, więc musi mieć dostęp do obrazka przez internet.</li>
<li>Adres musi kończyć się rozszerzeniem, na przykład .png.</li>
<li>Opis alt może mieć 46 znaków. Zawsze go dodawaj, bo bez niego nie wiadomo, co jest na obrazku.</li>
</ul>
<h2>Obrazek pod własnym tekstem</h2>
<p>Do obrazka może też prowadzić zwykły odsyłacz:</p>
''' + pr('''
<p>
<a href="https://vermeer.jasonek.pl/img/ekrany/04_mapa.png">Mapa z gry</a>
</p>''') + '''
''')

strona('html-kolory.html', '''
<h1>KOLORY</h1>
<h2>Kolor tekstu</h2>
<p>Znacznik <b>font</b> z atrybutem <b>color</b> koloruje kawałek tekstu.</p>
''' + pr('''
<p>Lubię <font color="lime">zielony</font>
i <font color="cyan">błękitny</font>.</p>''') + '''
<p>Znaczniki można wkładać jeden w drugi, najwyżej 8 poziomów. Po zamknięciu wraca poprzedni kolor.</p>
<h2>Kolor nagłówka</h2>
<p>Każdy nagłówek ma swój kolor. Żeby go zmienić, wstaw font do środka. W h1 zmieni się kolor paska.</p>
''' + pr('''
<h1><font color="tomato">Czerwony pasek</font></h1>
<h3><font color="cyan">Błękitny nagłówek</font></h3>''') + '''
<h2>Kolory całej strony</h2>
<p>Podaje się je w znaczniku <b>body</b>:</p>
''' + kod('<body bgcolor="blue" text="white" link="yellow">') + '''
<pre>bgcolor   tło całego ekranu
text      zwykły tekst
link      odsyłacze</pre>
<p>Każdy atrybut można pominąć. Program dobierze wtedy kolor, który widać na tym tle.</p>
<p>Zobacz: <a href="kolory-c64.html">niebieskie tło</a>, <a href="kolory-papier.html">białe tło</a>, <a href="kolory-terminal.html">zielony tekst</a></p>
<h2>Nazwy kolorów</h2>
<pre>''' + '\n'.join('   '.join(f'<font color="{n}">{n:<10}</font>{p:<14}' for n, p in w) for w in [
    (('gray', 'ciemnoszary'), ('silver', 'jasnoszary')), (('blue', 'niebieski'), ('lightblue', 'jasnoniebieski')),
    (('green', 'zielony'), ('lime', 'jasnozielony')), (('teal', 'morski'), ('cyan', 'błękitny')),
    (('red', 'czerwony'), ('tomato', 'jasnoczerwony')), (('purple', 'fioletowy'), ('magenta', 'jasnofioletowy')),
    (('brown', 'brązowy'), ('yellow', 'żółty'))]) + '''
black     czarny           white     biały</pre>
<p>Inne nazwy dla tych samych kolorów: grey, navy, aqua, maroon, fuchsia, pink, orange, olive, lightgray.</p>
<h2>Kod koloru</h2>
<p>Zamiast nazwy może być kod #RRGGBB: ilość czerwonego, zielonego i niebieskiego, każda od 00 do FF.</p>
''' + pr('''
<p><font color="#FF5555">czerwony</font>
i <font color="#5F5">zielony</font></p>''') + '''
<p>Krótki kod #5F5 znaczy to samo co #55FF55. Układ VDC ma 16 kolorów, więc program wybiera najbliższy.</p>
<h2>Ważne na lekcji</h2>
<p>Znacznik font i atrybut bgcolor to <b>stary HTML</b>. Na zwykłych stronach kolory ustawia się dziś w CSS. Ta przeglądarka CSS nie czyta, dlatego korzysta ze starego sposobu.</p>
''')

def kody(l):
    return '\n'.join(f'<font color="lime">{a:<4}</font>{b:<30}<font color="lime">{c:<4}</font>{d}'.rstrip() for a, b, c, d in l)
strona('html-petscii.html', '''
<h1>ZNAKI PETSCII</h1>
<p>PETSCII to zestaw znaków komputerów Commodore. Ma litery, kreski, ramki i kolorowe klocki, z których można układać obrazki.</p>
<h2>Jak wpisać znak</h2>
<p>Znacznik <b>petscii</b> zawiera kody znaków. Każdy to znak % i dwie cyfry szesnastkowe. Nie ma zamknięcia.</p>
''' + pr('<petscii%8e%9e%73%20%1c%73%20%99%73%0e%05>') + '''
<p>Kod 8e włącza znaki graficzne, 9e żółty kolor, 73 to serce, a 20 to spacja. Na końcu 0e wraca do liter, a 05 do białego koloru.</p>
<h2>Pasek z napisem</h2>
<p>Kod 12 włącza <b>negatyw</b>: tło dostaje kolor tekstu. Kod 92 go wyłącza.</p>
''' + pr('<p><petscii%9e%12%20>UWAGA<petscii%20%92%05> To jest ważne.</p>') + '''
<p>Spacje na brzegach paska podaj kodem 20. Negatyw kończy się też sam na końcu wiersza.</p>
<h2>Ramka</h2>
''' + pr('''
<petscii%8e%9f%b0%c0%c0%c0%c0%c0%c0%ae%0d>
<petscii%dd%05%20%43%31%32%38%20%9f%dd%0d>
<petscii%ad%c0%c0%c0%c0%c0%c0%bd%0d%0e%05>''') + '''
<p>Kod 8e włącza zestaw z grafiką, a 0e wraca do małych liter. Kod 0d kończy wiersz.</p>
<p>Wiersz z samą grafiką może mieć najwyżej 40 znaków. Program odsuwa go o 20 kolumn od brzegu, dlatego obrazek szeroki na 40 znaków stoi na środku ekranu.</p>
<h2>Kody kolorów</h2>
<pre>''' + kody([('05', 'biały', '90', 'czarny'), ('1c', 'czerwony', '96', 'jasnoczerwony'), ('1e', 'zielony', '99', 'jasnozielony'),
    ('1f', 'niebieski', '9a', 'jasnoniebieski'), ('9e', 'żółty', '81', 'pomarańczowy (tu brązowy)'), ('9f', 'błękitny', '95', 'brązowy'),
    ('9c', 'fioletowy (tu jasny)', '97', 'ciemnoszary'), ('98', 'szary (tu jasnoszary)', '9b', 'jasnoszary')]) + '''</pre>
<h2>Kody sterujące</h2>
<pre>''' + kody([('12', 'włącz negatyw', '92', 'wyłącz negatyw'), ('8e', 'wielkie litery i grafika', '0e', 'małe i wielkie litery'),
    ('0d', 'nowy wiersz', '20', 'spacja'), ('1d', 'kursor w prawo', '9d', 'kursor w lewo'), ('11', 'kursor w dół', '', '')]) + '''</pre>
<h2>Znaki graficzne</h2>
<p>Zestaw z grafiką, czyli po kodzie 8e. Kod to numer wiersza i kolumny, na przykład a1:</p>
<pre>     0 1 2 3 4 5 6 7 8 9 a b c d e f
''' + '\n'.join(f'<font color="lime">{h}0</font>   ' + '<petscii%8e' + ''.join(f'%{h}{k:x}%20' for k in range(16)) + '%0e>' for h in 'abcd') + '''</pre>
<p>Te same znaki pokazuje <a href="test-petscii.html">strona testowa</a>.</p>
<h2>Litery w kodach</h2>
<p>Litery A-Z to kody od 41 do 5a, a cyfry 0-9 od 30 do 39. Po kodzie 0e kody od 41 dają małe litery, a od c1 wielkie. Zwykle wygodniej pisać tekst normalnie, poza znacznikiem.</p>
<p>Kolor ustawiony kodem działa aż do następnej zmiany. Dlatego na końcu wróć kodem 05 do białego.</p>
''')

def wiersze(l):
    o = []
    for a, b in l:
        assert len(a) <= 25 and len(b) <= 54, (a, b)
        o.append(f'<font color="lime">{E(a, quote=False)}</font>' + ' ' * (26 - len(a)) + E(b, quote=False))
    return '<pre>' + '\n'.join(o) + '</pre>\n'
strona('html-sciaga.html', '''
<h1>ŚCIĄGA</h1>
<p>Wszystkie znaczniki, które rozumie przeglądarka. Innych nie pokazuje, ale tekst w ich środku zostaje.</p>
<h2>Budowa strony</h2>
''' + wiersze([('<title>...</title>', 'tytuł na górnym pasku, 46 znaków'), ('<body bgcolor text link>', 'kolory tła, tekstu i odsyłaczy'),
    ('<!-- ... -->', 'komentarz, niewidoczny'), ('<script>, <style>', 'pomijane razem z zawartością')]) + '''
<h2>Tekst</h2>
''' + wiersze([('<h1>...</h1>', 'tytuł strony, duże litery na pasku'), ('<h2>...</h2>', 'nagłówek z kreską'), ('<h3>...</h3>', 'nagłówek żółty'),
    ('<h4> <h5> <h6>', 'nagłówki zielony, fioletowy i szary'), ('<p>...</p>', 'akapit, pusty wiersz nad i pod nim'), ('<br>', 'nowy wiersz'),
    ('<b>...</b>', 'wyróżnienie, żółte'), ('<strong>...</strong>', 'ważny tekst, jasnoczerwony'), ('<font color="...">', 'kolor tekstu, do </font>'), ('<font size="7">', 'duże litery, od size 5 do 7'),
    ('<div>...</div>', 'blok w nowym wierszu'), ('<center>...</center>', 'to samo co div, bez środkowania'),
    ('<pre>...</pre>', 'zostają wszystkie spacje i entery'), ('<hr>', 'linia przez cały ekran'), ('<petscii%xx%xx>', 'znaki i kolory PETSCII')]) + '''
<h2>Listy i tabele</h2>
''' + wiersze([('<ul>...</ul>', 'lista'), ('<ol>...</ol>', 'lista numerowana, na C128 z gwiazdkami'), ('<li>...</li>', 'punkt listy'),
    ('<dl> <dt> <dd>', 'lista pojęć: dt pojęcie, dd opis'), ('<table>...</table>', 'tabela bez wyrównania kolumn'),
    ('<tr>...</tr>', 'wiersz tabeli'), ('<th>...</th>', 'komórka nagłówka'), ('<td>...</td>', 'zwykła komórka')]) + '''
<h2>Odsyłacze i obrazki</h2>
''' + wiersze([('<a href="...">...</a>', 'odsyłacz'), ('<img src="..." alt="...">', 'obrazek, otwierany na całym ekranie')]) + '''
<h2>Częste znaki specjalne</h2>
''' + wiersze([('&lt;  &gt;  &amp;', '<  >  &'), ('&quot;', '"'), ('&nbsp;', 'twarda spacja'), ('&#261;  &#x105;', 'znak o podanym numerze, tu: ą')]) + '''
<h2>Czego przeglądarka nie obsługuje</h2>
<ul>
<li>CSS, czyli stylów, klas i atrybutu style</li>
<li>JavaScriptu</li>
<li>formularzy: form, input, button, select</li>
<li>kursywy i podkreślenia: i, em, u</li>
<li>obrazków obok tekstu, dźwięku i filmów</li>
<li>łączenia komórek tabeli: colspan i rowspan</li>
<li>ramek: frame, iframe</li>
</ul>
<h2>Granice</h2>
<pre>szerokość strony          80 albo 40 znaków (klawisz F)
jedna część strony        320 wierszy (dalej klawisz N)
cała strona               32 części
odsyłacze                 250 w jednej części
kolory                    16
wielkości liter           2, duże zajmują dwa wiersze i dwie kolumny
font w foncie             8 poziomów</pre>
<h2>Gdy coś nie działa</h2>
<ul>
<li><b>Dziwne znaki zamiast polskich liter:</b> zapisz plik w UTF-8.</li>
<li><b>Reszta strony jest odsyłaczem:</b> brakuje &lt;/a&gt;.</li>
<li><b>Reszta strony ma zły kolor:</b> brakuje &lt;/font&gt;, &lt;/b&gt; albo kodu 05.</li>
<li><b>Znika kawałek strony:</b> w znaczniku brakuje cudzysłowu albo znaku &gt;.</li>
<li><b>Nie widać zmian:</b> naciśnij R.</li>
</ul>
''')

PRZYKLAD = '''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Klub Commodore</title>
</head>
<body bgcolor="blue" text="white" link="cyan">
<petscii%9e%12%20>KLUB COMMODORE<petscii%20%92%05>
<h1>Witamy</h1>
<p>Spotykamy się w <b>każdy piątek</b> w sali 12.</p>
<h2>Co zabrać</h2>
<ul>
<li>dyskietki</li>
<li>joystick, najlepiej <font color="lime">dwa</font></li>
</ul>
<h2>Plan spotkania</h2>
<pre>16:00  <font color="yellow">pokaz gier</font>
17:00  <font color="yellow">programowanie w BASIC-u</font>
18:00  <font color="yellow">turniej</font></pre>
<hr>
<p><a href="html-cwiczenia.html">Wróć do ćwiczeń</a></p>
</body>
</html>
'''
open('strona/html-przyklad.html', 'w', encoding='utf-8', newline='\n').write(PRZYKLAD)
strona('html-cwiczenia.html', '''
<h1>ĆWICZENIA</h1>
<h2>Gotowa strona do przepisania</h2>
<p>Korzysta z większości znaczników z tej instrukcji. <a href="html-przyklad.html">Zobacz, jak wygląda</a>.</p>
''' + kod(PRZYKLAD) + '''
<h2>Zadania</h2>
<p><b>1. Wizytówka.</b> Zrób stronę z tytułem, nagłówkiem i dwoma akapitami o sobie.</p>
<p><b>2. Lista.</b> Dodaj listę pięciu ulubionych gier. Najlepszą wyróżnij znacznikiem strong.</p>
<p><b>3. Dwie strony.</b> Zrób drugi plik i połącz oba odsyłaczami, tak żeby dało się wrócić.</p>
<p><b>4. Tabela.</b> Pokaż plan lekcji na jeden dzień: raz znacznikiem table, a raz znacznikiem pre. Porównaj wynik.</p>
<p><b>5. Kolory.</b> Ustaw jasne tło strony i dobierz kolor tekstu tak, żeby dobrze się go czytało.</p>
<p><b>6. Cennik.</b> Zrób listę trzech rzeczy na sprzedaż. Ceny napisz dużymi, kolorowymi literami.</p>
<p><b>7. Znaki specjalne.</b> Wyświetl na stronie dokładnie taki napis: &lt;b&gt;Tom &amp; Jerry&lt;/b&gt;</p>
<p><b>8. PETSCII.</b> Zrób zielony pasek z napisem GOTOWE i ramkę z cyframi roku.</p>
<h2>Znajdź błędy</h2>
<p>W tym kodzie są trzy błędy:</p>
''' + kod('''
<h1>Moja strona</h2>
<p>Lubię <b>C128.</p>
<a href="druga.html>Druga strona</a>''') + '''
<h2>Odpowiedzi</h2>
<p>Zadanie 7:</p>
''' + kod('&lt;b&gt;Tom &amp; Jerry&lt;/b&gt;') + '''
<p>Zadanie 8, pasek:</p>
''' + kod('<petscii%99%12%20>GOTOWE<petscii%20%92%05>') + '''
<p>Błędy: nagłówek h1 zamknięty znacznikiem /h2, brak &lt;/b&gt; po słowie C128 i brak cudzysłowu po druga.html.</p>
''')
