; --- WiC64 (port uzytkownika) -----------------------------------------------------
; Polecenia TCP firmware'u 2.x. Przebieg wymiany bajtow wedlug biblioteki wic64-library
; (Henning Liebenau, licencja BSD 2-Clause, tekst: licencje/wic64-library.txt).
; Zapytanie: "R", polecenie, dlugosc (2 bajty), tresc. Odpowiedz: stan, dlugosc (2 bajty), tresc.
; Kazdy bajt potwierdza impuls FLAG2, a zapis albo odczyt $dd01 sam daje impuls PC2.
; Tresc odpowiedzi czyta wprost "bajt", bez bufora. WiC64 czeka na odbior bajtu 1 sekunde.
; Przerwania sa wlaczone, bo zegar i STOP maja dzialac takze podczas czekania.
W_OTWORZ = $21
W_CZYTAJ = $22
W_PISZ   = $23
W_WERSJA = $26
W_ZAMKNIJ = $2e

; laczy sie z serwerem i wysyla zapytanie. C=1: A = blad
wpolacz lda #0
        sta wbyly
        lda #12                 ; WiC64 moze jeszcze konczyc przerwane polecenie
        sta wprob
        lda #6                  ; 6*256/60 s = 25 s na odpowiedz
        sta wodp
        lda #<wserwer
        ldy #>wserwer
        ldx #W_OTWORZ
        jsr wrozkaz
        bcs wpolk
        jsr wpomin
        bcs wpolk
        ldx wstan
        beq +
        lda #7
        cpx #3                  ; brak polaczenia z siecia
        bne wpolk1
        lda #8
wpolk1  sec
wpolk   rts
+       inc polaczony
        lda #<zapytanie
        ldy #>zapytanie
        ldx #W_PISZ
        jsr wrozkaz_z
        bcs wpolk
        jsr wpomin
        bcs wpolk
        lda wstan
        beq wpolk               ; C=0
        lda #2
        bne wpolk1

; "nazwa:port"
wserwer ldy #0
-       lda uhost,y
        beq +
        jsr wznak
        iny
        bne -
+       lda #':'
        jsr wznak
        lda uport+1
        bne +
        lda uport
        cmp #80
        bne +
        lda #'8'
        jsr wznak
        lda #'0'
        jmp wznak
+       ldy uportp              ; cyfry prosto z adresu
-       iny
        lda adres,y
        cmp #'/'
        beq wnic
        jsr wznak
        jmp -
wnic    rts

; nastepna porcja: do 8 KB. C=1: koniec, "blad" = 0 albo numer bledu
wdoczytaj
        jsr uzegar
        lda ut0
        sta utcisza
        lda ut0+1
        sta utcisza+1
wdocz1  jsr GETIN
        cmp #3
        beq wdstop
        ldx #W_CZYTAJ
        jsr wrozkaz_nic
        bcs wdblad
        lda wstan
        bne wdkon
        lda wile
        ora wile+1
        beq +
        sta wbyly
        clc
        rts
+       lda utcisza             ; na razie nic nie przyszlo
        sta ut0
        lda utcisza+1
        sta ut0+1
        lda wstare              ; starszy firmware nie mowi, ze serwer zamknal polaczenie
        beq +
        lda wbyly
        beq +
        jsr ileminelo
        cmp #180                ; wiec 3 sekundy ciszy po danych to koniec strony
        txa
        sbc #0
        bcs wdend
+       jsr uminelo
        bcc wdocz1
        lda #1
        bne wdbl1
wdstop  lda #5
        bne wdbl1
wdkon   jsr wpomin
        lda wstan
        cmp #4                  ; "TCP connection closed"
        beq wdend
        lda #2
        bne wdbl1
wdblad  ldx #0
        stx polaczony
wdbl1   sta blad
wdend   sec
        rts

wrozlacz
        jsr wpomin              ; reszta porcji
        bcs +
        ldx #W_ZAMKNIJ
        jsr wrozkaz_nic
        bcs +
        jmp wpomin
+       rts

; C=0: WiC64 odpowiada; ustala, czy firmware jest starszy niz 2.1.1
wwykryj lda #30                 ; pol sekundy na pierwszy znak
        sta wczasn
        lda #1
        sta wprob
        sta wodp
        lda #<wnic
        ldy #>wnic
        ldx #W_WERSJA
        jsr wrozkaz
        lda #102
        sta wczasn
        bcs wwykk
        ldx #0
-       lda wile
        ora wile+1
        beq +
        jsr wbajt
        bcs wwykk
        sta wwers,x
        cpx #3
        beq -
        inx
        bne -
+       lda wwers+2
        cmp #1
        lda wwers+1
        sbc #1
        lda wwers
        sbc #2
        lda #0
        rol a
        eor #1
        sta wstare
        clc
wwykk   rts

; X = polecenie bez tresci
wrozkaz_nic
        lda #<wnic
        ldy #>wnic
wrozkaz_z                       ; zwykly czas i trzy proby
        pha
        lda #3
        sta wprob
        lda #1
        sta wodp
        pla
; X = polecenie, A/Y = podprogram wysylajacy tresc przez wznak. C=0: stan w wstan,
; dlugosc tresci odpowiedzi w wile, dalej czyta ja wbajt. C=1: A = 1 (czas) albo 5 (STOP)
wrozkaz stx wpol
        sta wtresc
        sty wtresc+1
        lda #0
        sta wile
        sta wile+1
        sta wdl
        sta wdl+1
        inc wlicz               ; najpierw tylko liczymy znaki
        jsr wtr
        dec wlicz
        tsx
        stx wstos
wrozk1  ldx #32                 ; WiC64 potrzebuje kilku ms po poprzednim poleceniu:
        ldy #0                  ; 20 ms przy 2 MHz
-       dey
        bne -
        dex
        bne -
        lda $dd0d               ; kasuje stare potwierdzenie
        lda $dd02
        ora #4
        sta $dd02
        lda $dd00               ; PA2 wysoko: C128 nadaje
        ora #4
        sta $dd00
        lda #$ff
        sta $dd03
        lda wczasn
        sta wczas
        lda #0
        sta wczas+1
        lda #'R'
        jsr wznak
        lda wpol
        jsr wznak
        lda wdl
        jsr wznak
        lda wdl+1
        jsr wznak
        jsr wtr
        lda #0                  ; zmiana kierunku
        sta $dd03
        sta wczas
        lda wodp
        sta wczas+1
        lda $dd00
        and #$fb
        sta $dd00
        jsr wczek
        bcs wzerw
        lda $dd01
        ldx #0
-       jsr wczek
        bcs wzerw
        lda $dd01
        sta wstan,x             ; stan i dlugosc
        inx
        cpx #3
        bne -
        jmp wzapas
wtr     jmp (wtresc)

; blad przy wysylaniu: wraca prosto do wrozkaz i probuje od poczatku
wprzerw ldx wstos
        txs
        cmp #1
        bne wzerw
        dec wprob
        beq wzerw
        jsr wspocz
        jmp wrozk1
wzerw   ldx #0                  ; odpowiedzi juz nie bedzie
        stx wile
        stx wile+1
wspocz  ldx #0
        stx $dd03
        ldx $dd0d
        sec
        rts

; wysyla A i czeka na potwierdzenie. Zachowuje X i Y.
wznak   pha
        lda wlicz
        bne +
        pla
        sta $dd01
        jsr wczek
        bcs wprzerw
        rts
+       pla
        inc wdl
        bne +
        inc wdl+1
+       rts

; A = bajt tresci odpowiedzi; C=1: A = blad. Zachowuje X i Y.
; WiC64 zdejmuje ostatni bajt z portu juz po 3 ms, wiec odbieramy go od razu, na zapas.
wbajt   lda wile
        eor #1
        ora wile+1
        beq wbajto
        jsr wczek
        bcs wbajtz
        lda wile
        bne +
        dec wile+1
+       dec wile
        lda $dd01
        pha
        jsr wzapas
        bcs +
        pla
        rts
+       sta wbl                 ; zamiast bajtu oddajemy numer bledu
        pla
        lda wbl
        rts
wbajto  sta wile                ; A=0
        lda wost
        clc
        rts
wbajtz  stx wbl
        jsr wzerw
        stx polaczony
        ldx wbl
        rts

; gdy zostal jeden bajt, odbiera go do wost
wzapas  lda wile
        eor #1
        ora wile+1
        clc
        bne +
        jsr wczek
        bcs wbajtz
        lda $dd01
        sta wost
+       rts

; pomija reszte odpowiedzi
wpomin  lda wile
        ora wile+1
        clc
        beq +
        jsr wbajt
        bcc wpomin
+       rts

; czeka na impuls FLAG2 najwyzej "wczas". C=1: A = 1 (minal czas) albo 5 (STOP)
wczek   lda #$10
        bit $dd0d
        bne wczok
        txa
        pha
        tya
        pha
        jsr uzegar
-       lda #$10
        bit $dd0d
        bne wczok2
        jsr GETIN
        cmp #3
        beq wczst
        jsr ileminelo
        cmp wczas
        txa
        sbc wczas+1
        bcc -
        lda #1
        bne +
wczst   lda #5
+       sta wbl
        pla
        tay
        pla
        tax
        lda wbl
        sec
        rts
wczok2  pla
        tay
        pla
        tax
wczok   clc
        rts

; A/X = czas od "uzegar" (mlodszy, starszy bajt), 1/60 s
ileminelo
        sei
        lda $a2
        sec
        sbc ut0
        pha
        lda $a1
        sbc ut0+1
        cli
        tax
        pla
        rts
