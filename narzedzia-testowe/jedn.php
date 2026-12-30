<?php
require __DIR__."/../posrednik/Upraszczanie.php";
$h='<html><head><title>Język C – test</title></head><body><header><a href="/">Logo</a></header><nav><a href="/x">Menu</a></nav>
<main><h1>Język <i>C</i></h1><p>Zwykły <b>gruby <a href="../a b.html?x=1&amp;y=2#z">odsyłacz</a> dalej</b> i x<sup>2</sup><sup class="reference"><a href="#c1">[1]</a></sup>, Москва, Ωmega 😀, 5 ≤ 6, miękki&shy;dzielnik.<br>nowy wiersz</p>
<ul><li>jeden<ul><li>pod <a href="/p">pod</a></ul><li><p>dwa</p><p>dalszy</p></ul><p>po liście</p><ol start=3><li>trzy<li>cztery</ol>
<table><tr><th>Model</th><th>RAM</th></tr><tr><td>C64</td><td>64 KB</td></tr><tr><td>C128</td><td>128 KB</td></tr></table>
<table><tr><th>Producent</th><td><a href="/wiki/CBM">Commodore</a></td></tr></table>
<a href="/karta"><div><h3>Tytuł karty</h3><p>Opis karty</p></div></a><b><p>gruby akapit</p></b>
<a href="/obr"><img src=x alt="Zdjęcie komputera"></a><blockquote>Cytat</blockquote><pre>a &lt; b
  c</pre><p>'.str_repeat("bla bla ",60).'</p><p>&amp;nbsp; ok</main><footer>stopka</footer></body></html>';
$u=new Upraszczanie($h,"https://pl.x.org/wiki/C",fn($a)=>"?".substr($a,8));echo $u->tytul,"\n",implode("\n==\n",$u->czesci()),"\n";
foreach(["pl.wikipedia.org","http://0x7f.1/","http://127.1/","http://10.0.1.1/","https://a.pl:443/x y","WP.PL/Żó?ł","a@b.pl","http://żółw.pl"] as $a)echo $a," => ",var_export(Adres::popraw($a),1),"\n";
foreach(["a","./a","../a","/a","//b.pl/c","?q=1","../../../z","mailto:x@y","javascript:1","#a","a/../b/"] as $a)echo $a," => ",var_export(Adres::rozwin($a,"https://s.pl/k/m/n.html?z=/1"),1),"\n";
foreach(["10.0.1.1","127.0.0.1","169.254.1.1","100.70.1.1","8.8.8.8","192.168.0.1","0.0.0.0","224.0.0.1","172.20.0.1"] as $i)echo $i,":",(int)Adres::publiczny($i)," ";
