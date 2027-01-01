; --- przewijanie i odsylacze ----------------------------------------------
w_dol   lda #1
        bne przesun
str_dol lda #WYS-1
przesun clc
        adc gora
        sta gora
        bcc +
        inc gora+1
+
; ogranicza "gora" do konca dokumentu, rysuje strone i pasek stanu
popraw  lda dok                 ; w4 = max(dok - WYS, 0)
        sec
        sbc #WYS
        sta w4
        lda dok+1
        sbc #0
        sta w4+1
        bcs +
        lda #0
        sta w4
        sta w4+1
+       lda w4
        cmp gora
        lda w4+1
        sbc gora+1
        bcs +
        lda w4
        sta gora
        lda w4+1
        sta gora+1
+       jsr rysuj
        jmp stan

w_gore  lda #1
        bne przesg
str_gore
        lda #WYS-1
przesg  sta tmp
        lda gora
        sec
        sbc tmp
        sta gora
        lda gora+1
        sbc #0
        sta gora+1
        bcs popraw
na_poczatek
        lda #0
        sta gora
        sta gora+1
        beq popraw
na_koniec
        lda #<DOKMAX
        sta gora
        lda #>DOKMAX
        sta gora+1
        bne popraw

nast_odn
        lda segn
        beq oend
        lda wyb
        beq nowid               ; nic nie wybrano: pierwszy widoczny
        jsr widac
        bcs nowid
        ldx #0                  ; pierwszy kawalek z wiekszym numerem
-       cpx segn
        beq oend
        lda seg_id,x
        cmp wyb
        beq +
        bcs wybierz
+       inx
        bne -
nowid   ldx #0
-       cpx segn
        beq oend
        lda seg_wl,x
        cmp gora
        lda seg_wh,x
        sbc gora+1
        bcs wybierz
        inx
        bne -
oend    rts

poprz_odn
        ldx segn
        beq oend
        lda wyb
        beq pnowid
        stx w3
        jsr widac
        ldx w3
        bcs pnowid
-       dex
        cpx #$ff
        beq oend
        lda seg_id,x
        cmp wyb
        bcs -
        bcc ppocz
pnowid  lda gora                ; ostatni nad dolna krawedzia ekranu
        clc
        adc #WYS
        sta w4
        lda gora+1
        adc #0
        sta w4+1
-       dex
        cpx #$ff
        beq oend
        lda seg_wl,x
        cmp w4
        lda seg_wh,x
        sbc w4+1
        bcs -
ppocz   lda seg_id,x            ; cofamy sie do poczatku tego odsylacza
        sta w1
-       txa
        beq wybierz
        lda seg_id-1,x
        cmp w1
        bne wybierz
        dex
        jmp -

; X = kawalek odsylacza do zaznaczenia
wybierz stx w3
        jsr zaznacz             ; zdejmij stare zaznaczenie
        ldx w3
        lda seg_id,x
        sta wyb
        jsr zaznacz
        ldx w3
        jsr naekranie
        bcc +
        lda seg_wl,x            ; poza ekranem: pokaz go w 6. wierszu
        sec
        sbc #5
        sta gora
        lda seg_wh,x
        sbc #0
        sta gora+1
        bcs +
        lda #0
        sta gora
        sta gora+1
+       jsr popraw
        jmp pokaz_cel

; C=0: jakis kawalek wybranego odsylacza jest na ekranie
widac   ldx #0
-       cpx segn
        beq nieek
        lda seg_id,x
        cmp wyb
        bne +
        jsr naekranie
        bcc ++
+       inx
        bne -
nieek   sec
+       rts

; X = kawalek; C=0: jego wiersz jest na ekranie
naekranie
        lda seg_wl,x
        sec
        sbc gora
        sta tmp
        lda seg_wh,x
        sbc gora+1
        bcc nieek
        bne nieek
        lda tmp
        cmp #WYS
        rts

; odwraca negatyw wszystkich kawalkow odsylacza "wyb"
zaznacz lda wyb
        beq zazk
        ldx #0
zaz1    stx i1
        cpx segn
        beq zazk
        lda seg_id,x
        cmp wyb
        bne zazd
        lda seg_wl,x
        sta mn
        lda seg_wh,x
        sta mn+1
        jsr razy80
        ldx i1
        lda mn
        clc
        adc seg_k,x
        sta adr
        lda mn+1
        adc #0
        sta adr+1
        lda adr
        clc
        adc #<D_AT
        sta adr
        lda adr+1
        adc #>D_AT
        sta adr+1
        lda seg_d,x
        sta i2
zaz2    jsr vadres
        jsr vczyt
        eor #NEG
        pha
        jsr vadres
        pla
        jsr vpisz
        inc adr
        bne +
        inc adr+1
+       dec i2
        bne zaz2
zazd    ldx i1
        inx
        bne zaz1
zazk    rts

; zr = adres wybranego odsylacza
adres_odn
        ldx wyb
        lda odn_l,x
        sta zr
        lda odn_h,x
        sta zr+1
        rts

; adres odsylacza na dolnym pasku
pokaz_cel
        jsr adres_odn
        jsr pas_czysc
        ldy #0
-       lda (zr),y
        beq +
        jsr ascii_ekr
        sta pas+1,y
        iny
        cpy #78
        bne -
+       ldx #CYJAN
        jmp pas_dol

; --- wpisywanie adresu ------------------------------------------------------
edytuj_adres
        lda #0
        sta edszuk
        jsr adres_na_nowy
edrys   jsr pas_czysc
        lda #'>'
        sta pas
        ldy #2                  ; tu zacznie sie tekst
        ldx edszuk
        beq +
        lda ed_tl-1,x
        sta zr
        lda ed_th-1,x
        sta zr+1
        ldx #0
        jsr dopisz
        txa
        tay
+       sty tmp
        ldx #0                  ; dlugosc
-       lda nowy,x
        beq +
        inx
        bne -
+       stx eddl
        txa                     ; pokazujemy koniec, ktory zmiesci sie w wierszu
        clc
        adc tmp
        sec
        sbc #78
        bcs +
        lda #0
+       tax
-       lda nowy,x
        beq +
        jsr edekr
        sta pas,y
        inx
        iny
        bne -
+       lda #G_KURSOR
        sta pas,y
        ldx #ZOLTY
        jsr pas_dol
edklaw  jsr wolno
-       jsr GETIN
        beq -
        pha
        jsr szybko
        pla
        ldx eddl
        cmp #27                 ; ESC albo STOP
        beq edkon
        cmp #3
        beq edkon
        cmp #13
        beq edok
        cmp #147                ; SHIFT+CLR kasuje wszystko
        beq edzero
        cmp #20
        beq edkas
        cmp #$20                ; spacja tylko w hasle do wyszukania
        bne +
        ldy edszuk
        dey
        bne edklaw
        lda #$20
        bne edznak
+       ldy edszuk
        dey
        bne +
        ldy #8                  ; C= i litera: polska litera w kodzie ISO 8859-2
-       cmp polklaw,y
        beq edpol
        dey
        bpl -
+       jsr na_ascii
        bcs edklaw
edznak  pha
        ldy edszuk
        txa
        cmp ed_maks,y
        pla
        bcs edklaw
        sta nowy,x
        lda #0
        sta nowy+1,x
        jmp edrys
edpol   lda poliso,y
        bne edznak
edkas   txa
        bne +
        jmp edklaw
+       lda #0
        sta nowy-1,x
        jmp edrys
edzero  lda #0
        sta nowy
        jmp edrys
edkon   lda edszuk
        cmp #2
        bcs +
        jmp stan
+       lda usttlo
        sta ktlo
        jmp ustawienia
edok    lda edszuk
        cmp #2
        bcc +
        jmp ust_ok
+       txa
        beq edkon
        lda edszuk
        bne szukok
        jsr popraw_adres        ; dopisuje http:// i /
        jmp otworz_nowy

ed_tl   .byte <t_e1, <t_e2, <t_e3, <t_e4
ed_th   .byte >t_e1, >t_e2, >t_e3, >t_e4
ed_maks .byte 240, SZUKMAX, UST_POS-1, 110, UST_HASM

; --- wyszukiwanie: strone z wynikami przygotowuje posrednik (zapytanie ?s,haslo) ----
SZUKMAX = 40                    ; w najgorszym razie (same %XX) adres nadal sie zmiesci
szukaj  lda #1
        sta edszuk
        lda #0
        sta nowy
        jmp edrys

szukok  sta rek,x               ; X = dlugosc
        dex
-       lda nowy,x
        sta rek,x
        dex
        bpl -
        jsr posr_nowy
        ldy posdl
        lda #'s'
        sta nowy,y
        iny
        lda #','
        sta nowy,y
        iny
        ldx #0
szuk1   cpx eddl
        beq szukkon
        lda rek,x
        inx
        cmp #' '                ; spacja jako +, litery i cyfry bez zmian, reszta jako %XX
        bne +
        lda #'+'
        bne szukzn
+       cmp #'0'
        bcc szukhex
        cmp #'9'+1
        bcc szukzn
        cmp #'A'
        bcc szukhex
        cmp #'Z'+1
        bcc szukzn
        cmp #'a'
        bcc szukhex
        cmp #'z'+1
        bcc szukzn
szukhex pha
        lda #'%'
        sta nowy,y
        iny
        pla
        pha
        lsr a
        lsr a
        lsr a
        lsr a
        jsr szukcyf
        sta nowy,y
        iny
        pla
        and #$0f
        jsr szukcyf
szukzn  sta nowy,y
        iny
        bne szuk1
szukkon lda #0
        sta nowy,y
        jmp otworz_nowy
szukcyf cmp #10
        bcc +
        adc #6                  ; C=1, wiec w sumie 7
+       adc #'0'
        rts

; znak wpisywanego tekstu -> kod ekranowy; zachowuje X i Y
edekr   cmp #$80
        bcs +
        jmp ascii_ekr
+       stx tmp
        ldx #8
-       cmp poliso,x
        beq +
        dex
        bne -
+       txa
        ora #$80                ; znaki 128-136 to po kolei polskie litery
        ldx tmp
        rts
polklaw .byte $b0, $bc, $b1, $b6, $aa, $b9, $ae, $bd, $ad       ; C= i A C E L N O S X Z
poliso  .byte $b1, $e6, $ea, $b3, $f1, $f3, $b6, $bc, $bf

adres_na_nowy
        ldx #0
        lda adres
        cmp #'!'                ; lista zakladek nie ma adresu do poprawiania
        bne +
        stx nowy
        rts
+
-       lda adres,x
        sta nowy,x
        beq +
        inx
        bne -
+       rts

; PETSCII z klawiatury -> ASCII; C=1: tego znaku nie da sie wpisac
na_ascii
        cmp #$21
        bcc nazly
        cmp #$41
        bcc nadob
        cmp #$5b
        bcs +
        ora #$20                ; bez SHIFT: mala litera
        bne nadob
+       cmp #$c1
        bcc +
        cmp #$db
        bcs nazly
        and #$7f
        bne nadob
+       cmp #$5f                ; strzalka w lewo jako podkreslenie
        beq nadob
        cmp #$5b
        beq nadob
        cmp #$5d
        beq nadob
        cmp #$5e                ; strzalka w gore jako tylda
        bne nazly
        lda #$7e
nadob   clc
        rts
nazly   sec
        rts
