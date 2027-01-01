; --- kolory strony ------------------------------------------------------------------
; <body bgcolor text link>, <font color>. Tlo jest jedno na caly ekran (rejestr 26 VDC).
; Kolory, ktorych strona nie poda, dobieramy do tla, zeby napisy byly czytelne.
FONTILE = 8                     ; tyle zagniezdzonych <font> pamietamy

; kolory na poczatek dokumentu: czarne tlo
kol_start
        lda #0
        sta fontn
        sta ktlo
        jsr kol_dobierz
; ustawia tlo ekranu na kolor strony
tlo_strony
        lda ktlo
        .byte $2c               ; pomija lda #0
tlo_czarne
        lda #0
        ldx #26
        jmp vput

; kolory domyslne dla tla ktlo
kol_dobierz
        ldx ktlo
        lda dom_tekst,x
        sta ktekst
        lda dom_link,x
        sta klink
        lda dom_nagl,x
        sta knagl
kol_zwykly
        lda klink
        sta klnk
        lda ktekst
        sta kbaz
        sta kolor
        rts
;             0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
dom_tekst .byte 15,15,15,15,15, 0,15, 0,15, 0,15, 0,15, 0, 0, 0
dom_link  .byte  7, 7, 7, 7, 7, 2, 2, 2, 7, 2, 7, 2, 7, 2, 2, 2
dom_nagl  .byte 13,13,13,13,13, 8,13, 8,13,15,13,15,13, 8, 8, 8
dom_strong .byte 9,11, 9, 0, 0,10, 0,10,11,13, 0, 8, 0,10,10,10
dom_h4    .byte  5, 5, 5, 5, 2,12, 8,12, 5, 7, 5,13, 5,12,10,12
dom_h5    .byte 11,14,11, 0, 0, 1, 0, 1,14, 8,14,10, 2, 1, 1, 1
dom_h6    .byte 14, 0,14, 2,15, 3,15, 3, 0, 1, 0, 1,14, 3,12, 3

; A = kolor szarych dodatkow (kropki list, kreski); na innym tle niz czarne: kolor tekstu
kol_szary
        ldx ktlo
        beq +
        lda ktekst
+       ora #MALE
        rts

; A = kolor paska -> taki, zeby napis w kolorze tla byl na nim czytelny
kol_paska
        ldx ktlo
        ldy pas_rodz,x
        beq kolpk               ; ciemne tlo: jasne paski jak zawsze
        dey
        bne +
        cmp #ZOLTY              ; tlo posrednie
        beq kolpk
        lda #BIALY
        rts
+       tax                     ; jasne tlo: ciemne paski
        lda pas_ciem,x
kolpk   rts
pas_rodz .byte 0, 1, 0, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 2, 2
pas_ciem .byte 0, 1, 2, 2, 4, 4, 6, 2, 8, 8,10,10,12, 0, 1, 0

zbody   lda akol+1              ; bez kolorow nic sie nie zmienia
        and akol+2
        and akol+3
        cmp #$ff
        beq kolpk
        lda akol+1              ; bgcolor
        bmi +
        sta ktlo
+       jsr kol_dobierz
        lda akol+2              ; text
        jsr kol_widac
        bcs +
        sta ktekst
+       lda akol+3              ; link
        jsr kol_widac
        bcs +
        sta klink
+       jsr kol_zwykly
        jsr tlo_strony
        jsr pasek_gora          ; paski w kolorach pasujacych do nowego tla
        #kom t_pobieram, SZARY
        rts
; C=0: A to kolor podany na stronie i rozny od tla
kol_widac
        cmp #16
        bcs +
        cmp ktlo
        beq +
        clc
        rts
+       sec
        rts

zfont   ldx fontn
        cpx #FONTILE
        bcs +
        lda kolor
        sta fkolor,x
        lda kbaz
        sta fbaz,x
        lda klnk
        sta flnk,x
        lda duzy
        sta fduz,x
+       inc fontn
        bne +
        dec fontn
+       lda akol+4              ; size: od 5 duze litery
        bmi +
        cmp #5
        lda #0
        rol a
        sta duzy
+       lda akol
        bmi zfontw              ; bez koloru
        jsr kol_widac
        bcc +
        lda ktekst              ; kolor tla bylby niewidoczny
+       ldx lnk                 ; w odsylaczu zmienia tylko jego kolor
        beq +
        sta klnk
        rts
+       sta kolor
        sta kbaz
zfontw  rts
zfontk  ldx fontn
        beq zfontw
        dex
        stx fontn
        cpx #FONTILE
        bcs zfontw
        lda fkolor,x
        sta kolor
        lda fbaz,x
        sta kbaz
        lda flnk,x
        sta klnk
        lda fduz,x
        sta duzy
        rts

; nazwa atrybutu w "atryb": jesli to kolor, w3 = 3 + jego numer
atr_kolor
        ldx #0
        lda #3
        sta w2
atrk1   ldy #0
-       lda t_atrkol,x
        cmp atryb,y
        bne +
        inx
        iny
        cmp #0
        bne -
        lda w2
        sta w3
        rts
+
-       lda t_atrkol,x          ; nastepna nazwa
        inx
        cmp #0
        bne -
        inc w2
        lda w2
        cmp #8
        bcc atrk1
        rts
t_atrkol .text "color", 0, "bgcolor", 0, "text", 0, "link", 0, "size", 0

; wartosc atrybutu: Y = dlugosc, w3 = 3 + numer koloru
atr_kolzak
        lda #0
        sta kolnaz,y
        lda w3
        cmp #7
        beq atr_wielk
        jsr kol_nazwa
        bcs +
        ldx w3
        sta akol-3,x
+       rts
; size: 1-7 albo wzgledem zwyklego 3: +1, -1; akol+4 = 0-7
atr_wielk
        ldx kolnaz
        lda kolnaz+1
        cpx #'+'
        beq +
        cpx #'-'
        beq ++
        txa                     ; sama cyfra
        sec
        sbc #'0'
        bcc atrwn
        cmp #10
        bcs atrwn
        bcc atrwz
+       sec
        sbc #'0'-3
        bcc atrwn
        cmp #13
        bcs atrwn
        bcc atrwz
+       lda #2                  ; ujemne: mniejsze, czyli zwykle litery
atrwz   sta akol+4
atrwn   rts

; kolnaz: nazwa angielska, #rrggbb albo #rgb. C=0: A = kolor VDC
kol_nazwa
        lda kolnaz
        cmp #'#'
        beq kolhex
        ldx #0
koln1   ldy #0
-       lda t_kolory,x
        cmp kolnaz,y
        bne +
        inx
        iny
        cmp #0
        bne -
        lda t_kolory,x
        clc
        rts
+
-       lda t_kolory,x
        inx
        cmp #0
        bne -
        inx                     ; numer koloru
        lda t_kolory,x
        bne koln1
kolzle  sec
        rts

kolhex  ldy #1                  ; ile cyfr: 3 albo 6
-       lda kolnaz,y
        beq +
        jsr cyfrahex
        bcs kolzle
        sta kolnaz-1,y          ; cyfry od poczatku bufora
        iny
        bne -
+       cpy #7
        beq +
        cpy #4
        bne kolzle
        ldx kolnaz+2            ; #rgb: kazda cyfra podwojnie
        stx kolnaz+4
        stx kolnaz+5
        ldx kolnaz+1
        stx kolnaz+2
        stx kolnaz+3
        ldx kolnaz
        stx kolnaz+1
+       ldx #0                  ; trzy skladowe do kolnaz+0..2
        ldy #0
-       lda kolnaz,x
        asl a
        asl a
        asl a
        asl a
        ora kolnaz+1,x
        sta kolnaz,y
        inx
        inx
        iny
        cpy #3
        bne -
; najblizszy z 16 kolorow: najmniejsza suma roznic skladowych
        lda #$ff
        sta tmp2
        ldy #15
kolh1   lda #0
        sta licz
        sta liczh
        ldx #2
kolh2   tya
        and kolrgb,x            ; ktory bit koloru to ta skladowa
        beq +
        lda #$aa
+       sta tmp
        tya
        lsr a                   ; najmlodszy bit rozjasnia
        bcc +
        lda tmp
        adc #$54                ; C=1
        sta tmp
+       cpy #12                 ; brazowy ma polowe zieleni
        bne +
        cpx #1
        bne +
        lda #$55
        sta tmp
+       lda kolnaz,x
        sec
        sbc tmp
        bcs +
        eor #$ff
        adc #1
+       clc
        adc licz
        sta licz
        bcc +
        inc liczh
+       dex
        bpl kolh2
        lsr liczh               ; najwyzej 765, wiec po podzieleniu przez 4 to jeden bajt
        ror licz
        lsr liczh
        ror licz
        lda licz
        cmp tmp2
        bcs +
        sta tmp2
        sty kolnaj
+       dey
        bpl kolh1
        lda kolnaj
        clc
        rts
kolrgb  .byte 8, 4, 2

kol_    .macro
        .text \1, 0
        .byte \2
        .endm
t_kolory
        #kol_ "black", 0
        #kol_ "gray", 1
        #kol_ "grey", 1
        #kol_ "blue", 2
        #kol_ "navy", 2
        #kol_ "lightblue", 3
        #kol_ "green", 4
        #kol_ "lime", 5
        #kol_ "teal", 6
        #kol_ "cyan", 7
        #kol_ "aqua", 7
        #kol_ "red", 8
        #kol_ "maroon", 8
        #kol_ "tomato", 9
        #kol_ "purple", 10
        #kol_ "magenta", 11
        #kol_ "fuchsia", 11
        #kol_ "pink", 11
        #kol_ "brown", 12
        #kol_ "orange", 12
        #kol_ "olive", 12
        #kol_ "yellow", 13
        #kol_ "silver", 14
        #kol_ "lightgray", 14
        #kol_ "white", 15
        .byte 0
        .cerror * - t_kolory > 256, "tablica kolorow jest za dluga"
