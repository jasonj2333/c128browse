; --- zakladki ----------------------------------------------------------------------
; Rekordy sa w banku 1, a uzywany w buforze rek (256 bajtow): 0 = tytul (kody ekranowe), 48 = adres; oba zakonczone zerem.
; Plik SEQ "ZAKLADKI": bajt wersji (2 = to samo co 1 i wybrana karta WiC64), potem na przemian tytuly i adresy, kazdy zakonczony zerem.
; Lista jest zwykla strona o adresie zaczynajacym sie od "!", wiec dzialaja na niej
; odsylacze, ich numery i historia.
ZADR    = 48
ZWERSJA = 1
ZWERSJAW = 2

zakl_lista
        lda adres
        cmp #'!'
        beq zaklk               ; juz ja widac
        ldx #0
-       lda t_zakadr,x
        sta nowy,x
        beq +
        inx
        bne -
+       jmp otworz_nowy
zaklk   rts

; klawisz R: na liscie zakladek czyta je jeszcze raz z dyskietki
odswiez_r
        lda adres
        cmp #'!'
        bne +
        lda #0
        sta zaklok
+       jmp odswiez

; sklada strone z lista
pokaz_zakl
        jsr zakl_wczytaj
        bcs zaklk
        lda #'2'
        sta kodhttp
        ldx #0
-       lda t_ztytul,x
        cmp #$ff
        beq +
        sta tytul,x
        inx
        bne -
+       lda #0
        sta tytul,x
        lda #1                  ; jak <h1>
        jsr zhnr
        lda #<t_ztytul
        ldy #>t_ztytul
        jsr pisz
        jsr zhk
        lda #0
        sta zakli
        lda zakln
        bne pokz1
        lda #<t_zpusto
        ldy #>t_zpusto
        jsr pisz
        jmp pokzk
pokz1   jsr zli
        ldx zakli
        jsr zaklrek
        ldx #0
-       lda rek+ZADR,x
        sta href,x
        beq +
        inx
        bne -
+       jsr za
        lda #<rek
        ldy #>rek
        jsr pisz
        jsr zak
        inc zakli
        lda zakli
        cmp zakln
        bne pokz1
        jsr zlistak
        jsr akapit
        lda #<t_zopis
        ldy #>t_zopis
        jsr pisz
pokzk   jsr nl_m
        jsr pasek_gora
        jsr rysuj
        jmp stan

; dopisuje do strony tekst A/Y (kody ekranowe), zakonczony $ff albo zerem
pisz    sta pisz1+1
        sty pisz1+2
        ldy #0
        sty zakly
pisz1   lda $ffff,y
        beq piszk
        cmp #$ff
        beq piszk
        cmp #' '
        bne +
        jsr odstep
        jmp ++
+       jsr tekst_zn
+       inc zakly
        ldy zakly
        bne pisz1
piszk   rts

; rekord nr X z banku 1 do bufora rek
zaklrek jsr zakstr
        jmp b1czyt
; bufor rek do rekordu nr X
zaklzap jsr zakstr
        jmp b1pisz
zakstr  txa
        clc
        adc #B1ZAKL
        ldx #>rek
        rts

; klawisz D: dopisuje pokazana strone
zakl_dodaj
        lda adres
        cmp #'!'
        bne +
        rts
+       jsr zakl_wczytaj
        bcc +
        rts
+       lda #0                  ; czy juz jest
        sta zakli
zakd1   lda zakli
        cmp zakln
        beq zakd2
        tax
        jsr zaklrek
        ldx #0
-       lda rek+ZADR,x
        cmp adres,x
        bne +
        cmp #0
        beq zakjest
        inx
        bne -
+       inc zakli
        bne zakd1
zakjest #kom t_zjest, SZARY
        rts
zakd2   cmp #ZAKLILE
        bcc +
        #kom t_zpelno, CZERW
        rts
+       ldx #0                  ; adres musi sie zmiescic
-       lda adres,x
        beq +
        inx
        bne -
+       cpx #256-ZADR
        bcc +
        #kom t_zdlugi, CZERW
        rts
+       ldx #0
-       lda adres,x
        sta rek+ZADR,x
        beq +
        inx
        bne -
+       ldy #0
        lda tytul
        beq zakbezt
-       lda tytul,y
        sta rek,y
        beq zakd3
        iny
        bne -
zakbezt ldx #7                  ; strona bez tytulu: adres bez http://
-       lda adres,x
        beq +
        jsr ascii_ekr
        sta rek,y
        inx
        iny
        cpy #46
        bne -
+       lda #0
        sta rek,y
zakd3   ldx zakln
        jsr zaklzap
        inc zakln
        jsr zakl_zapisz
        bcs +
        #kom t_zdodano, ZIELONY
+       rts

; klawisz K: usuwa zakladke zaznaczona na liscie
zakl_usun
        lda adres
        cmp #'!'
        beq +
-       rts
+       lda zakln
        beq -
        lda wyb
        bne +
        #kom t_zwybierz, SZARY
        rts
+       #kom t_zpytaj, ZOLTY
        jsr klawisz
        cmp #$54                ; T
        beq +
        jmp stan
+       ldx wyb                 ; nastepne rekordy o jeden w dol
zaku1   cpx zakln
        bcs zaku2
        stx zakli
        jsr zaklrek
        ldx zakli
        dex
        jsr zaklzap
        ldx zakli
        inx
        bne zaku1
zaku2   dec zakln
        jsr zakl_zapisz
        bcs +
        jmp odswiez
+       rts

klawisz jsr wolno
-       jsr GETIN
        beq -
        pha
        jsr szybko
        pla
        rts

; --- dyskietka ---------------------------------------------------------------------
; Stacja jest ta, z ktorej uruchomiono program.
; C=0: zakladki sa w pamieci (brak pliku = pusta lista); C=1: blad, juz pokazany
zakl_wczytaj
        lda zaklok
        beq +
        clc
        rts
+       #kom t_zczyt, SZARY
        jmp zakwcz
; to samo, gdy chodzi tylko o wybor karty
zakl_wczytaj_k
        lda zaklok
        beq +
        clc
        rts
+       #kom t_kczyt, SZARY
zakwcz
        jsr wolno
        lda #0
        sta zakln
        lda #ZWERSJA
        sta zapkarta
        jsr dysk_otworz
        bcs zakwbl
        lda #ZNR-zn_r
        ldx #<zn_r
        ldy #>zn_r
        jsr plik
        bcs zakwbl
        lda dyskkod
        cmp #62                 ; nie ma pliku
        beq zakwok
        cmp #20
        bcs zakwbl
        ldx #2
        jsr CHKIN
        jsr CHRIN
        cmp #ZWERSJA
        beq +
        cmp #ZWERSJAW
        bne zakwfmt
+       sta zapkarta
zakw1   jsr READST              ; po ostatnim bajcie pliku
        bne zakwok
        lda zakln
        cmp #ZAKLILE
        bcs zakwok
        lda #0
        ldx #ZADR-1
        jsr czytpole
        lda #ZADR
        ldx #255
        jsr czytpole
        ldx zakln
        jsr zaklzap
        inc zakln
        bne zakw1
zakwok  jsr dysk_zamknij
        lda #1
        sta zaklok
        clc
        rts
zakwfmt jsr dysk_zamknij
        #kom t_zformat, CZERW
        sec
        rts
zakwbl  jsr dysk_zamknij
        lda #0
        sta zakln
        #kom t_zniewcz, CZERW
        jmp dysk_kod

; czyta tekst do zera; A = miejsce w buforze rek, X = ostatni bajt pola (nadmiar przepada)
czytpole
        sta zakly
        stx w1
-       jsr READST
        bne +
        jsr CHRIN
        cmp #0
        beq +
        ldy zakly
        cpy w1
        bcs -
        sta rek,y
        inc zakly
        bne -
+       ldy zakly
        lda #0
        sta rek,y
        rts

; Najpierw powstaje nowy plik, a dopiero potem znika stary. C=1: blad, juz pokazany
zakl_zapisz
        #kom t_zzapis, SZARY
zakl_zapisz_k                   ; komunikat pokazal juz wywolujacy
        jsr wolno
        jsr dysk_otworz
        bcs zakzbl
        jsr kasuj_n
        bcs zakzbl
        lda #ZNW-zn_w
        ldx #<zn_w
        ldy #>zn_w
        jsr plik
        bcs zakzbl
        lda dyskkod
        cmp #20
        bcs zakzbl
        ldx #2
        jsr CHKOUT
        lda zapkarta
        jsr CHROUT
        lda #0
        sta zakli
zakz1   lda zakli
        cmp zakln
        beq zakz2
        tax
        jsr zaklrek
        lda #0
        jsr piszpole
        lda #ZADR
        jsr piszpole
        inc zakli
        bne zakz1
zakz2   jsr CLRCHN
        jsr dysk_stan           ; np. brak miejsca
        bcs zakzkas
        lda #2
        jsr CLOSE
        jsr dysk_stan
        bcs zakzkas
        lda #ZNS-zn_s
        ldx #<zn_s
        ldy #>zn_s
        jsr polecenie
        bcs zakzbl
        lda #ZNZ-zn_z
        ldx #<zn_z
        ldy #>zn_z
        jsr polecenie
        bcs zakzbl
        jsr dysk_zamknij
        clc
        rts
zakzkas lda dyskkod
        pha
        lda #2
        jsr CLOSE
        jsr kasuj_n
        pla
        sta dyskkod
zakzbl  jsr dysk_zamknij
        lda #0                  ; w pamieci moze byc co innego niz na dyskietce
        sta zaklok
        #kom t_zniezap, CZERW
; dopisuje do komunikatu przyczyne; C=1
dysk_kod
        ldx #27
        lda dyskkod
        cmp #$ff
        bne +
        #dop t_dbrak
        jmp dyskk1
+       cmp #26
        bne +
        #dop t_dochr
        jmp dyskk1
+       cmp #72
        beq dyskpel
        cmp #67                 ; tak pelna dyskietke zglasza 1571
        bne +
dyskpel
        #dop t_dpelna
        jmp dyskk1
+       #dop t_dkod
        lda dyskkod
        sta licz
        lda #0
        sta liczh
        jsr liczba
dyskk1  ldx #CZERW
        jsr pas_dol
        sec
        rts

piszpole
        sta zakly
-       ldy zakly
        lda rek,y
        pha
        jsr CHROUT
        inc zakly
        pla
        bne -
        rts

kasuj_n lda #ZNK-zn_k
        ldx #<zn_k
        ldy #>zn_k
; polecenie dla stacji: A = dlugosc, X/Y = tekst; dalej jak dysk_stan
polecenie
        sta w1
        stx zr
        sty zr+1
        ldx #15
        jsr CHKOUT
        bcs dyskbr
        lda #0
        sta zakly
-       ldy zakly
        lda (zr),y
        jsr CHROUT
        inc zakly
        lda zakly
        cmp w1
        bne -
        jsr CLRCHN
; odczytuje kod stanu stacji do dyskkod; C=1: blad (kod od 20) albo brak stacji ($ff)
dysk_stan
        ldx #15
        jsr CHKIN
        bcs dyskbr
        jsr CHRIN
        and #$0f
        sta w2
        asl a
        asl a
        adc w2
        asl a
        sta w2
        jsr CHRIN
        and #$0f
        clc
        adc w2
        sta dyskkod
-       jsr READST
        bmi dyskbr
        bne +
        jsr CHRIN
        cmp #13
        bne -
+       jsr CLRCHN
        lda dyskkod
        cmp #20
        rts
dyskbr  jsr CLRCHN
        lda #$ff
        sta dyskkod
        sec
        rts

dysk_otworz
        jsr CLALL
        lda #$ff
        sta dyskkod
        lda #0
        tax
        jsr SETBNK
        lda #0
        jsr SETNAM
        lda #15
        ldx stacja
        ldy #15
        jsr SETLFS
        jsr OPEN
        bcs +
        jsr dysk_stan           ; kasuje stary blad, np. 73 po wlaczeniu
        lda dyskkod
        cmp #$ff                ; C=1: nie ma stacji
+       rts

; otwiera plik nr 2: A = dlugosc nazwy, X/Y = nazwa; C=1 tylko przy braku stacji
plik    jsr SETNAM
        lda #2
        ldx stacja
        ldy #2
        jsr SETLFS
        jsr OPEN
        bcs dyskbr
        jsr dysk_stan
        lda dyskkod
        cmp #$ff
        rts

dysk_zamknij
        jsr CLRCHN
        lda #2
        jsr CLOSE
        lda #15
        jsr CLOSE
        jmp szybko

zn_r    .text "0:ZAKLADKI,S,R"
ZNR
zn_w    .text "0:ZAKLADKI.N,S,W"
ZNW
zn_k    .text "S0:ZAKLADKI.N"
ZNK
zn_s    .text "S0:ZAKLADKI"
ZNS
zn_z    .text "R0:ZAKLADKI=ZAKLADKI.N"
ZNZ
t_zakadr .text "!      zakladki", 0

; --- otwieranie odsylacza po numerze --------------------------------------------------
; A = pierwsza cyfra
wpisz_numer
        ldx #0
        stx nrile
num1    ldx nrile
        cpx #4
        bcs +
        sta nrcyf,x
        inc nrile
+
numrys  jsr pas_czysc
        ldx #1
        #dop t_nr
        ldy #0
-       cpy nrile
        beq +
        lda nrcyf,y
        sta pas,x
        inx
        iny
        bne -
+       lda #G_KURSOR
        sta pas,x
        ldx #24
        #dop t_nropis
        ldx #ZOLTY
        jsr pas_dol
numkl   jsr klawisz
        cmp #13
        beq numok
        cmp #20
        beq numkas
        cmp #27
        beq numkon
        cmp #3
        beq numkon
        cmp #'0'
        bcc numkl
        cmp #'9'+1
        bcs numkl
        bcc num1
numkas  dec nrile
        bne numrys
numkon  jmp stan
numok   lda #0                  ; licz = wpisana liczba
        sta licz
        sta liczh
        tay
-       cpy nrile
        beq numlicz
        lda licz                ; *10
        sta tmp
        lda liczh
        sta tmp2
        asl licz
        rol liczh
        asl licz
        rol liczh
        lda licz
        clc
        adc tmp
        sta licz
        lda liczh
        adc tmp2
        sta liczh
        asl licz
        rol liczh
        lda nrcyf,y
        and #$0f
        clc
        adc licz
        sta licz
        bcc +
        inc liczh
+       iny
        bne -
numlicz lda licz                ; numer w tej czesci strony
        sec
        sbc baza
        sta licz
        lda liczh
        sbc baza+1
        bne numzle
        lda licz
        beq numzle
        cmp odn
        beq +
        bcs numzle
+       jsr zaznacz             ; przenosimy zaznaczenie
        lda licz
        sta wyb
        jsr zaznacz
        jsr rysuj
        jmp otworz_odn
numzle  #kom t_nrzly, CZERW
        rts

; klawisz L: numery przy odsylaczach
zmien_num
        lda numery
        eor #1
        sta numery
        jmp odswiez

; wypisuje "[numer]" odsylacza lnk
pisz_numer
        lda #0
        sta numcz
        lda baza
        clc
        adc lnk
        sta licz
        lda baza+1
        adc #0
        sta liczh
        lda #27                 ; [
        sta pas
        ldx #1
        jsr liczba
        lda #29                 ; ]
        sta pas,x
        inx
        stx nrile
        lda #SZARY
        jsr kol_szary
        ldx nagl
        dex
        bne +
        lda kbaz                ; w pasku h1
        ora #MALE|NEG
+       sta ga
        lda #0
        sta gi
        sta zakld
-       ldx zakld
        lda pas,x
        sta gl
        jsr wstaw1
        inc zakld
        lda zakld
        cmp nrile
        bne -
        rts
