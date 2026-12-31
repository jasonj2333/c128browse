; --- drugi bank pamieci (64 KB) ------------------------------------------------------
; Program i zmienne sa w banku 0. W banku 1 leza dane, po ktore siegamy rzadko,
; zawsze calymi stronami po 256 bajtow.
; $0400  zakladki: 16 rekordow
; $1400  historia: 32 adresy
; $3400  adres strony, z ktorej otwarto obrazek
; $3500  jej poczatek z pamieci VDC, 63 strony (obraz.asm)
; $7400  wolne do $feff
B1ZAKL  = $04
B1HIST  = $14
B1ADR   = $34
B1DOK   = $35
ZAKLILE = 16
HISTILE = 32                    ; potega dwojki
        .cerror (HISTILE & (HISTILE-1)) != 0, "HISTILE musi byc potega dwojki"

; Przelaczanie bankow w trakcie petli jest mozliwe tylko we wspolnej pamieci (ponizej $0400),
; wiec b1start kopiuje petle do nieuzywanego bufora BASIC-a.
B1WSP   = $0200
MMUB1   = $ff02                 ; zapis czegokolwiek wlacza uklad pamieci z rejestru $d502
b1start lda #$7f                ; sam RAM banku 1
        sta $d502
        ldx #B1PETK-b1petle-1
-       lda b1petle,x
        sta B1WSP,x
        dex
        bpl -
        rts
b1petle .logical B1WSP
b1pcz   sta MMUB1
        lda (zr),y
        stx MMU
        sta (cel),y
        iny
        bne b1pcz
        rts
b1ppi   lda (cel),y
        sta MMUB1
        sta (zr),y
        stx MMU
        iny
        bne b1ppi
        rts
        .here
B1PETK

; A = strona w banku 1, X = strona bufora w banku 0
b1czyt  jsr b1wsk
        jmp b1pcz
b1pisz  jsr b1wsk
        jmp b1ppi

b1wsk   sta zr+1
        stx cel+1
        ldy #0
        sty zr
        sty cel
        ldx #$0e                ; zwykly uklad pamieci programu
        rts
