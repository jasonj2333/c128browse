; --- obrazki ------------------------------------------------------------------------
; Obrazek zamienia posrednik (Obraz.php): "C128OBR1", 2000 bajtow kolorow, 16000 bajtow punktow.
; Zajmuje caly ekran w trybie graficznym VDC 640x200. Punkty nie mieszcza sie obok dokumentu,
; wiec jego poczatek czeka na ten czas w banku 1.
V_PUNKTY = D_ZN
OBRSTR  = 63                    ; 16000 bajtow = 62,5 strony

; C=0: tekst A/Y konczy sie jak nazwa obrazka: .jpg .png .gif .jpeg .webp
jest_obraz
        sta zr
        sty zr+1
        ldy #0
-       lda (zr),y
        beq +
        iny
        bne -
+       cpy #5
        bcc jobrnie
        dey                     ; trzy ostatnie litery
        dey
        dey
        sty w1
        ldx #0
jobr1   ldy w1
        lda #3
        sta w2
-       lda (zr),y
        ora #$20
        cmp t_rozsz,x
        bne +
        inx
        iny
        dec w2
        bne -
        ldy w1                  ; przed nimi kropka albo jeszcze jedna litera
        dey
        lda (zr),y
        cmp #'.'
        beq jobrtak
        dey
        lda (zr),y
        cmp #'.'
        beq jobrtak
        bne jobrnie
+       txa                     ; nastepna koncowka w tablicy
        sec
        adc w2
        tax
        dex
        cpx #15
        bcc jobr1
jobrnie sec
        rts
jobrtak clc
        rts
t_rozsz .text "jpggifpngpegebp"

; "nowy" prowadzi do obrazka: C=0 i adres jest juz zamieniony na .../?i,adres
czy_obraz
        ldx #0
-       lda nowy,x
        cmp posr,x
        bne czyo1
        inx
        cpx posdl
        bne -
        lda nowy,x              ; adres posrednika, juz z "i,"
        cmp #'i'
        bne +
        lda nowy+1,x
        cmp #','
        clc
        beq czyok
+       txa
        bne +
czyo1   lda #0
+       pha                     ; ile znakow posrednika juz jest: wszystkie albo zero
        lda #<nowy
        ldy #>nowy
        jsr jest_obraz
        pla
        bcs czyok
        tax
        bne czywst
        ldx #0                  ; zwykly adres: "http://" zostaje, przed nim posrednik
-       lda nowy,x
        beq +
        inx
        bne -
+       txa
        clc
        adc posdl
        bcs czyok
        cmp #248
        bcs czyok
        tay
-       lda nowy,x
        sta nowy,y
        dey
        dex
        cpx #$ff
        bne -
        jsr posr_nowy
czywst  ldx #0                  ; robimy miejsce na "i,"
-       lda nowy,x
        beq +
        inx
        bne -
+       cpx #250
        bcs czyok
-       lda nowy,x
        sta nowy+2,x
        dex
        txa
        clc
        adc #1
        cmp posdl
        bne -
        tax
        lda #'i'
        sta nowy,x
        lda #','
        sta nowy+1,x
        clc
czyok   rts

; Pokazuje obrazek z "nowy" i wraca do strony. Adres i historia sie nie zmieniaja.
pokaz_obraz
        lda #B1ADR
        ldx #>adres
        jsr b1pisz
        jsr obr_schowaj         ; przed polaczeniem, bo WiC64 nie lubi przerw w odbieraniu
        jsr nowy_na_adres
        lda #0
        sta obrcz
        jsr polacz
        bcs obrblad
        #kom t_obrpob, SZARY
        jsr naglowki
        bcs obrblad
        lda kodhttp
        cmp #'3'
        beq obrprz
        cmp #'2'
        bne obrzly
        lda typ                 ; tekst zamiast obrazka
        bne obrzly
        jsr obr_dane
        php
        jsr rozlacz
        plp
        lda obrcz
        beq obrzly              ; to nie sa nasze dane
        lda blad
        cmp #5                  ; po STOP od razu wracamy
        beq +
        jsr klawisz
+       lda obrcz               ; 2 = przyszlo wszystko
        pha
        jsr obr_tekst
        jsr obr_oddaj
        jsr obradr
        jsr pasek_gora
        jsr rysuj
        pla
        cmp #2
        beq +
        #kom t_obrucz, CZERW
        rts
+       jmp stan

obrblad pha
        jsr obradr
        pla
        jmp pobblad
obrzly  jsr rozlacz
        jsr obradr
        #kom t_obrzly, CZERW
        ldx #OBRZLYDL+1
        ldy #0
-       lda kodhttp,y
        sta pas,x
        inx
        iny
        cpy #3
        bne -
        ldx #CZERW
        jmp pas_dol
; posrednik odsyla do strony, bo pod tym adresem nie ma obrazka
obrprz  jsr rozlacz
        jsr obradr
        lda nowy
        beq obrzly
        lda nowy+4
        cmp #'s'
        bne +
        jsr przez_posred
        bcs obrzly
+       jmp otworz_strone

obradr  lda #B1ADR
        ldx #>adres
        jmp b1czyt

; odbiera obrazek; dane moga skonczyc sie wczesniej
obr_dane
        lda #<obrdk
        ldy #>obrdk
        jsr ustaw_koniec
        ldy #0
-       jsr bajt
        cmp t_obrznak,y
        bne obrdk
        iny
        cpy #8
        bne -
        jsr obr_grafika
        lda #<V_AT
        ldy #>V_AT
        ldx #8                  ; 2000 = 8*250
        jsr obrpor
        lda #<V_PUNKTY
        ldy #>V_PUNKTY
        ldx #64                 ; 16000 = 64*250
        jsr obrpor
        inc obrcz
obrdk   rts
; X porcji po 250 bajtow pod adres A/Y w pamieci VDC
obrpor  sta adr
        sty adr+1
        jsr vadres
-       ldy #250
-       jsr bajt
        jsr vpisz
        dey
        bne -
        dex
        bne --
        rts
t_obrznak .text "C128OBR1"

; czarny ekran w trybie graficznym
obr_grafika
        inc obrcz
        jsr obr_czarny
        jsr tlo_czarne
        lda #<V_PUNKTY
        ldy #>V_PUNKTY
        ldx #OBRSTR
        jsr obr_zeruj
        ldx #12
        lda #>V_PUNKTY
        jsr vput
        ldx #25
        jsr vget
        ora #$80
        jmp vput
obr_tekst
        jsr obr_czarny
        ldx #12
        lda #>V_ZN
        jsr vput
        ldx #25
        jsr vget
        and #$7f
        jsr vput
        jmp tlo_strony
obr_czarny
        lda #<V_AT
        ldy #>V_AT
        ldx #8
; zeruje X stron pamieci VDC od A/Y
obr_zeruj
        sta adr
        sty adr+1
        stx i1
        jsr vadres
-       ldy #0
        tya
-       jsr vpisz
        iny
        bne -
        dec i1
        bne --
        rts

; poczatek dokumentu z pamieci VDC do banku 1
obr_schowaj
        lda dok                 ; obrile = liczba zajetych stron, najwyzej OBRSTR
        sta mn
        lda dok+1
        sta mn+1
        jsr razy80
        ldx mn+1
        lda mn
        beq +
        inx
+       cpx #OBRSTR
        bcc +
        ldx #OBRSTR
+       stx obrile
        jsr obradres
-       lda i2
        cmp obrile
        beq +
        jsr vadres
        ldy #0
-       jsr vczyt
        sta rek,y
        iny
        bne -
        lda i2
        clc
        adc #B1DOK
        ldx #>rek
        jsr b1pisz
        inc adr+1
        inc i2
        bne --
+       rts
obr_oddaj
        jsr obradres
-       lda i2
        cmp obrile
        beq +
        clc
        adc #B1DOK
        ldx #>rek
        jsr b1czyt
        jsr vadres
        ldy #0
-       lda rek,y
        jsr vpisz
        iny
        bne -
        inc adr+1
        inc i2
        bne --
+       rts
obradres
        lda #<V_PUNKTY
        sta adr
        lda #>V_PUNKTY
        sta adr+1
        lda #0
        sta i2
        rts
