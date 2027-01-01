; --- teksty ---------------------------------------------------------------------
        .include "znaki.asm"
t_start .text ADRES_START, 0
        .cerror * - t_start > UST_POS, "za dlugi adres strony startowej"
t_posred .text POSREDNIK, 0
        .cerror * - t_posred < 9 || * - t_posred > 121, "zla dlugosc adresu posrednika"
        .enc "ekr"
t_kart      .text "   U2+ WiC64"             ; wskaznik karty, po 6 znakow
t_szukam    .text "Szukam karty sieciowej...", $ff
t_laczeu    .text "Łączę się przez Ultimate... (STOP przerywa)", $ff
t_laczew    .text "Łączę się przez WiC64... (STOP przerywa)", $ff
t_pobieram  .text "Pobieram stronę... (STOP przerywa)", $ff
t_uszk      .text "Błąd", $ff
t_czas      .text "Serwer nie odpowiada (minął czas).", $ff
t_siec      .text "Błąd połączenia: serwer odmówił albo nie mówi po HTTP.", $ff
t_brakk     .text "Nie widzę WiC64 ani Ultimate (włącz Command Interface w jej ustawieniach).", $ff
t_zlyadr    .text "Nieprawidłowy adres.", $ff
t_stop      .text "Przerwano.", $ff
t_host      .text "Nie ma takiego serwera albo karta nie ma sieci.", $ff
t_wicsrv    .text "WiC64 nie połączył się z tym serwerem (sprawdź adres).", $ff
t_wicsiec   .text "WiC64 nie ma połączenia z Wi-Fi.", $ff
t_brakw     .text "Nie widzę karty WiC64.", $ff
t_brakuc    .text "Nie widzę Ultimate (włącz Command Interface w ustawieniach karty).", $ff
t_https     .text "Ten adres HTTPS jest za długi.", $ff
t_petla     .text "Serwer bez końca przenosi pod inny adres.", $ff
t_typ       .text "To nie jest strona ani tekst, więc nie da się tego pokazać.", $ff
t_przerwane .text "Strona niepełna: pobieranie zostało przerwane.", $ff
t_nieobsl   .text "Tego rodzaju odsyłacza nie obsługuję.", $ff
t_poczatek  .text "To początek historii.", $ff
t_ostatnia  .text "To ostatnia część strony.", $ff
t_pierwsza  .text "To pierwsza część strony.", $ff
t_wiersz    .text "Wiersz ", $ff
t_czesc     .text "  część ", $ff
t_dalej     .text " (N: dalej)", $ff
t_kod       .text "  kod ", $ff
t_klaw      .text "U adres S szukaj Z zakładki ? pomoc", $ff
t_klawisz   .text "Naciśnij klawisz, żeby wrócić do strony.", $ff
t_punkt     .text " * ", $ff
t_pomoc
        .text "PRZEGLĄDARKA C128 - KLAWISZE", $ff
        .byte $ff
        .text "Kursor w dół, w górę       przewijanie o wiersz", $ff
        .text "Spacja albo F7, F1         następny, poprzedni ekran", $ff
        .text "HOME, CLR                  początek, koniec", $ff
        .byte $ff
        .text "Numer i RETURN             otwórz odsyłacz o tym numerze", $ff
        .text "Kursor w prawo, w lewo     zaznacz następny, poprzedni odsyłacz", $ff
        .text "RETURN                     otwórz zaznaczony odsyłacz (z obrazka: wróć)", $ff
        .text "B, DEL albo strzałka       wstecz", $ff
        .byte $ff
        .text "U                          wpisz adres (CLR kasuje, ESC rezygnuje)", $ff
        .text "S                          szukaj w Wikipedii (ą ć: C= i litera, ź: C= i X)", $ff
        .text "H, R                       strona startowa, pobierz ponownie", $ff
        .text "STOP                       przerwij pobieranie", $ff
        .text "D                          dodaj stronę do zakładek (zapis na dyskietce)", $ff
        .text "Z, K                       lista zakładek, usuń zaznaczoną na liście", $ff
        .text "L                          pokaż albo ukryj numery odsyłaczy", $ff
        .text "F                          szerokość strony: 80 albo 40 kolumn", $ff
        .text "N, P                       następna, poprzednia część długiej strony", $ff
        .text "W, A                       karta sieciowa, ustawienia (strona domowa itp.)", $ff
        .text "X                          koniec (reset C128)", $ff
        .text "Strony https://, obrazki i wyszukiwanie obsługuje pośrednik na serwerze.", $ff
t_ustaw
        .text "USTAWIENIA", $ff
        .byte $ff
        .text "1  Strona domowa (klawisz H i start programu)", $ff
        .byte $fe
        .byte $ff
        .text "2  Adres pośrednika", $ff
        .byte $fe
        .byte $ff
        .text "3  Hasło pośrednika", $ff
        .byte $fe
        .byte $ff
        .text "4  Ustaw pokazaną stronę jako domową", $ff
        .text "5  Przywróć adresy, z którymi zbudowano tę dyskietkę", $ff
        .byte $ff
        .text "Pośrednik to program na serwerze. Otwiera strony https:// i obrazki,", $ff
        .text "szuka też w Wikipedii. Jego adres musi zaczynać się od http://.", $ff
        .text "Ustawienia zapisują się na dyskietce w pliku USTAWIENIA.", $ff
        .byte $fd
t_ustkl     .text "Naciśnij 1-5 albo ESC, żeby wrócić do strony.", $ff
t_ustzap    .text "Zapisuję ustawienia na dyskietce...", $ff
t_ustok     .text "Zapisane. Naciśnij 1-5 albo ESC, żeby wrócić do strony.", $ff
t_ustcz     .text "Czytam ustawienia z dyskietki...", $ff
t_ustbrak   .text "(bez hasła)", $ff
t_usthttp   .text "Adres pośrednika musi zaczynać się od http://.", $ff
t_ustdl     .text "Ten adres jest za długi.", $ff
t_ustzn     .text "W haśle mogą być tylko litery (bez polskich), cyfry, minus i podkreślenie.", $ff
t_ustzakl   .text "Tej strony nie da się ustawić jako domowej.", $ff
t_e1        .text "Szukaj w Wikipedii: ", $ff
t_e2        .text "Strona domowa: ", $ff
t_e3        .text "Adres pośrednika: ", $ff
t_e4        .text "Hasło pośrednika: ", $ff
t_nr        .text "Odsyłacz numer: ", $ff
t_obraz     .text "[Obraz", $ff
t_obrpob    .text "Pobieram obrazek... (STOP przerywa, potem dowolny klawisz wraca)", $ff
t_obrzly    .text "Nie da się pokazać tego obrazka, kod ", $ff
OBRZLYDL = * - t_obrzly - 1
t_obrucz    .text "Obrazek niepełny: pobieranie zostało przerwane.", $ff
t_nropis    .text "RETURN otwiera, DEL kasuje, ESC rezygnuje", $ff
t_nrzly     .text "W tej części strony nie ma odsyłacza o tym numerze.", $ff
t_ztytul    .text "Zakładki", $ff
t_zpusto    .text "Nie ma jeszcze żadnej zakładki. Otwórz stronę i naciśnij D, żeby ją dodać.", $ff
t_zopis     .text "Wpisz numer i RETURN, żeby otworzyć stronę. K usuwa zaznaczoną zakładkę.", $ff
t_zczyt     .text "Czytam zakładki z dyskietki...", $ff
t_kczyt     .text "Sprawdzam na dyskietce, którą kartę wybrać...", $ff
t_kzapis    .text "Zapisuję wybór karty na dyskietce...", $ff
t_zzapis    .text "Zapisuję zakładki na dyskietce...", $ff
t_zdodano   .text "Strona dodana do zakładek. Z pokazuje listę.", $ff
t_zjest     .text "Ta strona jest już w zakładkach.", $ff
t_zpelno    .text "Jest już 16 zakładek. Usuń jakąś: Z, zaznacz ją i naciśnij K.", $ff
t_zdlugi    .text "Ten adres jest za długi na zakładkę.", $ff
t_zwybierz  .text "Najpierw zaznacz zakładkę kursorem w prawo.", $ff
t_zpytaj    .text "Usunąć zaznaczoną zakładkę? T = tak, inny klawisz = nie", $ff
t_zformat   .text "Plik ZAKLADKI na tej dyskietce ma nieznany format.", $ff
t_zniewcz   .text "Błąd odczytu z dyskietki:", $ff
t_zniezap   .text "Błąd zapisu na dyskietce:", $ff
t_dbrak     .text "stacja nie odpowiada", $ff
t_dochr     .text "dyskietka jest zabezpieczona", $ff
t_dpelna    .text "brak miejsca na dyskietce", $ff
t_dkod      .text "błąd stacji nr ", $ff
        .enc "asc"
