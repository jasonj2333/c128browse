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
| `petscii_obraz.py`, `dziewczyna.petscii` | zamiana zdjęcia na grafikę PETSCII i gotowy wynik |
| `ekran40.py` | rysunek na ekran 40 kolumn (`src/ekran40.bin`) |

`digimax.c` i `userport_dac.c` to zmienione w 2026 roku pliki emulatora VICE (autor: Marco van den Heuvel) na licencji GNU GPL w wersji 2 lub nowszej.
Nie wchodzą w skład programu na C128.
