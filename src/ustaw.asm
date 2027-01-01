; --- ustawienia ---------------------------------------------------------------------
; Klawisz A: strona domowa, adres posrednika i jego haslo. Zapis w pliku SEQ "USTAWIENIA":
; bajt wersji i trzy teksty zakonczone zerem. Gdy pliku nie ma, zostaja adresy z budowania (teksty.asm).
UST_DOM = 0                     ; miejsca w buforze "ust"
UST_POS = 128                   ; bez hasla, zakonczony "/"
UST_HAS = 216
UST_POSM = 80                   ; najwieksze dlugosci
UST_HASM = 28                   ; razem z "index.php/" i "/?" najwyzej 120 znakow
USTWER  = 1

; na poczatku programu: adresy z budowania, a potem te z dyskietki
ust_start
        jsr ust_domysl
        jsr wolno
        #kom t_ustcz, SZARY
        jsr dysk_otworz
        bcs ustk
        lda #UNR-un_r
        ldx #<un_r
        ldy #>un_r
        jsr plik
        bcs ustk
        lda dyskkod             ; 62 = nie ma pliku
        cmp #20
        bcs ustk
        ldx #2
        jsr CHKIN
        jsr CHRIN
        cmp #USTWER
        bne ustk
        lda #UST_DOM
        ldx #UST_POS-1
        jsr czytpole
        lda #UST_POS
        ldx #UST_POS+UST_POSM
        jsr czytpole
        jsr READST              ; plik urwany: zostaja adresy z budowania
        bne ustk
        lda #UST_HAS
        ldx #UST_HAS+UST_HASM
        jsr czytpole
        lda rek+UST_DOM
        beq ustk
        lda rek+UST_POS
        beq ustk
        ldx #0
-       lda rek,x
        sta ust,x
        inx
        bne -
        jsr ust_zloz
ustk    jmp dysk_zamknij

ust_domysl
        ldx #0
-       lda t_start,x
        sta ust+UST_DOM,x
        beq +
        inx
        bne -
+       stx ust+UST_HAS
        lda #0
        sta ust+UST_HAS
        tax
-       lda t_posred,x
        sta nowy,x
        beq ust_posr
        inx
        bne -
; "nowy" = adres posrednika, takze z haslem (.../index.php/haslo/?) -> ust+UST_POS i UST_HAS.
; C=1: A = 0 za dlugi, 1 nie zaczyna sie od http://
ust_posr
        ldx #0                  ; bez znaku zapytania na koncu
-       lda nowy,x
        beq +
        cmp #'?'
        beq +
        inx
        bne -
+       lda #0
        sta nowy,x
        ldx #4                  ; "https"
-       lda nowy,x
        jsr mala
        cmp t_httpsa,x
        bne +
        dex
        bpl -
        lda #1
        sec
        rts
+       jsr popraw_adres
        ldx #0
-       lda nowy,x
        beq +
        inx
        bne -
+       lda nowy-1,x
        cmp #'/'
        beq +
        lda #'/'
        sta nowy,x
        lda #0
        sta nowy+1,x
+       ldx #7                  ; szukamy "/index.php/"
ustp1   stx w1
        ldy #0
-       lda nowy,x
        beq ustp3
        cmp t_index,y
        bne ustpd
        inx
        iny
        cpy #INDEXDL
        bne -
        ldy #0                  ; dalej jest haslo
        lda nowy,x
        beq ustp2
-       lda nowy,x
        beq +
        cmp #'/'
        beq +
        cpy #UST_HASM
        bcs ustdl
        sta ust+UST_HAS,y
        inx
        iny
        bne -
+       lda #0
        sta ust+UST_HAS,y
ustp2   ldx w1
        lda #0
        sta nowy+1,x
        jmp ustp3
ustpd   ldx w1
        inx
        bne ustp1
ustp3   ldx #0
-       lda nowy,x
        beq +
        inx
        bne -
+       cpx #UST_POSM+1
        bcs ustdl
-       lda nowy,x
        sta ust+UST_POS,x
        dex
        bpl -
; sklada z tych dwoch czesci caly adres w "posr"
ust_zloz
        ldx #0
-       lda ust+UST_POS,x
        beq +
        sta posr,x
        inx
        bne -
+       lda ust+UST_HAS
        beq ustz2
        ldy #1                  ; "/" juz jest
-       lda t_index,y
        sta posr,x
        inx
        iny
        cpy #INDEXDL
        bne -
        ldy #0
-       lda ust+UST_HAS,y
        beq +
        sta posr,x
        inx
        iny
        bne -
+       lda #'/'
        sta posr,x
        inx
ustz2   lda #'?'
        sta posr,x
        inx
        stx posdl
        clc
        rts
ustdl   lda #0
        sec
        rts
t_index .text "/index.php/"
INDEXDL = * - t_index

; --- ekran ustawien, strona zostaje w pamieci jak przy pomocy ---
ustawienia
        lda ktlo
        pha
        lda #0
        jsr pomtlo
        jsr ust_rysuj
        #kom t_ustkl, ZOLTY
ustpyt  jsr klawisz
        cmp #'1'
        bcc ustinne
        cmp #'4'
        beq ustbiez
        bcs ustcz5
        tax                     ; 1-3: wpisywanie
        pla
        sta ktlo                ; kolor strony wraca po zakonczeniu
        sta usttlo
        lda #0
        sta ktlo
        txa
        sec
        sbc #'1'-2
        sta edszuk
        tax
        lda ust_poz-2,x
        tax
        ldy #0
-       lda ust,x
        sta nowy,y
        beq +
        inx
        iny
        bne -
+       jmp edrys
ustcz5  cmp #'5'
        bne ustinne
        jsr ust_domysl
        jmp ustzap
ustinne cmp #27
        beq ustwyj
        cmp #3
        beq ustwyj
        cmp #13
        beq ustwyj
        cmp #$41                ; A
        bne ustpyt
ustwyj  pla
        jsr pomtlo
        jsr rysuj
        jmp stan
ust_poz .byte UST_DOM, UST_POS, UST_HAS

ustbiez lda adres               ; 4: pokazana strona
        beq ustbz
        cmp #'!'
        beq ustbz
        ldx #0
-       lda adres,x
        beq +
        inx
        bne -
+       cpx #UST_POS
        bcs ustbz
-       lda adres,x
        sta ust+UST_DOM,x
        dex
        bpl -
        bmi ustzap
ustbz   #kom t_ustzakl, CZERW
        jmp ustpyt

; zapisuje i pokazuje na nowo
ustzap  jsr ust_rysuj
        jsr ust_zapisz
        bcs +
        #kom t_ustok, ZIELONY
+       jmp ustpyt

; RETURN przy wpisywaniu (edszuk = 2-4, X = dlugosc); ESC wraca przez "ustawienia"
ust_ok  lda usttlo
        pha
        ldy edszuk
        cpy #3
        beq ustokp
        bcs ustokh
        txa                     ; strona domowa; pusta = bez zmian
        beq ustokn
-       lda nowy,x
        sta ust+UST_DOM,x
        dex
        bpl -
        bmi ustzap
ustokh                          ; haslo: tylko znaki, ktore nie zepsuja adresu
-       lda nowy,x
        beq +
        cmp #'-'
        beq +
        cmp #'_'
        beq +
        jsr czy_alfa
        bcs usthz
+       dex
        bpl -
        ldx #UST_HASM
-       lda nowy,x
        sta ust+UST_HAS,x
        dex
        bpl -
        jsr ust_zloz
        jmp ustzap
usthz   #kom t_ustzn, CZERW
        jmp ustpyt
ustokp  txa
        beq ustokn
        jsr ust_posr
        bcc ustzap
        beq +
        #kom t_usthttp, CZERW
        jmp ustpyt
+       #kom t_ustdl, CZERW
        jmp ustpyt
ustokn  #kom t_ustkl, ZOLTY
        jmp ustpyt

ust_rysuj
        lda #1
        sta i1
        lda #0
        sta i2                  ; ktora wartosc teraz
        lda #<t_ustaw
        sta w4
        lda #>t_ustaw
        sta w4+1
ustr1   jsr pas_czysc
        lda w4
        sta zr
        lda w4+1
        sta zr+1
        ldy #0
        lda (zr),y
        cmp #$fe
        beq ustrw
        cmp #$fd                ; koniec: puste wiersze do dolu
        beq ustrn2
        ldx #4
        jsr dopisz
        jmp ustrn
ustrw   jsr ust_wart
        ldy #0
ustrn   iny
        tya
        clc
        adc w4
        sta w4
        bcc ustrn2
        inc w4+1
ustrn2  jsr pas_wiersz
        inc i1
        lda i1
        cmp #WYS+1
        bne ustr1
        rts
; wartosc nr i2 do paska; haslo jako gwiazdki
ust_wart
        ldy i2
        inc i2
        ldx ust_poz,y
        cpy #2
        beq ustwh
        ldy #7
-       lda ust,x
        beq +
        stx tmp
        jsr ascii_ekr
        ldx tmp
        sta pas,y
        inx
        iny
        cpy #79
        bne -
+       rts
ustwh   lda ust,x
        beq +
        ldy #7
-       lda ust,x
        beq ustwk
        lda #'*'
        sta pas,y
        inx
        iny
        bne -
+       ldx #7
        #dop t_ustbrak
ustwk   rts

; C=1: blad, juz pokazany; ustawienia i tak dzialaja do wylaczenia komputera
ust_zapisz
        #kom t_ustzap, SZARY
        jsr wolno
        jsr dysk_otworz
        bcs ustzbl
        jsr ust_kasn
        bcs ustzbl
        lda #UNW-un_w
        ldx #<un_w
        ldy #>un_w
        jsr plik
        bcs ustzbl
        lda dyskkod
        cmp #20
        bcs ustzbl
        ldx #2
        jsr CHKOUT
        ldx #0
-       lda ust,x
        sta rek,x
        inx
        bne -
        lda #USTWER
        jsr CHROUT
        lda #UST_DOM
        jsr piszpole
        lda #UST_POS
        jsr piszpole
        lda #UST_HAS
        jsr piszpole
        jsr CLRCHN
        jsr dysk_stan
        bcs ustzbn
        lda #2
        jsr CLOSE
        jsr dysk_stan
        bcs ustzbn
        lda #UNS-un_s           ; nowy plik jest caly, wiec stary moze zniknac
        ldx #<un_s
        ldy #>un_s
        jsr polecenie
        bcs ustzbl
        lda #UNZ-un_z
        ldx #<un_z
        ldy #>un_z
        jsr polecenie
        bcs ustzbl
        jsr dysk_zamknij
        clc
        rts
ustzbn  lda dyskkod
        pha
        lda #2
        jsr CLOSE
        jsr ust_kasn
        pla
        sta dyskkod
ustzbl  jsr dysk_zamknij
        #kom t_zniezap, CZERW
        jmp dysk_kod
ust_kasn
        lda #UNK-un_k
        ldx #<un_k
        ldy #>un_k
        jmp polecenie

un_r    .text "0:USTAWIENIA,S,R"
UNR
un_w    .text "0:USTAWIENIA.N,S,W"
UNW
un_k    .text "S0:USTAWIENIA.N"
UNK
un_s    .text "S0:USTAWIENIA"
UNS
un_z    .text "R0:USTAWIENIA=USTAWIENIA.N"
UNZ
