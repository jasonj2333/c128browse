# Strony z przykladami kolorow: strona/kolory*.html. Uruchamiac w glownym folderze projektu.
import html
E=html.escape
def strona(plik,tytul,tresc,body='',nav=True):
    n='<a href="index.html">Strona główna</a> &nbsp;<a href="kolory.html">Kolory na stronach</a>' if nav else '<a href="index.html">Strona główna</a> &nbsp;<a href="testy.html">Strony testowe</a>'
    open('strona/'+plik,'w',encoding='utf-8',newline='\n').write(f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>{tytul}</title>
</head>
<body{body}>
{n}
<hr>
{tresc.strip()}
<hr>
{n}
</body>
</html>
''')
KOL=[('black','000000','czarny'),('gray','555555','ciemnoszary'),('blue','0000AA','niebieski'),('lightblue','5555FF','jasnoniebieski'),
('green','00AA00','zielony'),('lime','55FF55','jasnozielony'),('teal','00AAAA','morski'),('cyan','55FFFF','błękitny'),
('red','AA0000','czerwony'),('tomato','FF5555','jasnoczerwony'),('purple','AA00AA','fioletowy'),('magenta','FF55FF','jasnofioletowy'),
('brown','AA5500','brązowy'),('yellow','FFFF55','żółty'),('silver','AAAAAA','jasnoszary'),('white','FFFFFF','biały')]
def wiersz(k):
    n,h,p=k
    pasek='      ' if n=='black' else f'<font color="{n}"><petscii%12%20%20%20%20%20%20%92></font>'
    return f'{pasek} {n:<10} #{h}  {p}'
strona('kolory.html','Kolory na stronach','''
<h1>KOLORY NA STRONACH</h1>
<p>Przeglądarka rozumie dwa stare znaczniki HTML: <b>font</b> koloruje kawałek tekstu, a <b>body</b> całą stronę.</p>
<h2>Przykładowe strony</h2>
<ul>
<li><a href="kolory-c64.html">Jak na C64</a>, niebieskie tło</li>
<li><a href="kolory-papier.html">Papier</a>, białe tło i czarny tekst</li>
<li><a href="kolory-terminal.html">Zielony monitor</a>, czarne tło i zielony tekst</li>
<li><a href="kolory-petscii.html">Paski i ramki</a>, kody PETSCII</li>
</ul>
<h2>Kolor tekstu</h2>
<pre>'''+E('To jest <font color="lime">zielony</font> napis.')+'''</pre>
<p>To jest <font color="lime">zielony</font> napis.</p>
<p>Znaczniki można wkładać jeden w drugi: <font color="tomato">czerwony, <font color="cyan">błękitny</font> i znowu czerwony</font>, a na końcu zwykły.</p>
<p>W odsyłaczu też działa: <a href="kolory-c64.html"><font color="yellow">żółty odsyłacz</font></a>.</p>
<h2>Kolory całej strony</h2>
<pre>'''+E('<body bgcolor="blue" text="white" link="yellow">')+'''</pre>
<ul>
<li>bgcolor: tło całego ekranu</li>
<li>text: zwykły tekst</li>
<li>link: odsyłacze</li>
</ul>
<p>Każdy z tych atrybutów można pominąć. Przeglądarka dobierze wtedy kolor pasujący do tła.</p>
<h2>Szesnaście kolorów</h2>
<p>To wszystkie kolory trybu 80 kolumn. Można podać nazwę albo kod.</p>
<pre>'''+'\n'.join(map(wiersz,KOL))+'''</pre>
<p>Inny kod, na przykład #FF8800, zamieni się w najbliższy z tych kolorów.</p>
<h2>O czym pamiętać</h2>
<ul>
<li>Tło jest jedno na cały ekran, bo tak działa układ VDC.</li>
<li>Nagłówki oraz znaczniki b i strong mają własne kolory, dobrane do tła. Żeby je zmienić, wstaw do środka znacznik font.</li>
<li>Stylów CSS przeglądarka nie czyta.</li>
</ul>
''',nav=False)
strona('kolory-c64.html','Jak na C64','''
<pre><font color="white">    **** COMMODORE 64 BASIC V2 ****

 64K RAM SYSTEM  38911 BASIC BYTES FREE

READY.</font></pre>
<h1>Jak na C64</h1>
<p>Niebieskie tło i jasnoniebieski tekst, tak jak po włączeniu C64. Białe napisy u góry to znacznik font.</p>
<p>Początek tej strony wygląda tak:</p>
<pre><font color="yellow">'''+E('<body bgcolor="blue" text="lightblue" link="cyan">')+'''</font></pre>
<p>Następna strona: <a href="kolory-papier.html">Papier</a></p>
''',' bgcolor="blue" text="lightblue" link="cyan"')
strona('kolory-papier.html','Papier','''
<h1>Papier</h1>
<p>Czarny tekst na białym tle, jak w książce. Tu podany jest tylko kolor tła:</p>
<pre>'''+E('<body bgcolor="white">')+'''</pre>
<p>Resztę dobrała przeglądarka: <b>nagłówki są czerwone</b>, a <a href="kolory-terminal.html">odsyłacze niebieskie</a>. Paski na górze i na dole ekranu też są ciemne.</p>
<ul>
<li>jabłka</li>
<li><font color="green">zielona herbata</font></li>
<li><font color="purple">śliwki</font></li>
</ul>
<p>Na jasnym tle najlepiej czyta się ciemne kolory: <font color="blue">blue</font>, <font color="green">green</font>, <font color="red">red</font>, <font color="purple">purple</font>, <font color="brown">brown</font>.</p>
<p>Następna strona: <a href="kolory-terminal.html">Zielony monitor</a></p>
''',' bgcolor="white"')
strona('kolory-terminal.html','Zielony monitor','''
<h1><font color="lime">Zielony monitor</font></h1>
<p>Czarne tło i zielony tekst, jak na starym monitorze monochromatycznym.</p>
<pre>'''+E('<body text="green" link="lime">')+'''</pre>
<p>Nagłówek ma w środku znacznik font, więc nie jest żółty:</p>
<pre>'''+E('<h1><font color="lime">Zielony monitor</font></h1>')+'''</pre>
<p>Następna strona: <a href="kolory-petscii.html">Paski i ramki</a></p>
''',' text="green" link="lime"')
def pasek(k,t): # napis w negatywie
    return f'<petscii%{k}%12%20>{t}<petscii%20%92%05>'
strona('kolory-petscii.html','Paski i ramki','''
<h1>PASKI I RAMKI</h1>
<p>Kolorowe pola robi się negatywem, czyli kodami PETSCII. Napis ma wtedy kolor tła strony.</p>
<p>'''+'<petscii%20>'.join([pasek('9e','UWAGA'),pasek('1c','BŁĄD'),pasek('99','GOTOWE'),pasek('9f','INFORMACJA')])+'''</p>
<p>Pierwsze pole zapisane jest tak:</p>
<pre>'''+E('<petscii%9e%12%20>UWAGA<petscii%20%92%05>')+'''</pre>
<p>Spacje na brzegach pola to kod 20.</p>
<h2>Kody</h2>
<pre>'''+'\n'.join(f'{a:<26}{b}' for a,b in [('05 biały','90 czarny'),('1c czerwony','96 jasnoczerwony'),('1e zielony','99 jasnozielony'),('1f niebieski','9a jasnoniebieski'),('9e żółty','95 brązowy'),('9f błękitny','9c fioletowy'),('97 ciemnoszary','9b jasnoszary'),('12 włącza negatyw','92 wyłącza negatyw')])+'''</pre>
<h2>Ramka</h2>
<petscii%8e%9e%b0'''+'%c0'*24+'%ae%0d%dd%05%20%c3%31%32%38%20%d7%20%38%30%20%cb%cf%cc%d5%cd%ce%c1%c3%c8'.replace('%c3%31','%43%31').replace('%d7','%57').replace('%cb%cf%cc%d5%cd%ce%c1%c3%c8','%4b%4f%4c%55%4d%4e%41%43%48')+'%20%20%20%20%9e%dd%0d%ad'+'%c0'*24+'''%bd%0d%0e%05>
<p>Negatyw i ramki działają też na stronach z innym tłem.</p>
''')
