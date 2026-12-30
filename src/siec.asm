; --- siec: czesc wspolna dla obu kart -------------------------------------------
; Strona jest czytana strumieniem, po bajcie, wiec jej dlugosc nie jest ograniczona.
; Kazda karta ma swoj plik (ultimate.asm, wic64.asm) z tymi samymi czynnosciami:
; polaczenie z wyslaniem zapytania, nastepna porcja danych, rozlaczenie.
K_ULT   = 1                     ; wartosci zmiennej "karta"; 0 = jeszcze nieznana
K_WIC   = $80

; bledy: 1 minal czas, 2 blad sieci, 3 brak karty, 4 zly adres, 5 STOP, 6 nie ma takiego serwera,
; 7 WiC64 nie polaczyl sie z serwerem, 8 WiC64 nie ma Wi-Fi

; laczy sie z serwerem z "adres" i wysyla zapytanie. C=1: A = blad
polacz  lda #0
        sta polaczony
        sta blad
        sta cofn
        sta kodhttp
        sta wile
        sta wile+1
        lda karta
        bne +
        jsr wybierz_karte
        bcc +
        lda #3
        rts
+       jsr urozbierz
        bcc +
        lda #4
        rts
+       bit karta
        bmi +
        #kom t_laczeu, SZARY
        jmp upolacz
+       #kom t_laczew, SZARY
        jmp wpolacz

; Ultimate widac od razu, a WiC64 trzeba zapytac. Gdy sa obie karty, decyduje wybor
; klawiszem W, zapamietany na dyskietce razem z zakladkami. C=1: nie ma zadnej
wybierz_karte
        #kom t_szukam, SZARY
        jsr wwykryj
        lda #0
        rol a                   ; 1 = nie ma WiC64
        ldx U_IDENT
        cpx #U_ZNAK
        beq +
        lsr a                   ; tylko WiC64 albo nic
        bcs wybk
        lda #K_WIC
        bne wybu
+       lsr a
        bcs wybult
        jsr zakl_wczytaj_k
        lda zapkarta
        cmp #ZWERSJAW
        bne wybult
        lda #K_WIC
        bne wybu
wybult  lda #K_ULT
wybu    sta karta
        clc
wybk    rts

; klawisz W: druga karta
zmien_karte
        bit karta
        bpl +
        lda U_IDENT
        cmp #U_ZNAK
        beq zmku
        #kom t_brakuc, CZERW
        rts
+       #kom t_szukam, SZARY
        jsr wwykryj
        lda #K_WIC
        bcc zmk
        #kom t_brakw, CZERW
        rts
zmku    lda #K_ULT
zmk     sta karta
        jsr zakl_wczytaj_k        ; wybor jest w pliku zakladek
        bcs wybk
        ldx #ZWERSJA
        bit karta
        bpl +
        ldx #ZWERSJAW
+       stx zapkarta
        #kom t_kzapis, SZARY
        jsr zakl_zapisz_k
        bcs wybk
        jmp odswiez

; wysyla zapytanie HTTP znak po znaku przez "uznak"
zapytanie
        ldx #0
        jsr uwyslij             ; GET
        ldy usciezka
-       lda adres,y
        beq +
        jsr uznak
        iny
        bne -
+       jsr uwyslij             ; HTTP/1.0, Host:
        ldy #0
-       lda uhost,y
        beq +
        jsr uznak
        iny
        bne -
+       lda uport+1             ; port inny niz 80 nalezy do nazwy serwera
        bne +
        lda uport
        cmp #80
        beq ubezp
+       ldy uportp
-       lda adres,y
        cmp #'/'
        beq ubezp
        jsr uznak
        iny
        bne -
ubezp                           ; koniec naglowkow

uwyslij lda uteksty,x           ; kolejny fragment zapytania od X
        beq +
        jsr uznak
        inx
        bne uwyslij
+       inx
        rts

; A = bajt zapytania. Zachowuje X i Y.
uznak   bit karta
        bmi +
        sta U_POLEC
        rts
+       jmp wznak

; C=0: A = nastepny bajt odpowiedzi serwera. Na koncu danych wraca prosto do
; miejsca zapamietanego przez "ustaw_koniec", tak jakby skonczyl sie tamten podprogram.
; Zachowuje X i Y.
bajt    lda cofn
        bne bajtc
bajt1   bit karta
        bmi bajtw
        bit U_STAN
        bpl bajt2
        lda U_DANE
        rts
bajtw   lda wile                ; WiC64: bajty prosto z portu
        ora wile+1
        beq bajt2
        jsr wbajt
        bcs bajtb
        rts
bajtb   sta blad
        bcs bajtk
bajtc   lda #0
        sta cofn
        lda cofnij
        rts
bajt2   txa
        pha
        tya
        pha
        jsr udoczytaj
        bcs bajtk
        pla
        tay
        pla
        tax
        jmp bajt1
bajtk   ldx stos
        txs
        jmp (w_koniec)

; A = bajt do ponownego odczytania
cofnij_bajt
        sta cofnij
        inc cofn
        rts

; nastepna porcja danych. C=1: koniec, "blad" = 0 albo numer bledu
udoczytaj
        bit karta
        bpl +
        jmp wdoczytaj
+       jmp udoczyt

rozlacz lda polaczony
        beq urozk
        lda #0
        sta polaczony
        bit karta
        bmi +
        jmp urozlacz
+       jmp wrozlacz
urozk   rts

uzegar  sei                     ; zegar KERNAL-a, 1/60 s
        lda $a2
        sta ut0
        lda $a1
        sta ut0+1
        cli
        rts
uminelo sei                     ; C=1: minelo co najmniej 4*256/60 s = 17 s
        lda $a2
        sec
        sbc ut0
        lda $a1
        sbc ut0+1
        cli
        cmp #4
        rts

; rozklada "adres" (zawsze http://nazwa[:port]/...) na uhost, uport i usciezka; C=1: zly adres
urozbierz
        lda #80
        sta uport
        lda #0
        sta uport+1
        ldx #7
        ldy #0
-       lda adres,x
        beq urzle
        cmp #'/'
        beq urkon
        cmp #':'
        beq urport
        sta uhost,y
        inx
        iny
        cpy #127
        bne -
urzle   sec
        rts
urport  stx uportp
        lda #0
        sta uport
urcyfra inx
        lda adres,x
        beq urzle
        cmp #'/'
        beq urkon
        sec
        sbc #'0'
        bcc urzle
        cmp #10
        bcs urzle
        pha
        lda uport               ; uport = uport*10 + cyfra
        sta tmp
        lda uport+1
        sta tmp2
        jsr urazy2
        jsr urazy2
        lda uport
        clc
        adc tmp
        sta uport
        lda uport+1
        adc tmp2
        sta uport+1
        jsr urazy2
        pla
        clc
        adc uport
        sta uport
        bcc urcyfra
        inc uport+1
        bne urcyfra
urkon   lda #0
        sta uhost,y
        stx usciezka
        cpy #1                  ; pusta nazwa: C=0, wiec odwracamy C
        rol a
        eor #1
        lsr a
        rts
urazy2  asl uport
        rol uport+1
        rts

; --- naglowki odpowiedzi ----------------------------------------------------------
; kodhttp, typ i ewentualnie "nowy" (dokad przenosi Location). C=1: A = blad
naglowki
        lda #0
        sta nowy
        lda #1
        sta typ                 ; bez Content-Type uznajemy za HTML
        lda #<nagkon
        ldy #>nagkon
        jsr ustaw_koniec
        ldy #0                  ; "HTTP/1.1 200 OK"
-       jsr bajt
        cmp #' '
        beq +
        iny
        cpy #12
        bne -
        lda #2                  ; to nie jest odpowiedz HTTP
        sec
        rts
+       ldy #0
-       jsr bajt
        sta kodhttp,y
        iny
        cpy #3
        bne -
        jsr dokonca
nagl1   ldy #0                  ; nazwa naglowka malymi literami
-       jsr bajt
        cmp #13
        beq -
        cmp #10
        beq nagl2
        cmp #':'
        beq nagl3
        jsr mala
        cpy #15
        bcs -
        sta hwart,y
        iny
        bne -
nagl2   cpy #0
        bne nagl1
        clc                     ; pusty wiersz: dalej jest tresc
        rts
nagl3   lda #0
        sta hwart,y
        ldx #n_loc-n_nagl
        jsr porhw
        beq nagloc
        ldx #n_typ-n_nagl
        jsr porhw
        beq nagtyp
naglp   jsr dokonca
        jmp nagl1
nagkon  lda blad                ; koniec danych w naglowkach
        bne +
        lda #2
+       sec
        rts

nagloc  jsr czytaj_wart         ; adres trafia do href, a stad wzgledem biezacego do "nowy"
        lda #<href
        sta zr
        lda #>href
        sta zr+1
        ldx #0                  ; na https:// nie da sie przejsc, wiec zapamietujemy go doslownie
-       lda href,x
        cmp t_httpsa,x
        bne +
        inx
        cpx #8
        bne -
        ldx #0
-       lda href,x
        sta nowy,x
        beq nagl1
        inx
        bne -
+       jsr rozwin
        jmp nagl1

nagtyp  jsr czytaj_wart
        ldx #2
-       lda href,x              ; "text/..."
        cmp n_text,x
        bne nagt0
        dex
        bpl -
        lda href+5
        ldx #2
        cmp #'p'                ; text/plain
        beq +
        dex
+       stx typ
        jmp nagl1
nagt0   lda href+12             ; application/xhtml+xml
        cmp #'x'
        beq +
        lda #0
        sta typ
+       jmp nagl1

; wartosc naglowka do href, bez spacji na poczatku; konczy na koncu wiersza
czytaj_wart
        ldy #0
-       jsr bajt
        cmp #13
        beq -
        cmp #10
        beq +
        cmp #' '
        bne czw1
        cpy #0
        beq -
czw1    cpy #250
        bcs -
        sta href,y
        iny
        bne -
+       lda #0
        sta href,y
        rts

dokonca jsr bajt
        cmp #10
        bne dokonca
        rts

porhw   ldy #0
-       lda n_nagl,x
        cmp hwart,y
        bne +
        inx
        iny
        cmp #0
        bne -
+       rts

; A/Y = dokad przejsc, gdy dane sie skoncza. Wywolywac jako pierwsze w podprogramie.
ustaw_koniec
        sta w_koniec
        sty w_koniec+1
        tsx
        inx                     ; bez adresu powrotu z tego podprogramu
        inx
        stx stos
        rts

mala    cmp #'A'
        bcc +
        cmp #'Z'+1
        bcs +
        ora #$20
+       rts

w_koniec .word 0
uportp  .byte 0
uteksty .text "GET ", 0
        .text " HTTP/1.0", 13, 10, "Host: ", 0
        .text 13, 10, "User-Agent: PrzegladarkaC128/0.1", 13, 10, "Accept: text/html, text/plain"
        .text 13, 10, "Connection: close", 13, 10, 13, 10, 0
n_nagl
n_loc   .text "location", 0
n_typ   .text "content-type", 0
n_text  .text "text/"
t_httpsa .text "https://"
