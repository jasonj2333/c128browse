; --- skladanie wierszy ------------------------------------------------------------
nowy_dokument
        lda #0
        sta dok
        sta dok+1
        sta jestdalej
        sta pelne
        sta kol
        sta wciecie
        sta bylo
        sta byltekst
        sta bylpet
        sta ostsp
        sta spczeka
        sta rvs
        sta lnk
        sta pre
        sta dotyt
        sta tytn
        sta baza
        sta baza+1
        sta numcz
        sta nagl
        sta duzy
        jsr zeruj_odn
        lda #1
        sta ostpusta            ; bez pustych wierszy na poczatku
        sta zestaw
        jsr kol_start
        ldx czn
        lda czl,x
        sta pomin
        lda czh,x
        sta pomin+1
        rts

zeruj_odn
        lda #0
        sta odn
        sta segn
        sta pula
        lda #>ODNPULA
        sta pula+1
        rts

; wstawia znak gl/ga/gi; gdy wiersz jest pelny, najpierw go lamie
; wstaw1: zawsze zwykla wielkosc; wstaw: wedlug gd, duzy znak zajmuje dwie kolumny
wstaw1  lda #0
        sta gd
wstaw   lda kol
        clc
        adc gd
        cmp maks
        bcc +
        jsr zawin
+       ldx kol
        lda gd
        jsr wstpol
        lda gd
        beq +
        lda #2
        jsr wstpol
+       stx kol
        lda #1
        sta bylo
        rts

wstpol  sta lin_du,x
        lda gl
        sta lin_zn,x
        lda ga
        sta lin_at,x
        lda gi
        sta lin_ln,x
        inx
        rts

; lamie wiersz za ostatnia spacja, a jej nie ma - w tym miejscu
zawin   lda ostsp
        beq zawbez
        cmp wciecie
        bne +
zawbez  jmp wypchnij
+
        sta w1
        tax                     ; slowo do przeniesienia
        ldy #0
-       cpx kol
        beq +
        lda lin_zn,x
        sta prz_zn,y
        lda lin_at,x
        sta prz_at,y
        lda lin_ln,x
        sta prz_ln,y
        lda lin_du,x
        sta prz_du,y
        inx
        iny
        bne -
+       sty w2
        ldx w1                  ; bez spacji, na ktorej lamiemy
        dex
        lda lin_du,x
        beq +
        dex
+       stx kol
        lda #0
        sta odnzer
        jsr wypchnij
        ldy #0
        ldx kol
-       cpy w2
        beq +
        lda prz_zn,y
        sta lin_zn,x
        lda prz_at,y
        sta lin_at,x
        lda prz_du,y
        sta lin_du,x
        lda prz_ln,y
        beq zaw1
        lda odnzer              ; po pominietym wierszu numeracja zaczela sie od nowa
        beq zaw0
        lda lnk
        jmp zaw1
zaw0    lda prz_ln,y
zaw1    sta lin_ln,x
        inx
        iny
        bne -
+       stx kol
        cpy #0
        beq +
        lda #1
        sta bylo
+       rts

; konczy wiersz (bez wzgledu na to, czy cos w nim jest) i zaczyna nastepny
wypchnij
        jsr zapisz_wiersz
        lda #0
        sta bylo
        sta byltekst
        sta bylpet
        sta ostsp
        tax
-       cpx wciecie
        beq +
        lda #' '
        sta lin_zn,x
        lda #MALE|BIALY
        sta lin_at,x
        lda #0
        sta lin_ln,x
        sta lin_du,x
        inx
        bne -
+       stx kol
        rts

; <br>: zawsze nowy wiersz
nl      jsr wypchnij
        lda #0
        sta rvs
        sta spczeka
        rts
; nowy wiersz tylko wtedy, gdy w biezacym cos jest
nl_m    lda bylo
        bne nl
        sta spczeka
        rts
; odstep: jeden pusty wiersz
akapit  jsr nl_m
        lda ostpusta
        beq nl
        rts

; zapisuje zlozony wiersz do dokumentu w pamieci VDC
zapisz_wiersz
        lda bylo
        eor #1
        sta ostpusta
        lda nagl
        beq +
        jsr nag_wiersz
+       ldx #0                  ; czy sa w nim duze litery
-       cpx kol
        bcs zaprz0
        lda lin_du,x
        bne +
        inx
        bne -
+       lda #1
        jsr zaprzad
        lda #2
        .byte $2c               ; pomija lda #0
zaprz0  lda #0
zaprzad sta rzad
        lda pelne
        bne zapk
        lda pomin
        ora pomin+1
        beq zapw
        lda pomin               ; wiersz z poprzedniej czesci
        bne +
        dec pomin+1
+       dec pomin
        lda pomin               ; slowo z ostatniego pominietego wiersza moze przejsc
        ora pomin+1             ; na pierwszy pokazany, wiec jego odsylacze zostaja
        beq zapk
        lda #1
        sta odnzer
        lda baza
        clc
        adc odn
        sta baza
        bcc +
        inc baza+1
+       jsr zeruj_odn
        lda lnk
        beq zapk
        lda baza
        bne +
        dec baza+1
+       dec baza
        jmp dodaj_odn           ; odsylacz, ktory ciagnie sie do nastepnego wiersza
zapk    rts

zapw    lda dok
        ldx rzad
        dex
        bne +
        clc                     ; duze litery: oba rzedy w tej samej czesci strony
        adc #1
+       tax
        lda dok+1
        cmp #>DOKMAX
        bcc +
        cpx #<DOKMAX
        bcc +
zappel  lda #1
        sta pelne
        rts
+       lda #0                  ; polozenie: widok 40 kolumn i sama grafika PETSCII na srodku
        sta przes
        lda maks
        cmp #40
        beq zapsr
        lda bylpet
        beq zapseg
        lda byltekst
        bne zapseg
        lda kol
        cmp #41
        bcs zapseg
zapsr   lda #20
        sta przes

zapseg  ldx #0                  ; kawalki odsylaczy
zaps1   cpx kol
        bcs zapvdc
        lda lin_ln,x
        beq zaps3
        ldy segn
        cpy #MAXSEG
        bcs zappel
        sta seg_id,y
        sta tmp
        txa
        clc
        adc przes
        sta seg_k,y
        lda dok
        sta seg_wl,y
        lda dok+1
        sta seg_wh,y
        stx tmp2
-       inx
        cpx kol
        bcs +
        lda lin_ln,x
        cmp tmp
        beq -
+       txa
        sec
        sbc tmp2
        sta seg_d,y
        inc segn
        jmp zaps1
zaps3   inx
        bne zaps1

zapvdc  lda dok
        sta mn
        lda dok+1
        sta mn+1
        jsr razy80
        lda mn
        clc
        adc #<D_ZN
        sta adr
        lda mn+1
        adc #>D_ZN
        sta adr+1
        jsr vadres
        lda #' '
        ldy przes
        jsr zapile
        ldx #0
-       cpx kol
        bcs +
        jsr du_znak
        jsr vpisz
        inx
        bne -
+       jsr zapresz
        lda #' '
        jsr zapile
        lda mn
        clc
        adc #<D_AT
        sta adr
        lda mn+1
        adc #>D_AT
        sta adr+1
        jsr vadres
        lda #MALE|BIALY
        ldy przes
        jsr zapile
        ldx #0
-       cpx kol
        bcs +
        jsr du_atr
        jsr vpisz
        inx
        bne -
+       jsr zapresz
        lda #MALE|BIALY
        jsr zapile

        lda dok+1               ; poczatek strony widac juz w czasie pobierania
        bne +
        lda dok
        cmp #WYS
        bcs +
        sta w4
        tay
        iny
        lda #0
        sta w4+1
        jsr wiersz_na_ekran
+       inc dok
        bne +
        inc dok+1
+       rts
zapresz lda #80
        sec
        sbc przes
        sec
        sbc kol
        tay
        rts
zapile  cpy #0
        beq +
-       jsr vpisz
        dey
        bne -
+       rts

; --- tekst ----------------------------------------------------------------------
; A = znak ASCII ze strony
ascii   cmp #' '
        bne +
        jmp odstep
+       bcs +
        jmp odstepc
+
        jsr ascii_ekr
; A = kod znaku w drugim zestawie
tekst_zn
        ldx dotyt
        beq +
        jmp do_tytulu
+       pha
        lda spczeka
        beq tekst1
        lda #0
        sta spczeka
        lda bylo
        beq tekst1
        lda kol
        clc
        adc spdu
        cmp maks
        bcc +
        jsr wypchnij            ; spacja na koncu wiersza znika
        jmp tekst1
+       lda #' '
        sta gl
        lda spat
        sta ga
        lda spln
        sta gi
        lda spdu
        sta gd
        jsr wstaw
        lda kol
        sta ostsp
tekst1  lda numcz
        beq +
        jsr pisz_numer
+       pla
        sta gl
        jsr atrybut
        sta ga
        lda lnk
        sta gi
        lda duzy
        sta gd
        jsr wstaw
        lda #1
        sta byltekst
        rts

atrybut lda lnk
        beq +
        lda klnk
        ora #MALE|PODKR
        bne ++
+       lda kolor
        ora #MALE
+       ora rvs
        ldx nagl
        dex
        bne +
        ora #NEG                ; h1 to pasek
+       rts

odstepc ldx pre
        beq odstep
        cmp #10
        beq prenl
        cmp #9
        beq pretab
        rts
prenl   jmp nl
pretab  lda #' '
        jsr tekst_zn
        lda dotyt               ; tytul nie zmienia kolumny: wystarczy jedna spacja
        bne odstk
        lda duzy
        eor #7                  ; duze litery ida co dwie kolumny
        and kol
        bne pretab
        rts
odstep  ldx pre
        beq +
        lda #' '
        jmp tekst_zn
+       ldx dotyt
        bne odstyt
        cmp #' '
        beq +
        lda spczeka             ; sam koniec wiersza to slabsza spacja
        bne odstk
        lda #1
        bne ++
+       lda #2
+       sta spczeka
        jsr atrybut
        sta spat
        lda duzy
        sta spdu
        lda lnk
        sta spln
odstk   rts
odstyt  ldx tytn
        beq odstk
        lda tytul-1,x
        cmp #' '
        beq odstk
        lda #' '
do_tytulu
        ldx tytn
        cpx #46
        bcs odstk
        sta tytul,x
        lda #0
        sta tytul+1,x
        inc tytn
        rts

; --- PETSCII --------------------------------------------------------------------
petscii cmp #$20
        bcs +
        jmp petst
+       cmp #$80
        bcc petlow
        cmp #$a0
        bcs +
        jmp petst
+       cmp #$ff
        beq petpi
        cmp #$c0
        bcs +
        sec                     ; $a0-$bf -> $60-$7f
        sbc #$40
        bne petzn
+       and #$7f                ; $c0-$fe -> $40-$7e
        bpl petzn
petpi   lda #$5e
        bne petzn
petlow  cmp #$40
        bcc petzn
        cmp #$60
        bcs +
        and #$1f                ; $40-$5f -> $00-$1f
        bpl petzn
+       sec                     ; $60-$7f -> $40-$5f
        sbc #$20
petzn   pha
        lda spczeka             ; prawdziwa spacja sprzed znacznika zostaje, koniec wiersza nie
        cmp #2
        bne petz1
        lda bylo
        beq petz1
        lda #' '
        sta gl
        lda spat
        sta ga
        lda spln
        sta gi
        lda spdu
        sta gd
        jsr wstaw
petz1   lda #0
        sta spczeka
        lda bylo                ; <h1> zaczety grafika: bez spacji na brzegu
        bne +
        ldx nagl
        dex
        bne +
        stx wciecie
        stx kol
+
        lda byltekst            ; sama grafika ma 40 kolumn, jak na C64
        bne +
        lda kol
        cmp #40
        bcc +
        jsr wypchnij
+       pla
        sta gl
        lda kolor
        ora rvs
        ldx zestaw
        beq +
        ora #MALE
+       sta ga
        lda lnk
        sta gi
        lda #0                  ; grafiki nie lamiemy na spacjach
        sta ostsp
        jsr wstaw1
        lda #1
        sta bylpet
petk    rts

petst   ldx #PETILE-1
-       cmp petkod,x
        beq petkol
        dex
        bpl -
        cmp #13
        beq petcr
        cmp #141
        beq petcr
        cmp #14
        beq petmale
        cmp #142
        beq petduze
        cmp #18
        beq petneg
        cmp #146
        beq petpoz
        cmp #17
        beq petdol
        cmp #29
        beq petpraw
        cmp #157
        bne petk
        ldx kol                 ; kursor w lewo
        beq petk
        dec kol
        rts
petkol  lda petbar,x
        sta kolor
        rts
petcr   jmp nl
petmale lda #1
        bne +
petduze lda #0
+       sta zestaw
        rts
petneg  lda #NEG
        bne +
petpoz  lda #0
+       sta rvs
        rts
petpraw lda #' '                ; kursor w prawo i w dol zostawia puste pola
        jmp petzn
petdol  lda kol
        sta w1
        jsr nl
        lda w1                  ; dalej niz kolumna 40 stoi tylko kursor z wiersza z tekstem, wiec nowy
        cmp #41                 ; wiersz tez liczymy jako tekst, bo grafika lamie sie co 40 kolumn
        bcc +
        sta byltekst
+
-       lda kol
        cmp w1
        bcs petk
        lda w1
        pha
        lda #' '
        jsr petzn
        pla
        sta w1
        jmp -

; kolory VIC jako najblizsze kolory VDC
petkod  .byte 144, 5, 28, 159, 156, 30, 31, 158, 129, 149, 150, 151, 152, 153, 154, 155
petbar  .byte 0,  15, 8,  7,   11,  4,  2,  13,  12,  12,  9,   1,   14,  5,   3,   14
PETILE  = petbar-petkod

; --- strona -----------------------------------------------------------------------
czytaj_strone
        lda #<strkon
        ldy #>strkon
        jsr ustaw_koniec
        ldx typ
        dex
        beq str1
        stx pre                 ; zwykly tekst
-       lda pelne
        bne strpel
        jsr bajt
        jsr znak
        jmp -
str1    lda pelne
        bne strpel
        jsr bajt
        cmp #'<'
        beq strzn
        cmp #'&'
        beq strenc
        jsr znak
        jmp str1
strzn   jsr znacznik
        jmp str1
strenc  jsr encja
        jmp str1
strkon  lda #0                  ; koniec danych
        sta dotyt
        lda pelne
        bne strpel
        jsr nl_m
        lda pelne
        beq +
strpel  sta jestdalej
+       rts

; A = bajt tekstu w UTF-8
znak    cmp #$80
        bcs +
        jmp ascii
+       cmp #$c2
        bcc znzle
        cmp #$e0
        bcc zn2
        cmp #$f0
        bcc zn3
        jsr znciag              ; 4 bajty: emoji i podobne
        bcs znzle
        jsr znciag
        bcs znzle
        jsr znciag
znzle   lda #'?'
        jmp tekst_zn
zn3     and #$0f
        sta kp
        lda #0
        sta kp+1
        jsr znciag
        bcs znzle
        jsr doklej
        jmp znost
zn2     and #$1f
        sta kp
        lda #0
        sta kp+1
znost   jsr znciag
        bcs znzle
        jsr doklej
        jmp unikod
doklej  sta tmp
        ldx #6                  ; kp = kp*64 + 6 bitow
-       asl kp
        rol kp+1
        dex
        bne -
        lda kp
        ora tmp
        sta kp
        rts
; C=0: A = 6 bitow z bajtu dalszego ciagu; C=1: to nie on (bajt wraca)
znciag  jsr bajt
        cmp #$80
        bcc +
        cmp #$c0
        bcs +
        and #$3f
        clc
        rts
+       jsr cofnij_bajt
        sec
        rts

; znak o kodzie Unicode kp
unikod  lda kp+1
        bne +
        lda kp
        bmi +
        jmp ascii
+       lda kp+1
        cmp #2
        bcs uni20
        lsr a                   ; $a0-$17f
        lda kp
        bcs +
        cmp #$a0
        bcc unizle
        sbc #$a0
        tax
        lda unitab,x
        jmp tekst_zn
+       cmp #$80
        bcs unizle
        tax
        lda unitab+$60,x
        jmp tekst_zn
uni20   ldx #UNIILE-1
-       lda unih,x
        cmp kp+1
        bne +
        lda unil,x
        cmp kp
        beq ++
+       dex
        bpl -
        lda kp+1                ; BOM
        cmp #$fe
        beq unik
unizle  lda #'?'
        jmp tekst_zn
+       lda unizn,x
        beq unik
        cpx #UNIWIEL
        bcs +
        jsr tekst_zn            ; wielokropek
        lda #'.'
        jsr tekst_zn
        lda #'.'
+       jmp tekst_zn
unik    rts

; &nazwa; albo &#liczba;
encja   ldy #0
-       jsr bajt
        cmp #';'
        beq encj1
        cmp #'#'
        beq +
        jsr czy_alfa
        bcs encjz
+       sta nazwa,y
        iny
        cpy #11
        bne -
        beq encj0
encjz   jsr cofnij_bajt         ; bez srednika
encj0   lda #0
        sta nazwa,y
        cpy #0
        beq encjd
        jsr encszuk
        bcc encjd
        rts
encj1   lda #0
        sta nazwa,y
        cpy #0
        beq +
        jsr encszuk
        bcc +
        rts
+       jsr encjd               ; nieznana: doslownie, razem ze srednikiem
        lda #';'
        jmp ascii
encjd   lda #'&'
        jsr ascii
        ldy #0
-       lda nazwa,y
        beq +
        sty w3
        jsr ascii
        ldy w3
        iny
        bne -
+       rts

; C=1: rozpoznana i wypisana
encszuk lda nazwa
        cmp #'#'
        beq encl
        lda #<encje
        sta zr
        lda #>encje
        sta zr+1
encs1   ldy #0
        lda (zr),y
        beq encsn
-       lda (zr),y
        cmp nazwa,y
        bne +
        iny
        cmp #0
        bne -
        lda (zr),y
        sta kp
        iny
        lda (zr),y
        sta kp+1
encsw   jsr unikod
        sec
        rts
+
-       lda (zr),y              ; nastepna nazwa
        beq +
        iny
        bne -
+       tya
        clc
        adc #3
        adc zr
        sta zr
        bcc encs1
        inc zr+1
        bne encs1
encsn   clc
        rts
encl    lda #0
        sta kp
        sta kp+1
        ldy #1
        lda nazwa,y
        beq encsn
        ora #$20
        cmp #'x'
        beq enchex
-       lda nazwa,y             ; dziesietnie: kp = kp*10 + cyfra
        beq encsw
        sec
        sbc #'0'
        bcc encsn
        cmp #10
        bcs encsn
        pha
        lda kp
        sta tmp
        lda kp+1
        sta tmp2
        asl kp
        rol kp+1
        asl kp
        rol kp+1
        lda kp
        clc
        adc tmp
        sta kp
        lda kp+1
        adc tmp2
        sta kp+1
        asl kp
        rol kp+1
        pla
        clc
        adc kp
        sta kp
        bcc +
        inc kp+1
+       iny
        bne -
enchex  iny
        lda nazwa,y
        beq encsw
        jsr cyfrahex
        bcs encsn
        ldx #4
-       asl kp
        rol kp+1
        dex
        bne -
        ora kp
        sta kp
        jmp enchex

; C=0: A = wartosc cyfry szesnastkowej
cyfrahex
        cmp #'0'
        bcc cyfzle
        cmp #'9'+1
        bcc +
        ora #$20
        cmp #'a'
        bcc cyfzle
        cmp #'g'
        bcs cyfzle
        sbc #'a'-10-1           ; C=0
        clc
        rts
+       and #$0f
        clc
        rts
cyfzle  sec
        rts

; C=0: A jest litera albo cyfra
czy_alfa
        cmp #'0'
        bcc cyfzle
        cmp #'9'+1
        bcc +
        cmp #'A'
        bcc cyfzle
        cmp #'Z'+1
        bcc +
        cmp #'a'
        bcc cyfzle
        cmp #'z'+1
        rts
+       clc
        rts

; --- znaczniki --------------------------------------------------------------------
znacznik
        jsr bajt
        cmp #'!'
        beq znkom
        cmp #'?'
        beq zndok
        cmp #'/'
        beq +
        jsr czy_alfa
        bcc +
        jsr cofnij_bajt         ; zwykly znak "<"
        lda #'<'
        jmp ascii
+       ldy #0
-       jsr mala
        cpy #14
        bcs +
        sta nazwa,y
        iny
+       jsr bajt
        jsr czy_alfa
        bcc -
        pha
        lda #0
        sta nazwa,y
        pla
        jsr cofnij_bajt
        ldx #6
-       lda nazwa,x
        cmp n_petscii,x
        bne +
        dex
        bpl -
        jmp znpet
+       jsr atrybuty
        jmp wykonaj

zndok   jsr bajt
        cmp #'>'
        bne zndok
        rts
znkom   jsr bajt                ; <!DOCTYPE ...> albo <!-- komentarz -->
        cmp #'-'
        beq +
        cmp #'>'
        bne zndok
        rts
+       jsr bajt
        cmp #'-'
        bne zndok
znkom1  ldy #0
-       jsr bajt
        cmp #'-'
        bne +
        iny
        bne -
        ldy #2
        bne -
+       cmp #'>'
        bne znkom1
        cpy #2
        bcc znkom1
        rts

; <petscii%xx%xx ...>, dowolnie dlugi
znpet   jsr bajt
        cmp #'>'
        beq +
        cmp #'%'
        bne znpet
        jsr bajt
        jsr cyfrahex
        bcs znpetz
        asl a
        asl a
        asl a
        asl a
        sta w2
        jsr bajt
        jsr cyfrahex
        bcs znpetz
        ora w2
        jsr petscii
        lda pelne
        beq znpet
+       rts
znpetz  cmp #'>'
        bne znpet
        rts

; atrybuty znacznika; zapamietuje href i alt
atrybuty
        lda #0
        sta href
        sta alt
        lda #$ff
        ldx #4
-       sta akol,x
        dex
        bpl -
atr1    jsr bajt
        cmp #'>'
        beq atrk
        cmp #'!'
        bcc atr1
        cmp #'/'
        beq atr1
        ldy #0
-       jsr mala
        cpy #14
        bcs +
        sta atryb,y
        iny
+       jsr bajt
        cmp #'='
        beq atrw
        cmp #'>'
        beq atrk
        cmp #'!'
        bcs -
-       jsr bajt                ; spacje przed "="
        cmp #'!'
        bcc -
        cmp #'='
        beq atrw
        jsr cofnij_bajt
        jmp atr1
atrk    rts
atrw    lda #0
        sta atryb,y
        ldx #0                  ; w3: 0 = pomijamy, 1 = href, 2 = alt
        stx w3
        lda atryb
        cmp #'h'
        bne +
        lda atryb+1
        cmp #'r'
        bne atrw1
        lda atryb+4
        bne atrw1
        inc w3
+       cmp #'s'                ; src obrazka trafia tam, gdzie href
        bne +
        lda atryb+1
        cmp #'r'
        bne atrw1
        lda atryb+2
        cmp #'c'
        bne atrw1
        lda atryb+3
        bne atrw1
        inc w3
+       cmp #'a'
        bne atrw1
        lda atryb+1
        cmp #'l'
        bne atrw1
        lda atryb+3
        bne atrw1
        lda #2
        sta w3
atrw1   lda w3
        bne atrw3
        jsr atr_kolor
atrw3   jsr bajt
        cmp #'!'
        bcc atrw3
        ldy #0
        sty w2                  ; 0 = bez cudzyslowu
        cmp #'"'
        beq atrcud
        cmp #"'"
        beq atrcud
atrw2   cmp #'>'
        beq atrwk
        cmp #'!'
        bcc atrwk1
        jsr atrzap
        jsr bajt
        jmp atrw2
atrcud  sta w2
-       jsr bajt
        cmp w2
        beq atrwk1
        jsr atrzap
        jmp -
atrwk   jsr atrzak
        rts
atrwk1  jsr atrzak
        jmp atr1
; dopisuje znak do wartosci; &amp; w adresie staje sie samym &
atrzap  ldx w3
        beq atrzk
        dex
        bne atralt
        cpy #245
        bcs atrzk
        sta href,y
        iny
        cpy #5
        bcc atrzk
        ldx #4
        cmp #';'
        bne atrzk
        tya
        pha
-       dey
        lda href,y
        cmp t_amp,x
        bne +
        dex
        bpl -
        pla
        sec
        sbc #4
        tay
        rts
+       pla
        tay
atrzk   rts
atralt  dex
        beq +
        cpy #15                 ; nazwa koloru
        bcs atrzk
        jsr mala
        sta kolnaz,y
        iny
        rts
+       cpy #46
        bcs atrzk
        sta alt,y
        iny
        rts
atrzak  ldx w3
        beq atrzk
        lda #0
        dex
        bne +
        sta href,y
        rts
+       dex
        beq +
        jmp atr_kolzak
+       sta alt,y
        rts
t_amp   .text "&amp;"

; szuka nazwy w tablicy i wywoluje jej podprogram
wykonaj lda #<znaczniki
        sta zr
        lda #>znaczniki
        sta zr+1
wyk1    ldy #0
        lda (zr),y
        beq atrzk               ; nieznany znacznik pomijamy
-       lda (zr),y
        cmp nazwa,y
        bne +
        iny
        cmp #0
        bne -
        lda (zr),y
        sta wykskok+1
        iny
        lda (zr),y
        sta wykskok+2
wykskok jmp $ffff
+
-       lda (zr),y
        beq +
        iny
        bne -
+       tya
        clc
        adc #3
        adc zr
        sta zr
        bcc wyk1
        inc zr+1
        bne wyk1

zb      lda knagl
        sta kolor
        rts
zbk     lda kbaz                ; kolor tekstu strony albo najblizszego <font>
        sta kolor
        rts
zstrong ldx ktlo
        lda dom_strong,x
        cmp kbaz                ; taki sam jak tekst dookola: wtedy jak <b>
        beq zb
        sta kolor
        rts

; naglowki: h1 pasek przez cala szerokosc, h2 kreska pod spodem, h3-h6 same kolory
zh      lda nazwa+1             ; "h1" - "h6"
        and #7
zhnr    pha
        jsr zhkon               ; poprzedni moze byc niezamkniety
        jsr akapit
        pla
        sta nagl
        lda kbaz
        sta hbaz
        lda duzy
        sta hduz
        lda #0
        sta duzy
        sta nagdl
        ldx ktlo
        ldy nagl
        dey
        bne +
        sty lin_du
        sty lin_ln              ; h1: tekst odsuniety o jedna spacje od brzegu paska
        lda #' '
        sta lin_zn
        lda #MALE|BIALY
        sta lin_at
        iny
        sty duzy
        sty wciecie
        sty kol
        sty ostsp
+       lda knagl
        ldy nagl
        cpy #4
        bcc zhkol
        lda dom_h4,x
        cpy #4
        beq zhkol
        lda dom_h5,x
        cpy #5
        beq zhkol
        lda dom_h6,x
zhkol   sta kbaz                ; </b> i </a> w srodku wracaja do koloru naglowka
        sta kolor
        rts
zhk     jsr zhkon
        jsr zbk
        jmp akapit

; konczy otwarty naglowek
zhkon   lda nagl
        beq zhkonk
        jsr nl_m
        ldx nagl
        cpx #2
        bne zhkon1
-       lda kol                 ; h2: kreska tak dluga jak najdluzszy wiersz
        cmp nagdl
        bcs +
        lda #$40
        sta gl
        lda kbaz
        ora #MALE
        sta ga
        lda #0
        sta gi
        jsr wstaw1
        jmp -
+       jsr nl_m
        lda #1                  ; kreska zastepuje pusty wiersz pod naglowkiem
        sta ostpusta
        ldx nagl
zhkon1  lda #0
        sta nagl
        dex
        bne +
        sta wciecie
        sta kol
+       lda hduz
        sta duzy
        lda hbaz
        sta kbaz
        sta kolor
zhkonk  rts

; gotowy wiersz naglowka, tuz przed zapisaniem; A = nagl
nag_wiersz
        ldx bylo
        beq zhkonk
        ldx byltekst            ; sama grafika PETSCII zostaje bez zmian
        beq zhkonk
        ldy kol
        cmp #2
        bcs nagw2
        lda lin_ln-1,y          ; h1: pasek do konca wiersza, w kolorze ostatniego znaku
        beq +
        lda kbaz
        bcc ++
+       lda lin_at-1,y
        and #$0f
+       ora #MALE|NEG
        ldx wciecie
        beq +
        sta lin_at
+
-       cpy maks
        bcs +
        sta lin_at,y
        pha
        lda #' '
        sta lin_zn,y
        lda #0
        sta lin_ln,y
        sta lin_du,y
        pla
        iny
        bne -
+       sty kol
        rts
nagw2   bne zhkonk
        cpy nagdl
        bcc zhkonk
        sty nagdl
        rts
zlista  jsr nl_m
        rts
zlistak lda #0
        sta wciecie
        jmp nl_m
zli     lda #0
        sta wciecie
        jsr nl_m
        lda #0                  ; punkt bez odsylacza, w kolorze szarym
        sta gi
        ldx #0
-       stx w3
        lda t_punkt,x
        sta gl
        lda #CIEMNY
        jsr kol_szary
        sta ga
        jsr wstaw1
        ldx w3
        inx
        cpx #3
        bne -
        stx wciecie
        stx ostsp
        lda #0
        sta bylo                ; spacja na poczatku tresci znika
        lda #1
        sta byltekst
        rts
ztd     lda bylo
        beq +
        lda #' '
        jsr tekst_zn
        lda #0
        sta spczeka
        lda #' '
        jmp tekst_zn
+       rts
zhr     jsr nl_m
-       lda #$40                ; kreska
        sta gl
        lda #SZARY
        jsr kol_szary
        sta ga
        lda #0
        sta gi
        jsr wstaw1
        lda kol
        cmp maks
        bne -
        jmp nl
zpre    jsr akapit
        lda #1
        sta pre
        rts
zprek   lda #0
        sta pre
        jmp akapit
zimg    lda lnk                 ; obrazek poza odsylaczem sam staje sie odsylaczem
        bne zimgo
        lda #<href
        ldy #>href
        jsr jest_obraz
        bcs zimgo
        jsr za
        lda #<t_obraz
        ldy #>t_obraz
        jsr pisz
        lda alt
        beq +
        lda #':'
        jsr ascii
        jsr odstep
        jsr zimgt
        jmp zak
+       jsr zimgk
        jmp zak
zimgo   lda alt
        beq zimgkk
        lda #'['
        jsr ascii
zimgt   ldy #0
-       lda alt,y
        beq zimgk
        sty w3
        cmp #$c0
        bcs +
        jsr ascii
        jmp zimgn
+       and #$1f                ; litera z dwoch bajtow UTF-8
        sta kp
        lda #0
        sta kp+1
        inc w3
        lda alt+1,y
        beq zimgk
        and #$3f
        jsr doklej
        jsr unikod
zimgn   ldy w3
        iny
        bne -
zimgk   lda #']'
        jmp ascii
zimgkk  rts

za      lda #0
        sta lnk
        sta numcz
        lda klink
        sta klnk
        lda href
        bne +
        rts
+       lda numery
        sta numcz
; dopisuje href do puli i ustawia lnk
dodaj_odn
        lda odn
        cmp #MAXODN
        bcs dodpel
        lda pula+1
        cmp #PULAKON
        bcs dodpel
        inc odn
        ldx odn
        lda pula
        sta odn_l,x
        lda pula+1
        sta odn_h,x
        ldy #0
-       lda href,y
        sta (pula),y
        iny
        cmp #0
        bne -
        tya
        clc
        adc pula
        sta pula
        bcc +
        inc pula+1
+       stx lnk
        rts
dodpel  lda #1
        sta pelne
        rts
zak     lda #0
        sta lnk
        sta numcz
        jmp zbk

ztyt    lda #1
        sta dotyt
        lda #0
        sta tytn
        sta tytul
        rts
ztytk   lda #0
        sta dotyt
        sta spczeka
        jmp pasek_gora

; <script> i <style>: pomijamy tresc az do znacznika konczacego
zpomin  lda nazwa
        sta w1
        lda nazwa+1
        sta w2
zpom1   jsr bajt
zpom2   cmp #'<'
        bne zpom1
        jsr bajt
        cmp #'/'
        bne zpom2
        jsr bajt
        jsr mala
        cmp w1
        bne zpom2
        jsr bajt
        jsr mala
        cmp w2
        bne zpom2
        jsr bajt
        jsr mala
        cmp #'r'                ; </scr...> albo </sty...>
        beq +
        cmp #'y'
        bne zpom2
+       jmp zndok

zn_     .macro
        .text \1, 0
        .word \2
        .endm
znaczniki
        #zn_ "br", nl
        #zn_ "body", zbody
        #zn_ "font", zfont
        #zn_ "/font", zfontk
        #zn_ "p", akapit
        #zn_ "/p", akapit
        #zn_ "b", zb
        #zn_ "/b", zbk
        #zn_ "strong", zstrong
        #zn_ "/strong", zbk
        #zn_ "a", za
        #zn_ "/a", zak
        #zn_ "li", zli
        #zn_ "ul", zlista
        #zn_ "ol", zlista
        #zn_ "/ul", zlistak
        #zn_ "/ol", zlistak
        #zn_ "tr", nl_m
        #zn_ "/table", nl_m
        #zn_ "td", ztd
        #zn_ "th", ztd
        #zn_ "h1", zh
        #zn_ "h2", zh
        #zn_ "h3", zh
        #zn_ "h4", zh
        #zn_ "h5", zh
        #zn_ "h6", zh
        #zn_ "/h1", zhk
        #zn_ "/h2", zhk
        #zn_ "/h3", zhk
        #zn_ "/h4", zhk
        #zn_ "/h5", zhk
        #zn_ "/h6", zhk
        #zn_ "hr", zhr
        #zn_ "div", nl_m
        #zn_ "/div", nl_m
        #zn_ "center", nl_m
        #zn_ "/center", nl_m
        #zn_ "dt", nl_m
        #zn_ "dd", nl_m
        #zn_ "pre", zpre
        #zn_ "/pre", zprek
        #zn_ "img", zimg
        #zn_ "title", ztyt
        #zn_ "/title", ztytk
        #zn_ "script", zpomin
        #zn_ "style", zpomin
        .byte 0
n_petscii .text "petscii"
