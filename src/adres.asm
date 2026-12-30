; --- adresy --------------------------------------------------------------------
; (zr) = odsylacz ze strony "adres" -> pelny adres w "nowy". C=1: tego rodzaju adresu nie obslugujemy
rozwin  ldy #0                  ; czy jest rodzaj, np. "mailto:"
-       lda (zr),y
        beq rozwzg
        cmp #'/'
        beq rozwzg
        cmp #'?'
        beq rozwzg
        cmp #'#'
        beq rozwzg
        cmp #':'
        beq +
        iny
        bne -
+       cpy #4
        beq +
        cpy #5
        bne roznie
+       ldy #3                  ; http albo https
-       lda (zr),y
        jsr mala
        cmp t_httpa,y
        bne roznie
        dey
        bpl -
        ldy #4
        lda (zr),y
        cmp #':'
        beq +
        jsr mala
        cmp #'s'
        bne roznie
        ldx #0                  ; https od razu przez posrednik
-       lda t_httpsa,x
        sta nowy,x
        inx
        cpx #8
        bne -
        ldy #8
        jsr rozkop
        jmp przez_posred
+       iny
        ldx #0                  ; "http://" i dalszy ciag
rozdal  jsr rozhttp
        iny
        iny
        jsr rozkop
        jmp popraw_adres
roznie  sec
        rts
rozhttp ldx #0
-       lda t_httpa,x
        sta nowy,x
        inx
        cpx #7
        bne -
        rts

; odsylacz wzgledny
rozwzg  ldy #0
        lda (zr),y
        beq roznie
        cmp #'#'                ; miejsce na tej samej stronie
        beq roznie
        cmp #'/'
        bne rozkat
        iny
        lda (zr),y
        cmp #'/'
        beq rozdwa
        ldx #7                  ; /sciezka: zostaje sam serwer
-       lda adres,x
        beq +
        cmp #'/'
        beq +
        inx
        bne -
+       jsr rozbaza
        ldy #0
        jmp rozkop
rozdwa  ldy #0                  ; //serwer/sciezka
        jmp rozdal

rozkat  pha
        ldx #7                  ; koniec sciezki bez zapytania
-       lda adres,x
        beq +
        cmp #'?'
        beq +
        inx
        bne -
+       pla
        cmp #'?'
        bne +
        jsr rozbaza
        jmp rozkop0
+       jsr roznad              ; za ostatnim "/"
        ldy #7                  ; w1 = poczatek sciezki, za nazwa serwera
-       lda adres,y
        iny
        cmp #'/'
        bne -
        sty w1
        ldy #0
rozkrop lda (zr),y              ; "./" i "../" na poczatku
        cmp #'.'
        bne rozkon
        iny
        lda (zr),y
        cmp #'/'
        beq rozk1
        cmp #'.'
        bne rozkdey
        iny
        lda (zr),y
        beq +
        cmp #'/'
        bne rozkdd
+       cpx w1                  ; katalog wyzej, ale nie wyzej niz serwer
        beq +
        dex
        jsr roznad
+       lda (zr),y
        beq rozkon
rozk1   iny
        bne rozkrop
rozkdd  dey
rozkdey dey
rozkon  sty tmp
        jsr rozbaza
        ldy tmp
        jmp rozkop
rozkop0 ldy #0
        jmp rozkop

; cofa X za ostatni "/", ale nie przed poczatek sciezki
roznad  lda adres-1,x
        cmp #'/'
        beq +
        dex
        cpx #7
        bne roznad
+       rts

; pierwsze X znakow "adres" do "nowy"
rozbaza stx tmp2
        ldx #0
-       cpx tmp2
        beq +
        lda adres,x
        sta nowy,x
        inx
        bne -
+       rts

; dopisuje (zr),y do nowy od X; "#..." odpada, spacja staje sie %20
rozkop  lda (zr),y
        beq rozkk
        cmp #'#'
        beq rozkk
        cpx #245
        bcs rozkk
        cmp #' '
        bne +
        lda #'%'
        sta nowy,x
        inx
        lda #'2'
        sta nowy,x
        inx
        lda #'0'
+       sta nowy,x
        inx
        iny
        bne rozkop
rozkk   lda #0
        sta nowy,x
        clc
        rts

; dopisuje brakujace "http://" i "/" po nazwie serwera; C=0
popraw_adres
        ldx #6
-       lda nowy,x
        cmp t_httpa,x
        bne popb
        dex
        bpl -
        bmi popsl
popb    ldx #7                  ; "https://..." wpisane recznie: przez posrednik
-       lda nowy,x
        cmp t_httpsa,x
        bne popbrak
        dex
        bpl -
        jmp przez_posred
popbrak ldx #244                ; przesuwamy o 7 znakow
-       lda nowy,x
        sta nowy+7,x
        dex
        cpx #$ff
        bne -
        lda #0
        sta nowy+252
        jsr rozhttp
popsl   ldx #7
-       lda nowy,x
        beq popdod
        cmp #'/'
        beq popok
        cmp #'?'
        beq popzap
        inx
        bne -
popdod  lda #'/'
        sta nowy,x
        lda #0
        sta nowy+1,x
popok   clc
        rts
popzap  stx tmp                 ; http://serwer?x -> http://serwer/?x
        ldx #250
-       lda nowy,x
        sta nowy+1,x
        dex
        cpx tmp
        bcs -
        lda #'/'
        sta nowy+1,x
        clc
        rts

t_httpa .text "http://"
