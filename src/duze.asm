; --- duze litery ---------------------------------------------------------------------
; Duzy znak to cztery zwykle: kazdy pokazuje jego cwiartke powiekszona dwa razy. Wiele liter ma takie
; same cwiartki, dlatego mieszcza sie w wolnych miejscach obu zestawow VDC: 128-255 w pierwszym
; i DUWOLNE-255 w drugim. Cwiartki powstaja przy starcie z tych znakow, ktore ma dany komputer.
DUZE    = 160                   ; tyle kodow znakow moze miec duza postac
DUWOLNE = 128+GLIFOW+1
CWMAKS  = 128+256-DUWOLNE
        .cerror CWMAKS > 255, "za duzo cwiartek"

duze_start
        lda #0
        sta cwn
        sta i1                  ; zakres znakow
dust1   ldx i1
        lda du_od,x
        sta kp
dust2   jsr du_zrob
        inc kp
        ldx i1
        lda kp
        cmp du_do,x
        bne dust2
        inc i1
        lda i1
        cmp #DUZAK
        bne dust1
        rts
; najwazniejsze najpierw: gdyby zabraklo miejsca, dalsze cwiartki beda puste
du_od   .byte 32, 65,  0, 128, 27, 146
du_do   .byte 64, 91, 27, 146, 32, 157
DUZAK   = du_do-du_od

; cztery cwiartki znaku kp
du_zrob lda kp                  ; jego 8 bajtow z drugiego zestawu
        sta adr
        lda #0
        ldx #4
-       asl adr
        rol a
        dex
        bne -
        ora #(>V_ZEST)+$10
        sta adr+1
        jsr vadres
        ldy #0
-       jsr vczyt
        sta seg_id,y
        iny
        cpy #8
        bne -
        lda #0
        jsr du_cw
        ldx kp
        sta mapa_du,x
        lda #1
        jsr du_cw
        ldx kp
        sta mapa_du+DUZE,x
        lda #2
        jsr du_cw
        ldx kp
        sta mapa_du+2*DUZE,x
        lda #3
        jsr du_cw
        ldx kp
        sta mapa_du+3*DUZE,x
        rts

; A = cwiartka (bit 0: prawa, bit 1: dolna) -> A = jej numer; nowa dopisuje do zestawu
du_cw   sta tmp
        asl a
        and #4
        tay
        ldx #4                  ; cztery rzedy po 4 punkty do licz/liczh
-       lda seg_id,y
        lsr tmp
        php
        bcs +                   ; prawa: dolne 4 bity na gore
        and #$f0
        bcc ++
+       asl a
        asl a
        asl a
        asl a
+       plp
        rol tmp
        sta seg_k,x
        iny
        dex
        bne -
        lda seg_k+3
        lsr a
        lsr a
        lsr a
        lsr a
        ora seg_k+4
        sta licz
        lda seg_k+1
        lsr a
        lsr a
        lsr a
        lsr a
        ora seg_k+2
        sta liczh
        ldx cwn                 ; czy taka juz jest
        beq dunowa
-       dex
        lda seg_wl,x
        cmp licz
        bne +
        lda seg_wh,x
        cmp liczh
        beq dujest
+       txa
        bne -
dunowa  ldx cwn
        cpx #CWMAKS
        bcc +
        lda #0                  ; pierwsza jest pusta (ze spacji)
        rts
+       lda licz
        sta seg_wl,x
        lda liczh
        sta seg_wh,x
        jsr du_kod              ; gdzie lezy jej wzor
        ldy #>V_ZEST
        bcc +
        ldy #(>V_ZEST)+$10
+       sta adr
        lda #0
        ldx #4
-       asl adr
        rol a
        dex
        bne -
        sty adr+1
        ora adr+1
        sta adr+1
        jsr vadres
        ldx #4
dun1    lda seg_k,x             ; 4 punkty na 8
        ldy #4
-       asl a
        php
        rol tmp2
        plp
        rol tmp2
        dey
        bne -
        lda tmp2
        jsr vpisz
        jsr vpisz
        dex
        bne dun1
        ldx cwn
        inc cwn
dujest  txa
        rts

; X = numer cwiartki -> A = kod znaku, C = zestaw (1 = drugi)
du_kod  txa
        cmp #128
        bcs +
        ora #$80
        rts
+       adc #DUWOLNE-128-1      ; C=1
        sec
        rts

; znak i atrybut kolumny X skladanego wiersza, w rzedzie "rzad"
du_znak lda lin_du,x
        beq duzw
        stx tmp
        jsr du_nr
        jsr du_kod
        ldx tmp
        rts
duzw    lda rzad                ; zwykly znak stoi w dolnym rzedzie
        lsr a
        lda lin_zn,x
        bcc +
        lda #' '
+       rts
du_atr  lda lin_du,x
        beq +
        stx tmp
        jsr du_nr
        cpx #128                ; C=0: pierwszy zestaw
        ldx tmp
        lda lin_at,x
        bcs ++
        and #255-MALE
        jmp ++
+       lda lin_at,x
+       ldy rzad                ; podkreslenie tylko na dole
        dey
        bne +
        and #255-PODKR
+       rts
; X = kolumna -> X = numer cwiartki
du_nr   lda rzad
        lsr a                   ; 1 -> 0, 2 -> 1
        lda lin_du,x
        ldy lin_zn,x
        bcc dudol
        lsr a
        bcs +
        ldx mapa_du+DUZE,y
        rts
+       ldx mapa_du,y
        rts
dudol   lsr a
        bcs +
        ldx mapa_du+3*DUZE,y
        rts
+       ldx mapa_du+2*DUZE,y
        rts
