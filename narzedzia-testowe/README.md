# Narzędzia testowe

Robocze skrypty używane przy pisaniu przeglądarki. Ścieżki (`/tmp/...`) są wpisane na stałe, więc przed użyciem trzeba je dopasować. Do budowania programu nie są potrzebne.

| Plik | Do czego |
|---|---|
| `digimax.c`, `uci_mock.h` | łatka VICE 3.7.1: udaje Command Interface karty Ultimate i łączy się z serwerem na tym samym komputerze |
| `userport_dac.c`, `wic_mock.h` | łatka VICE 3.7.1: udaje kartę WiC64 (urządzenie portu użytkownika nr 11) według źródeł jej firmware |
| `jazda.py` | uruchamia VICE, naciska klawisze i robi zrzuty ekranu |
| `srv.py`, `router-posrednika.php` | serwery próbne dla emulatora |
| `jedn.php`, `pobierz.php` | testy pośrednika |
| `gen_strona.py` | pierwsza wersja witryny `strona/` z plików projektu teletext-pl-c128; nadpisuje pliki w `strona/` |
| `gen_kolory.py` | strony z przykładami kolorów `strona/kolory*.html` |
| `gen_html.py` | instrukcja HTML dla C128: `strona/html*.html` |
| `petscii_obraz.py`, `dziewczyna.petscii` | zamiana zdjęcia na grafikę PETSCII i gotowy wynik |
| `gry/buduj_gry.py`, `gry/pet.py`, `gry/sceny1.py`, `gry/sceny2.py`, `gry/sceny3.py` | budują witrynę `gry/` (gry na C64 i C128): teksty i rysunki zamieniane na PETSCII |
| `commodore/buduj_commodore.py`, `commodore/sceny.py`, `commodore/podglad.py` | budują witrynę `commodore/` (moje komputery i akcesoria); korzystają z `gry/pet.py` |
| `ekran40.py` | rysunek na ekran 40 kolumn (`src/ekran40.bin`) |

`digimax.c` i `userport_dac.c` to zmienione w 2026 roku pliki emulatora VICE (autor: Marco van den Heuvel) na licencji GNU GPL w wersji 2 lub nowszej.
Nie wchodzą w skład programu na C128.
