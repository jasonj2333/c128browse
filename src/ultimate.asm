; --- Ultimate II+ (Command Interface) -------------------------------------------
U_STAN  = $df1c                 ; stan (odczyt), sterowanie (zapis)
U_POLEC = $df1d                 ; bajty polecenia (zapis)
U_IDENT = $df1d                 ; znak rozpoznawczy (odczyt)
U_DANE  = $df1e
U_STATUS = $df1f
U_ZNAK  = $c9

upolacz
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
        jsr zapytanie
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

; nastepna porcja z gniazda: do 512 bajtow. C=1: koniec, "blad" = 0 albo numer bledu
udoczyt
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

urozlacz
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
