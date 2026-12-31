; --- drugi bank pamieci (64 KB) ------------------------------------------------------
; Program i zmienne sa w banku 0. W banku 1 leza dane, po ktore siegamy rzadko,
; zawsze calymi stronami po 256 bajtow.
; $0400  zakladki: 16 rekordow
; $1400  historia: 32 adresy
; $3400  wolne do $feff
B1ZAKL  = $04
B1HIST  = $14
ZAKLILE = 16
HISTILE = 32                    ; potega dwojki
        .cerror (HISTILE & (HISTILE-1)) != 0, "HISTILE musi byc potega dwojki"

; A = strona w banku 1, X = strona bufora w banku 0
b1czyt  jsr b1wsk
-       lda #zr
        ldx #1
        jsr INDFET              ; A = bajt z (zr),y w banku 1
        sta (cel),y
        iny
        bne -
        rts

b1pisz  jsr b1wsk
        lda #zr
        sta INDSTAW
-       lda (cel),y
        ldx #1
        jsr INDSTA
        iny
        bne -
        rts

b1wsk   sta zr+1
        stx cel+1
        ldy #0
        sty zr
        sty cel
        rts
