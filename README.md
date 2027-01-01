# Przeglądarka C128

Przeglądarka stron WWW na Commodore 128: 80 kolumn, polskie litery i internet przez kartę Ultimate II+, II+L albo WiC64.
Napisana w asemblerze 6502. Strony HTTPS otwiera przez dołączony pośrednik w PHP.

![Witryna C128 NET w przeglądarce](docs/c128-net.png)

| Ekran startowy (40 kolumn) | Grafika PETSCII na stronie |
|---|---|
| ![Ziemia połączona z C128](docs/ekran-40-kolumn.png) | ![Dziewczyna z perłą w PETSCII](docs/petscii.png) |

Pomysł wziął się z przeglądarki karty TeensyROM. Program rozumie te same znaczniki, także `<petscii%xx…>`,
więc otwiera strony przygotowane dla niej.

Repozytorium zawiera trzy części:

- `src/` – program na C128,
- `posrednik/` – skrypt PHP, który pobiera strony HTTPS i upraszcza je dla C128,
- `strona/` – przykładowa witryna „C128 NET”, dostępna też pod adresem http://jasonek.pl/c128net/

## Co jest potrzebne

- Commodore 128 z 64 KB pamięci VDC, np. C128 DCR
- monitor 80-kolumnowy (RGBI)
- Ultimate II+ albo II+L podłączony do sieci, albo WiC64 z firmware 2.0 lub nowszym (najlepiej co najmniej 2.1.1)
- do stron HTTPS: komputer albo serwer z PHP 8.1 lub nowszym

Karta TeensyROM nie jest obsługiwana.

## Uruchomienie

1. Jeśli używasz Ultimate, w jego ustawieniach włącz **Command Interface** i zapisz ustawienia.
2. Zamontuj dyskietkę D64 opcją **Mount Disk**. Nie używaj Run Disk, bo przełącza C128 w tryb 64.
3. W trybie 128 wpisz `RUN"PRZEGLADARKA"` i przełącz monitor na 80 kolumn.

Gotową dyskietkę pobierzesz z działu [Releases](https://github.com/jasonj2333/c128browse/releases).
Korzysta ze wspólnego pośrednika z limitem pobrań. Adres [własnego pośrednika](#pośrednik-https) wpiszesz w [ustawieniach](#ustawienia), bez budowania dyskietki.

| Klawisz | Działanie |
|---|---|
| kursor w dół, w górę | przewijanie o wiersz |
| spacja albo F7, F1 | następny, poprzedni ekran |
| HOME, CLR | początek, koniec |
| kursor w prawo, w lewo | następny, poprzedni odsyłacz |
| RETURN | otwórz zaznaczony odsyłacz |
| numer i RETURN | otwórz odsyłacz o tym numerze |
| L | pokaż albo ukryj numery odsyłaczy |
| S | szukaj w Wikipedii |
| D | dodaj stronę do zakładek |
| Z | lista zakładek |
| K | usuń zakładkę zaznaczoną na liście |
| B, DEL, ← | wstecz (32 ostatnie adresy) |
| U | wpisz adres |
| H, R | strona startowa, odśwież |
| N, P | następna, poprzednia część długiej strony |
| F | szerokość strony: 80 albo 40 kolumn |
| STOP | przerwij pobieranie |
| W | zmień kartę sieciową: Ultimate albo WiC64 |
| A | [ustawienia](#ustawienia): strona domowa i pośrednik |
| ? albo HELP | pomoc |
| X | reset |

## Co działa

- `br p b strong a ul ol li tr td th h1-h6 hr div center dl pre img(alt) title petscii font(color size) body(bgcolor text link)`; reszta jest pomijana.
- Polskie litery (UTF-8) i encje, zwykłe pliki tekstowe, przekierowania.
- Domyślne kolory jak w TeensyROM: `<b>` jest żółte, a po `</b>` i `</a>` tekst jest biały. `<strong>` jest jasnoczerwone.
- Nagłówki różnią się wyglądem: `h1` to duże litery na pasku przez cały ekran, `h2` ma kreskę pod spodem, `h3` jest żółty, a `h4`, `h5` i `h6` mają inne kolory. `<font size>` od 5 do 7 daje litery dwa razy większe. Na innym tle niż czarne program dobiera kolory, które na nim widać. Strona może podać [własne kolory](#kolory).
- Wiersze z samą grafiką PETSCII (do 40 znaków) są wyśrodkowane.
- Jedna część strony ma 320 wierszy. Klawisz N pobiera stronę od nowa i pokazuje następne.

Nie ma jeszcze formularzy na stronach ani pobierania plików. Obrazki otwierają się osobno, na pełnym ekranie. JavaScript nie działa.

## Kolory

```html
<body bgcolor="blue" text="white" link="yellow">
To jest <font color="lime">zielony</font> napis.
```

- Tło jest jedno na cały ekran (rejestr 26 VDC). Kolorowe pola robi się negatywem, kodami PETSCII `12` i `92`.
- Nazwy 16 kolorów VDC: `black gray blue lightblue green lime teal cyan red tomato purple magenta brown yellow silver white`. Działa też kilka innych, np. `navy`, `orange`, `pink`.
- Kod `#rrggbb` albo `#rgb` zamienia się w najbliższy z 16 kolorów.
- Kolory, których strona nie poda, program dobiera do tła. Tekst w kolorze tła dostaje zwykły kolor tekstu.
- `<font>` można zagnieżdżać do 8 poziomów. Kolory w CSS są pomijane, a pośrednik usuwa je ze stron, które upraszcza.

## Karta sieciowa

Program sam znajduje kartę przy starcie. Gdy są obie, używa Ultimate, a klawisz W przełącza na WiC64 i z powrotem.
Wybór jest zapisywany na dyskietce w pliku `ZAKLADKI`.
Nazwa używanej karty (`U2+` albo `WiC64`) jest na końcu dolnego paska.

WiC64 z firmware starszym niż 2.1.1 nie informuje, że serwer zamknął połączenie, więc każda strona kończy się wczytywać 3 sekundy później.
Strony HTTPS także przez WiC64 otwiera pośrednik, bo to on upraszcza je dla C128.

## Wyszukiwanie

Klawisz S pozwala wpisać hasło (do 40 znaków), a lista wyników otwiera się jak zwykła strona: numer i RETURN wybiera artykuł.
Szuka pośrednik w polskiej Wikipedii, po 10 wyników na stronie. Na dole jest odsyłacz do tego samego hasła w angielskiej.
Wikipedia sama poprawia część literówek.

Polskie litery wpisuje się klawiszem C= z literą: C= i A to ą, C= i Z to ż, a C= i X to ź.
Bez nich wyniki bywają gorsze.

## Obrazki

Na stronie widać odsyłacz, np. `[Obraz: opis]`. Po otwarciu obrazek zajmuje cały ekran 640x200, a dowolny klawisz wraca do strony.
JPEG, PNG, GIF i WebP zamienia pośrednik. Wybiera dwa z 16 kolorów na każde pole 8x8 punktów, a pozostałe barwy udaje mieszaniną punktów.
Zrzuty z gier i proste rysunki (do 40 kolorów, najwyżej 640x200 po odrzuceniu powiększenia i ramki) przenosi punkt w punkt, czystymi kolorami. Palety C64 rozpoznaje sam.
Zrzuty najlepiej zapisywać jako PNG albo GIF, bo JPEG rozmywa kolory i trafia do zamiany dla zdjęć.
Pliki SVG i AVIF nie działają (Wikipedia zamienia SVG na PNG sama).

Format danych: `C128OBR1`, 2000 bajtów atrybutów VDC (starsze 4 bity to tło), 16000 bajtów bitmapy.

## Zakładki

Najwyżej 16, w pliku SEQ `ZAKLADKI` na dyskietce, z której uruchomiono program. Dyskietka (plik D64) nie może być zabezpieczona przed zapisem.
Podmiana dyskietki na nową kasuje zakładki, ale `buduj.php` sam przenosi je z poprzedniej dyskietki o tej samej nazwie.
Format pliku: bajt 1 albo 2 (2 oznacza wybraną kartę WiC64), potem na przemian tytuł (kody ekranowe) i adres (ASCII), każdy zakończony zerem.

## Ustawienia

Klawisz A otwiera ustawienia. Cyfra wybiera, co zmienić, RETURN zapisuje, a ESC rezygnuje.

1. Strona domowa: otwiera się po starcie i po naciśnięciu H (najwyżej 127 znaków).
2. Adres pośrednika, np. `http://serwer/posrednik/` (najwyżej 80 znaków, tylko `http://`). Można też wpisać cały adres z hasłem.
3. Hasło pośrednika (`klucz` z `ustawienia.php`, najwyżej 28 znaków). Na ekranie ustawień widać gwiazdki.
4. Pokazana strona staje się domową.
5. Powrót do adresów, z którymi zbudowano dyskietkę.

Zapis trafia do pliku `USTAWIENIA` na dyskietce, z której uruchomiono program. Hasło jest w nim zwykłym tekstem, więc takiej dyskietki nie udostępniaj.
`buduj.php` przenosi ten plik na nową dyskietkę o tej samej nazwie, tak jak zakładki.
Zakładki do stron https pamiętają pośrednika, przez którego je zapisano.

## Pośrednik HTTPS

Program nie obsługuje szyfrowania, a zwykłe strony są dla C128 za duże. Dlatego strony `https://` pobiera skrypt PHP z folderu `posrednik`.
Usuwa z nich menu, reklamy i skrypty, a wynik oddaje jako prosty HTML po zwykłym http.
Program przechodzi do niego sam, więc wystarczy nacisnąć U i wpisać np. `pl.wikipedia.org`.

![Strona HTTPS otwarta przez pośrednika](docs/posrednik.png)

### Instalacja

1. Wgraj folder `posrednik` na komputer lub serwer z PHP 8.1 lub nowszym, z rozszerzeniami curl, dom, gd, mbstring, iconv i intl.
2. Skopiuj `ustawienia.przyklad.php` jako `ustawienia.php`.
3. Na serwerze w internecie wpisz w `ustawienia.php` własny `klucz` (hasło z liter i cyfr). Pusty klucz oznacza, że pośrednik odpowiada tylko komputerom z sieci lokalnej.
4. Otwórz adres pośrednika w przeglądarce na PC: `http://serwer/posrednik/`, a z hasłem `http://serwer/posrednik/index.php/HASLO/`.
5. [Zbuduj dyskietkę](#budowanie) z tym adresem.

Serwer musi odpowiadać po zwykłym `http://`, bez przekierowania na `https://`.

Hasło jest zapisane na dyskietce i przesyłane bez szyfrowania. Nie używaj go nigdzie indziej i nie rozdawaj dyskietki, na której jest.
Dla innych osób ustaw osobne hasło `goscie` z limitem pobrań (domyślnie 60 na godzinę z jednego adresu IP i 2000 dziennie razem) i zbuduj dla nich drugą dyskietkę.

### Działanie

- Adres `...posrednik/?adres` otwiera dowolną stronę.
- Adres `...posrednik/?s,hasło` szuka w Wikipedii (`?s2,` druga strona wyników, `?sen,` po angielsku).
- Adres `...posrednik/?i,adres` zwraca obrazek w formacie dla układu VDC.
- Długie strony są podzielone na części. Odsyłacz do następnej jest na dole, razem z odsyłaczem do całej strony z menu.
- Strona jest pamiętana 10 minut, więc następna część otwiera się od razu.
- Strony z `<petscii...>` i adresy z listy `bezposrednio` w ustawieniach nie są upraszczane.
- Nie zadziałają strony oparte na JavaScripcie, logowanie i strony, które blokują programy inne niż zwykłe przeglądarki.
- Pośrednik nie otwiera adresów z sieci lokalnej.

| Plik w `posrednik` | Zawartość |
|---|---|
| `index.php` | adresy, dostęp, pamięć podręczna, odpowiedź |
| `Pobieranie.php` | pobieranie strony, limity czasu i rozmiaru |
| `Upraszczanie.php` | zamiana strony na znaczniki przeglądarki, podział na części |
| `Wyszukiwanie.php` | szukanie w Wikipedii, strona z wynikami |
| `Obraz.php` | zamiana obrazka na dane dla VDC |
| `Adres.php`, `Znaki.php` | adresy względne, kodowanie i obce alfabety |
| `ustawienia.przyklad.php` | klucz, polecane strony, wyjątki |

## Budowanie

Potrzebne: PHP, [64tass](https://sourceforge.net/projects/tass64/) i `c1541` z emulatora [VICE](https://vice-emu.sourceforge.io/).

1. Skopiuj `buduj-lokalne.przyklad.php` jako `buduj-lokalne.php`. Wpisz w nim adres swojego pośrednika i, jeśli programów nie ma w PATH, ich ścieżki.
2. Uruchom `php buduj.php`. Powstanie `przegladarka.d64`.

Wszystko można też podać w wierszu poleceń: `php buduj.php [strona startowa] [adres pośrednika] [nazwa dyskietki]`, np.

```
php buduj.php http://jasonek.pl/c128net/ "http://serwer.pl/posrednik/index.php/HASLO/?" moja-dyskietka
```

Ścieżki narzędzi można podać również w zmiennych środowiskowych `TASS` i `C1541`.
Pliki `ustawienia.php`, `buduj-lokalne.php` i dyskietki są w `.gitignore`, bo mogą zawierać hasło.

| Plik w `src` | Zawartość |
|---|---|
| `przegladarka.asm` | mapa pamięci, główna pętla, historia, otwieranie stron |
| `siec.asm` | HTTP i wybór karty, część wspólna |
| `ultimate.asm` | Ultimate: Command Interface |
| `wic64.asm` | WiC64: polecenia TCP przez port użytkownika |
| `adres.asm` | składanie adresów względnych |
| `html.asm` | znaczniki, UTF-8, PETSCII, łamanie wierszy |
| `kolory.asm` | kolory z `<body>` i `<font>`, kolory pasków |
| `duze.asm` | duże litery w `h1` i `<font size>`: składanie z ćwiartek znaków |
| `ekran.asm` | VDC, paski, pomoc |
| `nawigacja.asm` | przewijanie, odsyłacze, wpisywanie adresu i hasła do wyszukania |
| `obraz.asm` | obrazki na pełnym ekranie |
| `bank1.asm` | drugi bank pamięci 64 KB: zakładki, historia i strona zasłonięta obrazkiem |
| `zakladki.asm` | zakładki, zapis na dyskietce, numery odsyłaczy |
| `ustaw.asm` | ustawienia: strona domowa i pośrednik |
| `teksty.asm`, `znaki.asm`, `kodowanie.asm` | napisy, tablice i kształty znaków |

Obrazek na ekran 40 kolumn (`src/ekran40.bin`: bitmapa hires 8000 bajtów, od 8192 kolory) robi `narzedzia-testowe/ekran40.py`.
W programie leży za kodem, gdzie po starcie są bufory, a `ekran40` kopiuje go pod ROM (`$c000`, `$e000`).

## Własne strony dla C128

Wystarczy zwykły plik HTML w UTF-8 na serwerze, który odpowiada po `http://`. Folder `strona/` to gotowy przykład:
`test-znaczniki.html` pokazuje obsługiwane znaczniki, `test-petscii.html` grafikę PETSCII, a `kolory.html` kolory tekstu i tła.
Pełna instrukcja z przykładami, ściągą i ćwiczeniami zaczyna się na stronie `html.html`.

## Pochodzenie

- Obsługa Ultimate II+ (`src/ultimate.asm`) wyrosła z projektu [teletext-pl-c128](https://github.com/jasonj2333/teletext-pl-c128).
  Jest napisana w asemblerze według dokumentacji i źródeł projektów
  [1541ultimate](https://github.com/GideonZ/1541ultimate) (Gideon Zweijtzer) i
  [ultimateii-dos-lib](https://github.com/xlar54/ultimateii-dos-lib) (Scott Hutter, Francesco Sblendorio). Oba są na licencji GNU GPL 3.
- Obsługa WiC64 (`src/wic64.asm`) korzysta z biblioteki [wic64-library](https://github.com/WiC64-Team/wic64-library)
  (Henning Liebenau, licencja BSD 2-Clause, tekst w `licencje/wic64-library.txt`) i ze źródeł
  [wic64-firmware](https://github.com/WiC64-Team/wic64-firmware).
- Zestaw znaczników jest zgodny z przeglądarką karty [TeensyROM](https://github.com/SensoriumEmbedded/TeensyROM) (Travis Smith, licencja MIT).
- `digimax.c` i `userport_dac.c` w `narzedzia-testowe` to zmienione pliki emulatora VICE na licencji GNU GPL 2 lub nowszej. Nie wchodzą w skład programu.

Program powstał z pomocą Claude Code.

## Licencja

Copyright (C) 2026 Jerzy Jasonek

Projekt jest na licencji GNU GPL w wersji 3 (pełny tekst: plik `LICENSE`). Możesz go używać, zmieniać i rozpowszechniać.
Jeśli udostępniasz program albo jego przeróbkę, także jako samą dyskietkę D64, udostępnij też kod źródłowy na tej samej licencji.
Program jest udostępniany bez żadnej gwarancji.

`narzedzia-testowe/digimax.c` i `narzedzia-testowe/userport_dac.c` pozostają na licencji GNU GPL 2 lub nowszej.
