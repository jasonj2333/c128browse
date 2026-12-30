; --- Ultimate II+ (Command Interface) -------------------------------------------
; Strona jest czytana strumieniem, po bajcie, wiec jej dlugosc nie jest ograniczona.
U_STAN  = $df1c                 ; stan (odczyt), sterowanie (zapis)
U_POLEC = $df1d                 ; bajty polecenia (zapis)
U_IDENT = $df1d                 ; znak rozpoznawczy (odczyt)
U_DANE  = $df1e
U_STATUS = $df1f
U_ZNAK  = $c9

; bledy: 1 minal czas, 2 blad sieci, 3 brak karty, 4 zly adres, 5 STOP, 6 nie ma takiego serwera

; laczy sie z serwerem z "adres" i wysyla zapytanie. C=1: A = blad
polacz  lda #0
        sta polaczony
        sta blad
        sta cofn
        sta kodhttp
        lda U_IDENT
        cmp #U_ZNAK
        bne ubrak
        lda U_STAN              ; przerwij to, co zostalo po poprzednim programie
        and #$30
        beq +
        lda #4
        sta U_STAN
+       lda #8
        sta U_STAN
        lda #$35
        ldx #0
        jsr uczekaj
        bcc +
ubrak   lda #3
        sec
        rts
+       jsr urozbierz
        bcc +
        lda #4
        rts
+       ldx #3                  ; polaczenie TCP: port, nazwa serwera, 0
        ldy #7
        jsr upolec
        lda uport
        sta U_POLEC
        lda uport+1
        sta U_POLEC
        ldx #0
-       lda uhost,x
        sta U_POLEC
        beq +
        inx
        bne -
+       jsr uwykonaj
        bcs uczasm
        lda U_DANE
        sta ugniazdo
        jsr upotwierdz
        bcc +
        lda ustat+1             ; 84 = nieznana nazwa
        cmp #'4'
        bne usiec
        lda #6
        rts                     ; C=1
+       inc polaczony

        ldx #3                  ; zapis do gniazda
        ldy #$11
        jsr upolec
        lda ugniazdo
        sta U_POLEC
        ldx #0
        jsr uwyslij             ; GET
        ldy usciezka
-       lda adres,y
        beq +
        sta U_POLEC
        iny
        bne -
+       jsr uwyslij             ; HTTP/1.0, Host:
        ldy #0
-       lda uhost,y
        beq +
        sta U_POLEC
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
        sta U_POLEC
        iny
        bne -
ubezp   jsr uwyslij             ; koniec naglowkow
        jsr uwykonaj
        bcs uczasm
        jsr uoproznij
        bcs usiec
        rts
uczasm  lda #1
        sec
        rts
usiec   lda #2
        sec
        rts

; X = cel, Y = numer polecenia
upolec  stx U_POLEC
        sty U_POLEC
        rts

uwyslij lda uteksty,x           ; kolejny fragment zapytania od X
        beq +
        sta U_POLEC
        inx
        bne uwyslij
+       inx
        rts

; C=0: A = nastepny bajt odpowiedzi serwera. Na koncu danych wraca prosto do
; miejsca zapamietanego przez "ustaw_koniec", tak jakby skonczyl sie tamten podprogram.
; Zachowuje X i Y.
bajt    lda cofn
        bne bajtc
bajt1   bit U_STAN
        bpl bajt2
        lda U_DANE
        rts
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

; nastepna porcja z gniazda: do 512 bajtow. C=1: koniec, "blad" = 0 albo numer bledu
udoczytaj
        jsr upotwierdz          ; poprzednia porcja jest juz przeczytana
        jsr uzegar
        lda ut0
        sta utcisza
        lda ut0+1
        sta utcisza+1
uodcz   jsr GETIN
        cmp #3
        beq ustop
        ldx #3
        ldy #$10
        jsr upolec
        lda ugniazdo
        sta U_POLEC
        lda #<512
        sta U_POLEC
        lda #>512
        sta U_POLEC
        jsr uwykonaj
        bcs uczas2
        lda U_DANE              ; dlugosc; $ffff = na razie nic
        sta tmp
        lda U_DANE
        cmp #$ff
        beq unic
        ora tmp
        beq unic
        clc
        rts
unic    jsr upotwierdz
        bcs usiec2
        lda ustat+1             ; 01 = serwer zamknal polaczenie
        cmp #'1'
        beq ukon
        lda utcisza
        sta ut0
        lda utcisza+1
        sta ut0+1
        jsr uminelo
        bcc uodcz
uczas2  lda #1
        bne ublad
usiec2  lda #2
        bne ublad
ustop   lda #5
ublad   sta blad
ukon    sec
        rts

rozlacz lda polaczony
        beq ukonr
        lda #0
        sta polaczony
        jsr uoproznij
        ldx #3
        ldy #9
        jsr upolec
        lda ugniazdo
        sta U_POLEC
        jsr uwykonaj
        bcs ukonr
; pomija reszte danych i potwierdza odbior
uoproznij
        bit U_STAN
        bpl upotwierdz
        lda U_DANE
        jmp uoproznij

; czeka na stan karty: A = maska, X = wartosc; C=1: minal czas
uczekaj sta umaska
        stx uwart
        jsr uzegar
-       lda U_STAN
        and umaska
        cmp uwart
        beq +
        jsr uminelo
        bcc -
        lda #4                  ; przerwij polecenie
        sta U_STAN
        rts
+       clc
ukonr   rts

uwykonaj
        lda #1
        sta U_STAN
        lda U_STAN
        and #8
        beq +
        sta U_STAN              ; skasuj blad
        sec
        rts
+       lda #$20
        tax
        bne uczekaj

; odczytuje status do ustat (2 znaki) i potwierdza odbior; C=1: status bledu
upotwierdz
        lda #'0'
        sta ustat
        ldx #0
-       bit U_STAN
        bvc +
        lda U_STATUS
        cpx #2
        bcs -
        sta ustat,x
        inx
        bne -
+       lda #2
        sta U_STAN
        lda #$32
        ldx #0
        jsr uczekaj
        bcs ukonr
        lda ustat
        cmp #'0'+1              ; C=1 dla 1x i wiekszych
        rts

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
