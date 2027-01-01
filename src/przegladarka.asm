; Przegladarka C128 - strony WWW w 80 kolumnach (VDC 64 KB) przez siec Ultimate II+ albo WiC64
; Skladnia 64tass, pliki w UTF-8 (opcja -a). Budowanie: php buduj.php
; Obsluga Ultimate (ultimate.asm) wyrosla z projektu telegazeta-c128, ktory opiera sie na dokumentacji
; i zrodlach 1541ultimate (Gideon Zweijtzer) oraz ultimateii-dos-lib (S. Hutter, F. Sblendorio).
; Znaczniki sa zgodne z przegladarka karty TeensyROM (Travis Smith).

        .cpu "6502"

; --- pamiec -------------------------------------------------------------
; $1c01  program
; $6a00  zmienne i bufory
; $8000  adresy odsylaczy z pokazanej czesci strony
; Zakladki i historia sa w drugim banku pamieci (bank1.asm).
DANE    = $6a00
ODNPULA    = $8000
PULAKON = $bf                   ; od tej strony pamieci pula jest pelna

; pamiec VDC (64 KB)
V_ZN    = $0000                 ; ekran: znaki
V_AT    = $0800                 ; ekran: atrybuty
D_ZN    = $1000                 ; dokument: 320 wierszy znakow
D_AT    = $7400                 ; dokument: 320 wierszy atrybutow
D_PUSTY = $d800                 ; pusty wiersz: 80 spacji, 80 atrybutow
V_ZEST  = $e000                 ; dwa zestawy po 256 znakow
DOKMAX  = 320
WYS     = 23                    ; wiersze strony na ekranie (1-23)

MAXODN  = 250                   ; odsylacze w jednej czesci
MAXSEG  = 250                   ; ich kawalki (odsylacz moze przejsc do nastepnego wiersza)
MAXCZ   = 32                    ; czesci strony

; --- strona zerowa (obszar BASIC-a, ktory jest wylaczony) ---------------
zr      = $10
cel     = $12
adr     = $14                   ; adres w pamieci VDC
skad    = $16                   ; zrodlo kopiowania w pamieci VDC
mn      = $18                   ; mnozenie
tmp     = $1a
tmp2    = $1b
ut0     = $1c                   ; zegar
utcisza = $1e
umaska  = $20
uwart   = $21
gl      = $22                   ; znak do wstawienia: kod, atrybut, numer odsylacza
ga      = $23
gi      = $24
kol     = $25                   ; pierwsza wolna kolumna skladanego wiersza
kp      = $26                   ; punkt kodowy Unicode
pula    = $28                   ; wolne miejsce w puli adresow
licz    = $2a
liczh   = $2b
i1      = $2c
i2      = $2d

; --- KERNAL i uklady ----------------------------------------------------
SETMSG  = $ff90
GETIN   = $ffe4
SETBNK  = $ff68
READST  = $ffb7
SETLFS  = $ffba
SETNAM  = $ffbd
OPEN    = $ffc0
CLOSE   = $ffc3
CHKIN   = $ffc6
CHKOUT  = $ffc9
CLRCHN  = $ffcc
CHRIN   = $ffcf
CHROUT  = $ffd2
CLALL   = $ffe7
MMU     = $ff00
VDCA    = $d600
VDCD    = $d601

; atrybuty VDC: 7 = drugi zestaw, 6 = negatyw, 5 = podkreslenie, 0-3 = kolor RGBI
MALE    = $80
NEG     = $40
PODKR   = $20
BIALY   = $0f
ZOLTY   = $0d
CYJAN   = $07
ZIELONY = $05
CZERW   = $09
SZARY   = $0e
CIEMNY  = $01

        .include "kodowanie.asm"
        .include "adres_start.asm"

        * = $1c01
        .word koniecb, 10
        .byte $9e
        .byte '0'+start/1000, '0'+(start/100)%10, '0'+(start/10)%10, '0'+start%10
        .byte 0
koniecb .word 0

kom     .macro
        lda #<\1
        ldy #>\1
        ldx #\2
        jsr komunikat
        .endm

dop     .macro
        lda #<\1
        ldy #>\1
        sta zr
        sty zr+1
        jsr dopisz
        .endm

; ========================================================================
start   lda #$0e                ; RAM do $bfff, KERNAL i I/O
        sta MMU
        cld
        lda #0
        sta $9d                 ; bez komunikatow KERNAL-a
        jsr SETMSG
        lda #<$ff33             ; RUN/STOP+RESTORE nic nie robi
        sta $0318
        lda #>$ff33
        sta $0319
        ldx #7                  ; F1-F8 jako pojedyncze kody zamiast polecen BASIC-a
-       lda #1
        sta $1000,x
        lda fkody,x
        sta $100a,x
        dex
        bpl -
        jsr ekran40
        jsr b1start
        ldx #0                  ; zerujemy zmienne
        txa
-       .for st = >DANE, st < >(DANEKON+255), st = st+1
        sta st*256,x
        .next
        inx
        bne -
        lda $ba                 ; stacja, z ktorej wczytano program
        cmp #8
        bcs +
        lda #8
+       sta stacja
        lda #1
        sta numery
        jsr szybko
        jsr vdcinit
        lda #80
        sta maks
        jsr ust_start
        jsr strona_startowa

petla   jsr wolno
-       jsr GETIN
        beq -
        pha
        jsr szybko
        pla
        cmp #'0'
        bcc +
        cmp #'9'+1
        bcs +
        jsr wpisz_numer
        jmp petla
+       ldx #0
-       ldy klawisze,x
        beq petla
        cmp klawisze,x
        beq +
        inx
        bne -
+       lda akcjel,x
        sta skok+1
        lda akcjeh,x
        sta skok+2
skok    jsr $ffff
        jmp petla

klawisze
        .byte 17, 145, 29, 157, 13
        .byte 32, $85, $88, 19, 147
        .byte $55, $52, $42, 20, $5f
        .byte $48, $4e, $50, $46, $58, $57
        .byte 132, $3f, $4c, $5a, $44, $4b, $53, $41, 0
akcjelista = [w_dol, w_gore, nast_odn, poprz_odn, otworz_odn, str_dol, str_gore, str_dol, na_poczatek, na_koniec, edytuj_adres, odswiez_r, wstecz, wstecz, wstecz, strona_startowa, nast_czesc, poprz_czesc, zmien_szer, wyjscie, zmien_karte, pomoc, pomoc, zmien_num, zakl_lista, zakl_dodaj, zakl_usun, szukaj, ustawienia]
akcjel  .byte <akcjelista
akcjeh  .byte >akcjelista
fkody   .byte $85, $89, $86, $8a, $87, $8b, $88, $8c

wyjscie lda #0                  ; reset przywraca zwykly ekran i zestaw znakow
        sta $d030
        sei
        sta MMU
        jmp ($fffc)

; Przy 2 MHz VIC nie moze nic wyswietlac, wiec wlaczamy je tylko na czas pracy.
szybko  lda $d011
        and #$6f
        sta $d011
        lda #1
        sta $d030
        rts
wolno   lda #0
        sta $d030
        lda $d011
        and #$7f
        ora #$10
        sta $d011
        rts

; --- otwieranie stron -----------------------------------------------------
strona_startowa
        ldx #0
-       lda ust+UST_DOM,x
        sta nowy,x
        beq +
        inx
        bne -
+       jsr popraw_adres        ; moze tez zaczynac sie od https:// albo byc bez http://
        bcc otworz_nowy
        #kom t_zlyadr, CZERW
        rts

otworz_odn
        lda wyb
        bne +
        rts
+       jsr adres_odn           ; zr = adres odsylacza
        jsr rozwin
        bcc otworz_nowy
        #kom t_nieobsl, CZERW
        rts

; otwiera "nowy", a dotychczasowy adres trafia do historii
otworz_nowy
        jsr czy_obraz
        bcs otworz_strone
        jmp pokaz_obraz
otworz_strone
        lda adres
        beq +
        jsr do_historii
+       jsr nowy_na_adres
odswiez lda #0                  ; od pierwszej czesci
        sta czn
        sta czl
        sta czh
        jmp pobierz

nowy_na_adres
        ldx #0
-       lda nowy,x
        sta adres,x
        beq +
        inx
        bne -
+       rts

wstecz  lda histn
        bne +
        #kom t_poczatek, SZARY
        rts
+       dec histn
        jsr histstr
        jsr b1czyt
        jmp odswiez

do_historii
        lda histn
        cmp #HISTILE
        bcc +
        inc histp               ; pelna: najstarszy adres wypada
        dec histn
+       jsr histstr
        jsr b1pisz
        inc histn
        rts
; miejsce nr histn: A = strona w banku 1, X = strona bufora "adres"
histstr lda histp               ; historia zawija sie jak kolejka
        clc
        adc histn
        and #HISTILE-1
        clc
        adc #B1HIST
        ldx #>adres
        rts

nast_czesc
        lda jestdalej
        bne +
        #kom t_ostatnia, SZARY
        rts
+       ldx czn
        cpx #MAXCZ-1
        bcs +
        lda czl,x               ; poczatek nastepnej = poczatek tej + jej wiersze
        clc
        adc dok
        sta czl+1,x
        lda czh,x
        adc dok+1
        sta czh+1,x
        inc czn
        jmp pobierz
+       rts
poprz_czesc
        lda czn
        beq +
        dec czn
        jmp pobierz
+       #kom t_pierwsza, SZARY
        rts

zmien_szer
        lda maks
        eor #80^40
        sta maks
        jmp odswiez

; pobiera "adres" i pokazuje jego czesc nr czn
pobierz lda #0
        sta przekier
pobierz2
        lda #0
        sta gora
        sta gora+1
        sta wyb
        sta tytul
        jsr nowy_dokument
        jsr czysc_ekran
        jsr pasek_gora
        lda adres               ; lista zakladek nie wymaga sieci
        cmp #'!'
        bne +
        jmp pokaz_zakl
+       jsr polacz
        bcc +
        jmp pobblad
+       #kom t_pobieram, SZARY
        jsr naglowki
        bcc +
        jmp pobblad
+       lda kodhttp
        cmp #'3'
        bne +
        lda nowy                ; naglowek Location
        beq +
        jsr rozlacz
        lda nowy+4
        cmp #'s'
        bne pobprz
        jsr przez_posred
        bcc pobprz
        #kom t_https, CZERW
        rts
pobprz  inc przekier
        lda przekier
        cmp #6
        bcs pobpetla
        jsr czy_obraz           ; dopiero serwer powiedzial, ze to obrazek
        bcs pobprz2
        jsr pokaz_obraz
        jmp wstecz
pobprz2 jsr nowy_na_adres
        jmp pobierz2
pobpetla
        #kom t_petla, CZERW
        rts
+       lda typ
        bne +
        jsr rozlacz
        #kom t_typ, CZERW
        rts
+       jsr czytaj_strone
        jsr rozlacz
        jsr pasek_gora
        jsr rysuj
        lda blad
        beq +
        #kom t_przerwane, CZERW
        rts
+       jmp stan

pobblad pha
        jsr rozlacz
        pla
        asl a
        tax
        lda bledy,x
        ldy bledy+1,x
        ldx #CZERW
        jmp komunikat
bledy   .word t_uszk, t_czas, t_siec, t_brakk, t_zlyadr, t_stop, t_host, t_wicsrv, t_wicsiec

; "nowy" = https://... -> ten sam adres otwierany przez posrednik (posrednik/index.php).
; C=1: calosc nie zmiesci sie w buforze
przez_posred
        ldx #0
-       lda nowy+8,x
        beq +
        inx
        bne -
+       txa
        clc
        adc posdl
        bcs +
        cmp #250
        bcs +
        tay
-       lda nowy+8,x            ; od konca, bo obszary zachodza na siebie
        sta nowy,y
        dey
        dex
        cpx #$ff
        bne -
        jsr posr_nowy
        clc
+       rts
; adres posrednika na poczatek "nowy"
posr_nowy
        ldx posdl
-       lda posr-1,x
        sta nowy-1,x
        dex
        bne -
        rts

        .include "nawigacja.asm"
        .include "ekran.asm"
        .include "siec.asm"
        .include "ultimate.asm"
        .include "wic64.asm"
        .include "adres.asm"
        .include "html.asm"
        .include "kolory.asm"
        .include "duze.asm"
        .include "bank1.asm"
        .include "obraz.asm"
        .include "zakladki.asm"
        .include "ustaw.asm"
        .include "teksty.asm"
koniec
        .cerror * > DANE, "program zachodzi na zmienne"

; Obrazek startowy. Znika po skopiowaniu, wiec moze lezec tam, gdzie pozniej beda bufory.
        .align 256
OBRAZ   .binary "ekran40.bin"

; --- zmienne ----------------------------------------------------------------
        .virtual DANE
adres   .fill 256               ; adres pokazanej strony
nowy    .fill 256
href    .fill 256
ust     .fill 256               ; ustawienia: strona domowa, adres posrednika, jego haslo (ustaw.asm)
rek     .fill 256               ; rekord zakladki z banku 1; takze wpisane haslo
uhost   .fill 128
posr    .fill 128               ; caly adres posrednika, zakonczony znakiem zapytania
usttlo  .byte ?                 ; tlo strony na czas wpisywania ustawien
posdl   .byte ?                 ; jego dlugosc
alt     .fill 48
nazwa   .fill 16
atryb   .fill 16
tytul   .fill 64
lin_zn  .fill 80                ; skladany wiersz: znaki, atrybuty, numery odsylaczy
lin_at  .fill 80
lin_ln  .fill 80
lin_du  .fill 80                ; 0 = zwykly znak, 1 i 2 = lewa i prawa polowa duzego
prz_zn  .fill 80                ; slowo przenoszone do nastepnego wiersza
prz_at  .fill 80
prz_ln  .fill 80
prz_du  .fill 80
mapa_du .fill 4*DUZE            ; numery cwiartek duzych znakow: lewa i prawa gora, lewy i prawy dol
odn_l   .fill 256               ; adresy odsylaczy 1-250
odn_h   .fill 256
seg_id  .fill 256               ; kawalki odsylaczy na stronie
seg_wl  .fill 256
seg_wh  .fill 256
seg_k   .fill 256
seg_d   .fill 256
pas     .fill 80
czl     .fill MAXCZ             ; pierwsze wiersze kolejnych czesci
czh     .fill MAXCZ
hwart   .fill 16
ustat   .fill 2
uport   .fill 2
ugniazdo .byte ?
karta   .byte ?                 ; K_ULT, K_WIC albo 0
zapkarta .byte ?                ; wybor zapisany na dyskietce: ZWERSJA albo ZWERSJAW
wstan   .byte ?                 ; WiC64: stan i dlugosc odpowiedzi (w tej kolejnosci)
wile    .word ?
wpol    .byte ?                 ; polecenie
wdl     .word ?                 ; dlugosc jego tresci
wtresc  .word ?                 ; podprogram, ktory ja wysyla
wlicz   .byte ?                 ; 1 = wznak tylko liczy
wstos   .byte ?
wprob   .byte ?                 ; ile jeszcze prob
wodp    .byte ?                 ; czas na odpowiedz, w 256/60 s
wczas   .word ?                 ; czas na potwierdzenie bajtu, w 1/60 s
wczasn  .byte ?
wbl     .byte ?
wost    .byte ?                 ; ostatni bajt odpowiedzi, odebrany na zapas
wbyly   .byte ?                 ; serwer juz cos przyslal
wstare  .byte ?                 ; 1 = firmware starszy niz 2.1.1
wwers   .fill 4
polaczony .byte ?
unagl   .byte ?
usciezka .byte ?
kodhttp .fill 3
typ     .byte ?                 ; 0 = nie do pokazania, 1 = HTML, 2 = zwykly tekst
blad    .byte ?
przekier .byte ?
stos    .byte ?
cofn    .byte ?
cofnij  .byte ?
gora    .word ?                 ; pierwszy pokazany wiersz dokumentu
dok     .word ?                 ; liczba wierszy dokumentu
pomin   .word ?                 ; ile wierszy pominac (poprzednie czesci)
czn     .byte ?
jestdalej .byte ?
pelne   .byte ?
histn   .byte ?                 ; ile adresow w historii i gdzie najstarszy
histp   .byte ?
wyb     .byte ?                 ; wybrany odsylacz
odn     .byte ?
segn    .byte ?
maks    .byte ?
wciecie .byte ?
bylo    .byte ?                 ; w wierszu cos juz jest
byltekst .byte ?
bylpet  .byte ?
ostsp   .byte ?                 ; kolumna za ostatnia spacja
ostpusta .byte ?
spczeka .byte ?
spat    .byte ?
spln    .byte ?
kolor   .byte ?
ktlo    .byte ?                 ; kolory strony: tlo, tekst, odsylacze, naglowki i <b>
ktekst  .byte ?
klink   .byte ?
knagl   .byte ?
kbaz    .byte ?                 ; do tego koloru wraca </b>, </a> i </h1>
nagl    .byte ?                 ; otwarty naglowek: 1-6, 0 = nie ma
hbaz    .byte ?                 ; kbaz sprzed naglowka
duzy    .byte ?                 ; 1 = duze litery (h1, font size od 5)
hduz    .byte ?                 ; duzy sprzed naglowka
spdu    .byte ?
gd      .byte ?                 ; wielkosc wstawianego znaku
rzad    .byte ?                 ; 0 = zwykly wiersz, 1 i 2 = gorny i dolny rzad duzego
cwn     .byte ?                 ; ile jest cwiartek
nagdl   .byte ?                 ; najdluzszy wiersz h2
klnk    .byte ?                 ; kolor otwartego odsylacza
akol    .fill 5                 ; z atrybutow znacznika: color, bgcolor, text, link, size; $ff = nie ma
kolnaz  .fill 16
kolnaj  .byte ?
fontn   .byte ?                 ; ile jest otwartych <font> i co bylo przed kazdym
fkolor  .fill FONTILE
fbaz    .fill FONTILE
flnk    .fill FONTILE
fduz    .fill FONTILE
rvs     .byte ?
zestaw  .byte ?
lnk     .byte ?
pre     .byte ?
dotyt   .byte ?
tytn    .byte ?
przes   .byte ?
eddl    .byte ?
edszuk  .byte ?                 ; 0 = adres, 1 = haslo do wyszukania, 2-4 = ustawienia
w1      .byte ?
w2      .byte ?
w3      .byte ?
w4      .word ?
baza    .word ?                 ; odsylacze przed pierwszym wierszem tej czesci
odnzer  .byte ?
numery  .byte ?                 ; 1 = pokazuj numery odsylaczy
numcz   .byte ?                 ; numer czeka na pierwszy znak odsylacza
nrile   .byte ?
nrcyf   .fill 4
stacja  .byte ?
obrile  .byte ?                 ; obrazek: ile stron pamieci VDC zajetych przez dokument
obrcz   .byte ?                 ; 1 = obrazek jest na ekranie, 2 = caly
dyskkod .byte ?
zakln   .byte ?                 ; liczba zakladek
zaklok  .byte ?                 ; 1 = wczytane z dyskietki
zakli   .byte ?
zakly   .byte ?
zakld   .byte ?
DANEKON
        .endv
        .cerror DANEKON > ODNPULA, "zmienne zachodza na adresy odsylaczy"
        .cerror (<adres) + (<nowy) + (<href) + (<rek) + (<ust) != 0, "bufory musza zaczynac sie od pelnej strony"
