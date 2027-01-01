; --- VDC -------------------------------------------------------------------
vdcinit ldx #26                 ; czarne tlo
        lda #0
        jsr vput
        ldx #28                 ; zestaw znakow pod $e000, pamiec 64 KB
        jsr vget
        and #$0f
        ora #(>V_ZEST) | $10
        jsr vput
        ldx #12
        lda #>V_ZN
        jsr vput
        ldx #13
        lda #<V_ZN
        jsr vput
        ldx #20
        lda #>V_AT
        jsr vput
        ldx #21
        lda #<V_AT
        jsr vput
        ldx #27
        lda #0
        jsr vput
        ldx #10                 ; bez kursora
        lda #$20
        jsr vput
        ldx #25                 ; tryb tekstowy z atrybutami
        jsr vget
        and #$7f
        ora #$40
        jsr vput
        ldx #24                 ; rejestr 30 kopiuje, a nie wypelnia
        jsr vget
        ora #$80
        jsr vput

        lda #<D_PUSTY
        sta adr
        lda #>D_PUSTY
        sta adr+1
        jsr vadres
        ldy #80
        lda #' '
-       jsr vpisz
        dey
        bne -
        ldy #80
        lda #MALE|BIALY
-       jsr vpisz
        dey
        bne -
        jsr czysc_ekran
        ldy #0
        jsr pusty_na_ekran
        ldy #24
        jsr pusty_na_ekran

        lda #0                  ; zestawy z ROM-u: znaki 0-127, bo negatyw robi atrybut
        sta zr
        sta adr
        lda #$d0
        ldx #>V_ZEST
        jsr zestaw_rom
        lda #$d8
        ldx #(>V_ZEST)+$10
        jsr zestaw_rom

        lda #<glify             ; wlasne znaki: 128 i dalej w drugim zestawie
        sta zr
        lda #>glify
        sta zr+1
        lda #(>V_ZEST)+$18
        sta adr+1
        lda #0
        sta adr
        jsr vadres
        ldx #GLIFOW
vig1    ldy #0
-       lda (zr),y
        jsr vpisz
        iny
        cpy #8
        bne -
        lda #0
-       jsr vpisz
        dey
        bne -
        lda zr
        clc
        adc #8
        sta zr
        bcc +
        inc zr+1
+       dex
        bne vig1
        jmp duze_start

; A = strona ROM-u znakow, X = strona w pamieci VDC; 128 znakow po 16 bajtow
zestaw_rom
        sta zr+1
        stx adr+1
        jsr vadres
        lda #4
        sta tmp
zer0    ldx #0                  ; ROM jest widoczny tylko bez I/O, wiec po 256 bajtow
        sei
        lda #$0f
        sta MMU
        ldy #0
-       lda (zr),y
        sta seg_id,y
        iny
        bne -
        lda #$0e
        sta MMU
        cli
zer1    lda seg_id,x
        jsr vpisz
        inx
        txa
        and #7
        bne zer1
        ldy #8
        lda #0
-       jsr vpisz
        dey
        bne -
        txa
        bne zer1
        inc zr+1
        dec tmp
        bne zer0
        rts

vput    stx VDCA
-       bit VDCA
        bpl -
        sta VDCD
        rts
vget    stx VDCA
-       bit VDCA
        bpl -
        lda VDCD
        rts

; ustawia adres i zostawia wybrany rejestr danych; zmienia A
vadres  stx vadx+1
        lda adr+1
        ldx #18
        jsr vput
        lda adr
        inx
        jsr vput
        lda #31
        sta VDCA
vadx    ldx #0
        rts
vpisz   bit VDCA
        bpl vpisz
        sta VDCD
        rts
vczyt   bit VDCA
        bpl vczyt
        lda VDCD
        rts

; kopiuje 80 bajtow w pamieci VDC: skad -> adr
kopia80 jsr vadres
        ldx #32
        lda skad+1
        jsr vput
        inx
        lda skad
        jsr vput
        ldx #30
        lda #80
        jmp vput

; mn = mn*80
razy80  ldx #4                  ; *16
-       asl mn
        rol mn+1
        dex
        bne -
        lda mn
        sta tmp
        lda mn+1
        sta tmp2
        asl mn                  ; *64
        rol mn+1
        asl mn
        rol mn+1
        lda mn
        clc
        adc tmp
        sta mn
        lda mn+1
        adc tmp2
        sta mn+1
        rts

; adr = poczatek wiersza ekranu Y (znaki)
adrekr  lda #0
        sta mn+1
        sty mn
        jsr razy80
        lda mn
        sta adr
        lda mn+1
        sta adr+1
        rts
; adr: ze znakow na atrybuty tego samego wiersza ekranu
naatr   lda adr+1
        clc
        adc #>V_AT
        sta adr+1
        rts

pusty_na_ekran
        jsr adrekr
        lda #<D_PUSTY
        sta skad
        lda #>D_PUSTY
        sta skad+1
        jsr kopia80
        jsr naatr
        lda #<(D_PUSTY+80)
        sta skad
        lda #>(D_PUSTY+80)
        sta skad+1
        jmp kopia80

czysc_ekran
        lda #WYS
        sta i1
-       ldy i1
        jsr pusty_na_ekran
        dec i1
        bne -
        rts

; wiersz dokumentu w4 na wiersz ekranu Y
wiersz_na_ekran
        jsr adrekr
        lda w4
        sta mn
        lda w4+1
        sta mn+1
        jsr razy80
        lda mn
        clc
        adc #<D_ZN
        sta skad
        lda mn+1
        adc #>D_ZN
        sta skad+1
        jsr kopia80
        jsr naatr
        lda mn
        clc
        adc #<D_AT
        sta skad
        lda mn+1
        adc #>D_AT
        sta skad+1
        jmp kopia80

rysuj   lda gora
        sta w4
        lda gora+1
        sta w4+1
        lda #1
        sta i1
rys1    ldy i1
        lda w4
        cmp dok
        lda w4+1
        sbc dok+1
        bcs +
        jsr wiersz_na_ekran
        jmp ++
+       jsr pusty_na_ekran
+       inc w4
        bne +
        inc w4+1
+       inc i1
        lda i1
        cmp #WYS+1
        bne rys1
        rts

; --- paski -------------------------------------------------------------------
pas_czysc
        ldx #79
        lda #' '
-       sta pas,x
        dex
        bpl -
        rts
; X = kolor. W prawym rogu, jesli jest tam miejsce, dopisuje nazwe uzywanej karty.
pas_dol ldy #73
-       lda pas,y
        cmp #' '
        bne pasd3
        iny
        cpy #80
        bne -
        lda karta
        beq pasd3
        asl a                   ; C=1: WiC64
        ldy #5
        bcc +
        ldy #11
+       stx i2
        ldx #5
-       lda t_kart,y
        sta pas+73,x
        dey
        dex
        bpl -
        ldx i2
pasd3   ldy #24
        bne paspisz
pas_gor ldy #0
paspisz sty tmp
        txa
        jsr kol_paska
        ldy tmp
        ora #MALE|NEG
        pha
        jsr adrekr
        jsr vadres
        ldy #0
-       lda pas,y
        jsr vpisz
        iny
        cpy #80
        bne -
        jsr naatr
        jsr vadres
        pla
        ldy #80
-       jsr vpisz
        dey
        bne -
        rts

; A/Y = tekst zakonczony $ff, X = kolor
komunikat
        sta zr
        sty zr+1
        stx i2
        jsr pas_czysc
        ldx #1
        jsr dopisz
        ldx i2
        jmp pas_dol

; dopisuje tekst (zr) do paska od pozycji X
dopisz  ldy #0
-       lda (zr),y
        cmp #$ff
        beq +
        sta pas,x
        inx
        iny
        bne -
+       rts

; gorny pasek: tytul i adres
pasek_gora
        jsr pas_czysc
        ldx #0
        ldy #1
-       lda tytul,x
        beq +
        sta pas,y
        inx
        iny
        bne -
+       iny
        iny
        sty tmp                 ; najwczesniejsza kolumna adresu
        ldx #0                  ; dlugosc adresu bez http://
-       lda adres+7,x
        beq +
        inx
        cpx #248
        bne -
+       stx tmp2
        lda #79
        sec
        sbc tmp2
        bcc +
        cmp tmp
        bcs ++
+       lda tmp
+       tay
        ldx #0
-       lda adres+7,x
        beq +
        jsr ascii_ekr
        sta pas,y
        inx
        iny
        cpy #79
        bne -
+       ldx #CYJAN
        jmp pas_gor

; dolny pasek: polozenie, liczba odsylaczy, klawisze
stan    jsr pas_czysc
        ldx #1
        #dop t_wiersz
        lda gora
        clc
        adc #1
        sta licz
        lda gora+1
        adc #0
        sta liczh
        jsr liczba
        lda #'/'
        sta pas,x
        inx
        lda dok
        sta licz
        lda dok+1
        sta liczh
        jsr liczba
        lda czn
        ora jestdalej
        beq +
        #dop t_czesc
        lda czn
        clc
        adc #1
        sta licz
        lda #0
        sta liczh
        jsr liczba
        lda jestdalej
        beq +
        #dop t_dalej
+       lda kodhttp             ; kod inny niz 2xx
        cmp #'2'
        beq +
        #dop t_kod
        ldy #0
-       lda kodhttp,y
        sta pas,x
        inx
        iny
        cpy #3
        bne -
+       cpx #38
        bcs +
        ldx #38
        #dop t_klaw
+       ldx #SZARY
        jmp pas_dol

; licz/liczh dziesietnie do paska od pozycji X
liczba  ldy #0
        sty i2                  ; 1 = byla juz cyfra rozna od zera
lic1    lda #0
        sta tmp
-       lda licz
        sec
        sbc potl,y
        sta tmp2
        lda liczh
        sbc poth,y
        bcc +
        sta liczh
        lda tmp2
        sta licz
        inc tmp
        bne -
+       lda tmp
        bne +
        cpy #4                  ; ostatnia cyfra zawsze
        beq +
        lda i2
        beq lic2
        lda tmp
+       ora #'0'
        sta pas,x
        inx
        lda #1
        sta i2
lic2    iny
        cpy #5
        bne lic1
        rts
potl    .byte <10000, <1000, 100, 10, 1
poth    .byte >10000, >1000, 0, 0, 0

pomoc   lda ktlo                ; pomoc jest tylko na ekranie, strona zostaje w pamieci
        pha
        lda #0
        jsr pomtlo
        lda #1
        sta i1
        lda #<t_pomoc
        sta w4
        lda #>t_pomoc
        sta w4+1
pom1    jsr pas_czysc
        lda w4
        sta zr
        lda w4+1
        sta zr+1
        ldx #4
        jsr dopisz
        iny                     ; za $ff
        tya
        clc
        adc w4
        sta w4
        bcc +
        inc w4+1
+       jsr pas_wiersz
        inc i1
        lda i1
        cmp #WYS+1
        bne pom1
        #kom t_klawisz, ZOLTY
        jsr wolno
-       jsr GETIN
        beq -
        jsr szybko
        pla
        jsr pomtlo
        jsr rysuj
        jmp stan
; "pas" jako zwykly wiersz nr i1 na ekranie
pas_wiersz
        ldy i1
        jsr adrekr
        jsr vadres
        ldy #0
-       lda pas,y
        jsr vpisz
        iny
        cpy #80
        bne -
        jsr naatr
        lda #<(D_PUSTY+80)
        sta skad
        lda #>(D_PUSTY+80)
        sta skad+1
        jmp kopia80
pomtlo  sta ktlo
        jsr tlo_strony
        jmp pasek_gora

; --- ekran 40-kolumnowy (VIC) ----------------------------------------------
; Obrazek na ekran 40 kolumn: kopiuje go z konca programu (tam beda bufory) do RAM-u pod ROM-em.
; Bitmapa lezy pod $c000, kolory pod $e000. Wywolac przed zerowaniem zmiennych.
ekran40 sei
        lda #$3f                ; sam RAM, bo pod $d000 widac uklady I/O
        sta MMU
        lda #<OBRAZ
        sta zr
        sta cel
        lda #>OBRAZ
        sta zr+1
        lda #$c0
        sta cel+1
        ldx #36
        ldy #0
-       lda (zr),y
        sta (cel),y
        iny
        bne -
        inc zr+1
        inc cel+1
        dex
        bne -
        lda #$0e
        sta MMU
        dex                     ; $ff: przerwanie KERNAL-a nie zmienia rejestrow VIC
        stx $d8
        inx
        stx $d015
        stx $d020
        lda $dd00               ; VIC widzi $c000-$ffff
        and #$fc
        sta $dd00
        lda #$80
        sta $d018
        lda #$c8
        sta $d016
        lda $01                 ; bez ROM-u znakow w pamieci VIC
        ora #4
        sta $01
        lda #$3b
        sta $d011
        cli
        rts
