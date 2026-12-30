; --- teksty ---------------------------------------------------------------------
        .include "znaki.asm"
t_start .text ADRES_START, 0
t_posred .text POSREDNIK
POSDL   = * - t_posred
        .cerror POSDL < 8 || POSDL > 120, "zla dlugosc adresu posrednika"
        .enc "ekr"
t_lacze     .text "Łączę się... (STOP przerywa)", $ff
t_pobieram  .text "Pobieram stronę... (STOP przerywa)", $ff
t_uszk      .text "Błąd", $ff
t_czas      .text "Serwer nie odpowiada (minął czas).", $ff
t_siec      .text "Błąd połączenia: serwer odmówił albo nie mówi po HTTP.", $ff
t_brakk     .text "Brak Ultimate II+ albo wyłączony Command Interface w ustawieniach karty.", $ff
t_zlyadr    .text "Nieprawidłowy adres.", $ff
t_stop      .text "Przerwano.", $ff
t_host      .text "Nie ma takiego serwera albo karta nie ma sieci.", $ff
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
t_klaw      .text "U adres  Z zakładki  B wstecz  ? pomoc", $ff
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
        .text "RETURN                     otwórz zaznaczony odsyłacz", $ff
        .text "B, DEL albo strzałka       wstecz", $ff
        .byte $ff
        .text "U                          wpisz adres (CLR kasuje, ESC rezygnuje)", $ff
        .text "H                          strona startowa", $ff
        .text "R                          pobierz ponownie", $ff
        .text "STOP                       przerwij pobieranie", $ff
        .text "D                          dodaj stronę do zakładek (zapis na dyskietce)", $ff
        .text "Z                          lista zakładek", $ff
        .text "K                          usuń zakładkę zaznaczoną na liście", $ff
        .text "L                          pokaż albo ukryj numery odsyłaczy", $ff
        .text "F                          szerokość strony: 80 albo 40 kolumn", $ff
        .text "N, P                       następna, poprzednia część długiej strony", $ff
        .text "X                          koniec (reset C128)", $ff
        .text "Strony https:// otwiera pośrednik, czyli skrypt na serwerze.", $ff
t_nr        .text "Odsyłacz numer: ", $ff
t_nropis    .text "RETURN otwiera, DEL kasuje, ESC rezygnuje", $ff
t_nrzly     .text "W tej części strony nie ma odsyłacza o tym numerze.", $ff
t_ztytul    .text "Zakładki", $ff
t_zpusto    .text "Nie ma jeszcze żadnej zakładki. Otwórz stronę i naciśnij D, żeby ją dodać.", $ff
t_zopis     .text "Wpisz numer i RETURN, żeby otworzyć stronę. K usuwa zaznaczoną zakładkę.", $ff
t_zczyt     .text "Czytam zakładki z dyskietki...", $ff
t_zzapis    .text "Zapisuję zakładki na dyskietce...", $ff
t_zdodano   .text "Strona dodana do zakładek. Z pokazuje listę.", $ff
t_zjest     .text "Ta strona jest już w zakładkach.", $ff
t_zpelno    .text "Jest już 16 zakładek. Usuń jakąś: Z, zaznacz ją i naciśnij K.", $ff
t_zdlugi    .text "Ten adres jest za długi na zakładkę.", $ff
t_zwybierz  .text "Najpierw zaznacz zakładkę kursorem w prawo.", $ff
t_zpytaj    .text "Usunąć zaznaczoną zakładkę? T = tak, inny klawisz = nie", $ff
t_zformat   .text "Plik ZAKLADKI na tej dyskietce ma nieznany format.", $ff
t_zniewcz   .text "Nie mogę odczytać zakładek:", $ff
t_zniezap   .text "Nie udało się zapisać zakładek:", $ff
t_dbrak     .text "stacja nie odpowiada", $ff
t_dochr     .text "dyskietka jest zabezpieczona", $ff
t_dpelna    .text "brak miejsca na dyskietce", $ff
t_dkod      .text "błąd stacji nr ", $ff
        .enc "asc"
