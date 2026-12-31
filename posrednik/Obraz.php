<?php

declare(strict_types=1);

final class BladObrazka extends RuntimeException
{
}

/**
 * Zamienia obrazek (JPEG, PNG, GIF, WebP) na dane dla układu VDC w C128.
 *
 * Ekran ma 640x200 punktów. Każde pole 8x8 punktów ma dwa z szesnastu kolorów, a barwy pośrednie
 * udaje mieszanina punktów. Wynik: "C128OBR1", 2000 bajtów kolorów (po wierszach, starsze cztery
 * bity = tło, młodsze = punkty), 16000 bajtów punktów (po 80 w linii).
 *
 * Zdjęcia są wygładzane i cieniowane kropkami. Zrzuty z gier i rysunki o niewielu kolorach idą inną
 * drogą (prosty): punkt w punkt i czystymi kolorami, bo kropki tylko by je zamazały.
 */
final class Obraz
{
    public const TYP = 'image/x-c128-vdc';
    public const WERSJA = '3';      // zwiększ po każdej zmianie wyglądu obrazków, żeby pominąć te zapamiętane
    private const ZNAK = 'C128OBR1';
    private const SZER = 640;
    private const WYS = 200;
    private const PUNKT = 2.4;              // tyle razy punkt jest wyższy niż szerszy na ekranie 4:3
    private const NAJWIECEJ = 24_000_000;   // punktów w obrazku źródłowym

    // kolory VDC 0-15, monitor RGBI
    private const KOLORY = [
        [0, 0, 0], [85, 85, 85], [0, 0, 170], [85, 85, 255], [0, 170, 0], [85, 255, 85], [0, 170, 170], [85, 255, 255],
        [170, 0, 0], [255, 85, 85], [170, 0, 170], [255, 85, 255], [170, 85, 0], [255, 255, 85], [170, 170, 170], [255, 255, 255],
    ];
    // oko najlepiej widzi różnice w zieleni, najsłabiej w niebieskim
    private const WAGI = [0.8, 1.0, 0.6];
    private const NASYCENIE = 1.8;          // paleta ma mocne kolory, więc blade barwy giną w szarości
    private const ZIARNO = 0.06;            // kara za mieszanie kolorów bardzo różniących się od siebie

    private const PROSTY_KOLORY = 40;       // tyle kolorów ma najwyżej prosta grafika

    // Palety, w których emulatory zapisują zrzuty z C64 (kolory 0-15)
    private const C64 = [
        '000000 ffffff 883932 67b6bd 8b3f96 55a049 40318d bfce72 8b5429 574200 b86962 505050 787878 94e089 7869c4 9f9f9f',
        '000000 ffffff 68372b 70a4b2 6f3d86 588d43 352879 b8c76f 6f4f25 433900 9a6759 444444 6c6c6c 9ad284 6c5eb5 959595',
        '000000 ffffff 96282e 5bd6ce 9f2dad 41b936 2724c4 eff347 9f4815 5e3500 da5f66 474747 787878 91ff84 6864ff aeaeae',
        '000000 ffffff 813338 75cec8 8e3c97 56ac4d 2e2c9b edf171 8e5029 553800 c46c71 4a4a4a 7b7b7b a9ff9f 706deb b2b2b2',
        '000000 fdfefc be1a24 30e6c6 b41ae2 1fd21e 211bae dff60a b84104 6a3304 fe4a57 424540 70746f 59fe59 5f53fe a4a7a2',
        '000000 ffffff 7c352b 5aa6b1 694185 5d8643 212e78 cfbe6f 894a26 5b3300 af6459 434343 6b6b6b a0cb84 5665b3 959595',
        '101010 ffffff e04040 60ffff e060e0 40e040 4040e0 ffff40 e0a040 9c7448 ffa0a0 545454 888888 a0ffa0 a0a0ff c0c0c0',
        '000000 ffffff 894036 7abfc7 8a46ae 68a941 3e31a2 d0dc71 905f25 5c4700 bb776d 555555 808080 acea88 7c70da ababab',
    ];
    // Kolor C64 => kolory VDC i kara za każdy. Zastępcze przydają się, gdy w polu spotkają się podobne barwy.
    private const C64_VDC = [[0 => 0, 1 => 40], [15 => 0, 14 => 40], [8 => 0, 9 => 25], [7 => 0, 6 => 30], [10 => 0, 11 => 25],
        [4 => 0, 5 => 25], [2 => 0, 3 => 30], [13 => 0, 15 => 40], [12 => 0, 9 => 20, 13 => 50], [12 => 0, 8 => 25, 1 => 40, 0 => 55],
        [9 => 0, 11 => 30, 8 => 30], [1 => 0, 0 => 30], [14 => 0, 1 => 25], [5 => 0, 7 => 40, 13 => 40], [3 => 0, 7 => 40, 2 => 40],
        [14 => 0, 15 => 20]];

    public static function zamien(string $plik): string
    {
        if (! function_exists('imagecreatefromstring')) {
            throw new BladObrazka('Na serwerze pośrednika brakuje rozszerzenia PHP o nazwie gd.');
        }
        $dane = @getimagesizefromstring($plik);
        if ($dane === false || $dane[0] < 1 || $dane[1] < 1) {
            throw new BladObrazka('Tego rodzaju obrazka nie umiem zamienić.');
        }
        if ($dane[0] * $dane[1] > self::NAJWIECEJ) {
            throw new BladObrazka("Obrazek jest za duży ($dane[0] x $dane[1]).");
        }
        @ini_set('memory_limit', '256M');
        $zrodlo = @imagecreatefromstring($plik);
        if ($zrodlo === false) {
            throw new BladObrazka('Obrazek jest uszkodzony.');
        }

        return self::prosty($zrodlo) ?? self::koduj(self::skaluj($zrodlo));
    }

    /** Zrzut z gry albo rysunek o niewielu kolorach; null, gdy to zdjęcie albo obrazek nie mieści się punkt w punkt. */
    private static function prosty(GdImage $o): ?string
    {
        $W = imagesx($o);
        $H = imagesy($o);
        if ($W * $H > 4_000_000) {
            return null;
        }
        // numery kolorów zamiast barw; przy zdjęciach pętla kończy się po kilku liniach
        $pal = imageistruecolor($o) ? null : [];
        $barwy = [];
        $linie = [];
        for ($y = 0; $y < $H; $y++) {
            $l = '';
            for ($x = 0; $x < $W; $x++) {
                $c = imagecolorat($o, $x, $y);
                if ($pal !== null) {
                    $c = $pal[$c] ??= self::barwa(imagecolorsforindex($o, $c));
                } elseif ($c > 0xffffff) {
                    $c = ($c >> 24) > 63 ? 0xffffff : $c & 0xffffff;    // przezroczyste tło staje się białe
                }
                if (! isset($barwy[$c])) {
                    if (count($barwy) === self::PROSTY_KOLORY) {
                        return null;
                    }
                    $barwy[$c] = chr(count($barwy));
                }
                $l .= $barwy[$c];
            }
            $linie[] = $l;
        }

        // ile razy zrzut był powiększony: zmiany koloru wypadają tylko na wielokrotnościach
        $ky = $H;
        $kx = $W;
        for ($y = 0; $y < $H; $y++) {
            if ($y > 0) {
                if ($linie[$y] === $linie[$y - 1]) {
                    continue;
                }
                $ky = self::nwd($ky, $y);
            }
            for ($x = 1; $x < $W && $kx > 1; $x++) {
                if ($linie[$y][$x] !== $linie[$y][$x - 1]) {
                    $kx = self::nwd($kx, $x);
                }
            }
        }
        $w = intdiv($W, $kx);
        $h = intdiv($H, $ky);
        $siatka = [];
        for ($y = 0; $y < $h; $y++) {
            $l = $linie[$y * $ky];
            if ($kx > 1) {
                $m = '';
                for ($x = 0; $x < $W; $x += $kx) {
                    $m .= $l[$x];
                }
                $l = $m;
            }
            $siatka[] = $l;
        }

        // ramka wokół ekranu gry: obcinamy tyle, żeby obraz zmieścił się bez zmniejszania
        $punkt = $W * $h / ($H * $w);       // szerokość punktu siatki względem wysokości
        if ($w === 384 && $h === 272) {     // zwykły zrzut z VICE
            [$lewo, $gora, $w, $h] = [32, 35, 320, 200];
        } else {
            $gora = $lewo = 0;
            if ($h > self::WYS) {
                $pusta = str_repeat($siatka[0][0], $w);
                for ($a = 0; $a < $h && $siatka[$a] === $pusta; $a++);
                for ($b = $h; $b > $a && $siatka[$b - 1] === $pusta; $b--);
                if ($b - $a > self::WYS) {
                    return null;
                }
                $gora = max($b - self::WYS, min($a, intdiv($h - self::WYS, 2)));
                $gora = max(0, min($gora, $h - self::WYS));
                $h = self::WYS;
            }
            if ($w > 320 && $w < 640) {
                $a = $w;
                $b = 0;
                foreach ($siatka as $l) {
                    $a = min($a, strspn($l, $siatka[0][0]));
                    $b = max($b, strlen(rtrim($l, $siatka[0][0])));
                }
                if ($b - $a <= 320) {
                    $lewo = max(0, min(max($b - 320, min($a, intdiv($w - 320, 2))), $w - 320));
                    $w = 320;
                }
            }
        }
        if ($w > self::SZER) {
            return null;
        }
        if ($w === 160 && $h === 200 && $kx === $ky) {
            $punkt = 2;                     // grafika wielokolorowa C64 zapisana bez podwajania punktów
        }
        $my = max(1, min(intdiv(self::WYS, $h), (int) (self::SZER / (2 * $w * $punkt))));     // szerokie obrazki ogranicza szerokość
        $mx = max(1, min(intdiv(self::SZER, $w), (int) round(self::PUNKT * $my * $punkt)));
        if ($w * $mx / ($h * $my) < 0.6 * self::PUNKT * $w * $punkt / $h) {
            return null;                    // np. zrzut 640x200 z komputera PC: wyszedłby za wąski
        }

        // koszt zastąpienia każdego koloru każdym z szesnastu
        $kolory = array_keys($barwy);
        $koszt = self::kosztyC64($kolory);
        if ($koszt === null) {
            foreach ($kolory as $i => $c) {
                foreach (self::KOLORY as $v => $rgb) {
                    $koszt[$i][$v] = self::odleglosc($c, $rgb[0] << 16 | $rgb[1] << 8 | $rgb[2]);
                }
            }
        }
        $rozne = [];
        foreach ($kolory as $i => $c) {
            foreach ($kolory as $j => $d) {
                $rozne[$i][$j] = 30 + 0.6 * self::odleglosc($c, $d);
            }
        }

        $x0 = intdiv(self::SZER - $w * $mx, 16) * 8;
        $y0 = intdiv(self::WYS - $h * $my, 16) * 8;
        $czarny = array_search(0, $kolory, true);
        if ($czarny === false) {            // marginesy
            $czarny = count($kolory);
            $koszt[] = array_map(fn (int $v): int => $v * 100, range(0, 15));
            $rozne[] = array_fill(0, $czarny + 1, 0);
            foreach ($rozne as &$r) {
                $r[$czarny] = 0;
            }
            unset($r);
        }
        $ekran = [];
        $margines = chr($czarny);
        $pusta = str_repeat($margines, self::SZER);
        for ($y = 0; $y < self::WYS; $y++) {
            $sy = $y < $y0 ? $h : intdiv($y - $y0, $my);
            if ($sy >= $h) {
                $ekran[] = $pusta;
                continue;
            }
            $l = substr($siatka[$gora + $sy], $lewo, $w);
            $m = str_repeat($margines, $x0);
            for ($x = 0; $x < $w; $x++) {
                $m .= str_repeat($l[$x], $mx);
            }
            $ekran[] = str_pad($m, self::SZER, $margines);
        }

        $atryb = '';
        $punkty = array_fill(0, 16000, "\0");
        $znane = [];
        for ($pole = 0; $pole < 2000; $pole++) {
            $y = intdiv($pole, 80) * 8;
            $x = $pole % 80;
            $tresc = '';
            for ($l = 0; $l < 8; $l++) {
                $tresc .= substr($ekran[$y + $l], $x * 8, 8);
            }
            $ile = count_chars($tresc, 1);
            [$a, $b, $zam] = $znane[count($ile) === 2 ? implode(',', array_keys($ile)) : json_encode($ile)] ??= self::paraKolorow($ile, $koszt, $rozne);
            $atryb .= chr($a << 4 | $b);
            for ($l = 0; $l < 8; $l++) {
                $bajt = 0;
                for ($i = 0; $i < 8; $i++) {
                    $bajt = $bajt << 1 | $zam[ord($tresc[$l * 8 + $i])];
                }
                $punkty[($y + $l) * 80 + $x] = chr($bajt);
            }
        }

        return self::ZNAK . $atryb . implode('', $punkty);
    }

    /**
     * Dwa kolory VDC dla pola, w którym jest $ile punktów każdego koloru, i bit dla każdego z nich.
     * Dwa różne kolory źródła powinny pozostać różne, więc za ich zlanie jest kara.
     *
     * @return array{int, int, array<int, int>}
     */
    private static function paraKolorow(array $ile, array $koszt, array $rozne): array
    {
        if (count($ile) === 2) {
            // zwykle napis na tle: kolory mają nie zależeć od tego, ile punktów ma dana litera
            $ile = array_map(fn (int $n): int => 1, $ile);
        }
        $naj = INF;
        $wynik = [0, 1, []];
        for ($a = 0; $a < 16; $a++) {
            for ($b = $a + 1; $b < 16; $b++) {
                $suma = 0;
                $bity = [];
                foreach ($ile as $c => $n) {
                    $bity[$c] = $koszt[$c][$b] < $koszt[$c][$a] ? 1 : 0;
                    $suma += $n * $koszt[$c][$bity[$c] ? $b : $a];
                }
                if (count($ile) === 2) {    // próbujemy też rozdzielić kolory na siłę
                    [$c, $d] = array_keys($ile);
                    if ($bity[$c] === $bity[$d]) {
                        $suma += min($ile[$c], $ile[$d]) * $rozne[$c][$d];
                        foreach ([[0, 1], [1, 0]] as [$p, $q]) {
                            $inna = $ile[$c] * $koszt[$c][$p ? $b : $a] + $ile[$d] * $koszt[$d][$q ? $b : $a];
                            if ($inna < $suma) {
                                $suma = $inna;
                                $bity = [$c => $p, $d => $q];
                            }
                        }
                    }
                } else {
                    foreach ($ile as $c => $n) {
                        foreach ($ile as $d => $m) {
                            if ($c < $d && $bity[$c] === $bity[$d]) {
                                $suma += min($n, $m) * $rozne[$c][$d];
                            }
                        }
                    }
                }
                if ($suma < $naj) {
                    $naj = $suma;
                    $wynik = [$a, $b, $bity];
                }
            }
        }

        return $wynik;
    }

    /** Koszty kolorów, jeśli wszystkie należą do jednej z palet C64; inaczej null. */
    private static function kosztyC64(array $kolory): ?array
    {
        foreach (self::C64 as $paleta) {
            $p = array_map('hexdec', explode(' ', $paleta));
            $koszt = [];
            foreach ($kolory as $i => $c) {
                $odl = array_map(fn (int $z): float => self::odleglosc($c, $z), $p);
                $nr = array_search(min($odl), $odl, true);
                if ($odl[$nr] > 12) {
                    continue 2;
                }
                foreach (self::KOLORY as $v => $rgb) {
                    $koszt[$i][$v] = self::C64_VDC[$nr][$v] ?? 60 + self::odleglosc($c, $rgb[0] << 16 | $rgb[1] << 8 | $rgb[2]);
                }
            }

            return $koszt;
        }

        return null;
    }

    private static function barwa(array $k): int
    {
        return $k['alpha'] > 63 ? 0xffffff : $k['red'] << 16 | $k['green'] << 8 | $k['blue'];
    }

    /** Różnica dwóch barw mniej więcej tak, jak widzi ją oko. */
    private static function odleglosc(int $a, int $b): float
    {
        $r = ($a >> 16) - ($b >> 16);
        $g = ($a >> 8 & 255) - ($b >> 8 & 255);
        $n = ($a & 255) - ($b & 255);
        $s = (($a >> 16) + ($b >> 16)) / 512;

        return sqrt((2 + $s) * $r * $r + 4 * $g * $g + (3 - $s) * $n * $n) / 3;
    }

    private static function nwd(int $a, int $b): int
    {
        while ($b !== 0) {
            [$a, $b] = [$b, $a % $b];
        }

        return $a;
    }

    /** Obrazek na środku czarnego ekranu 640x200, z zachowaniem proporcji na monitorze. */
    private static function skaluj(GdImage $zrodlo): GdImage
    {
        $sz = imagesx($zrodlo);
        $wy = imagesy($zrodlo);
        $w = min(self::SZER, self::WYS * self::PUNKT * $sz / $wy);
        $h = $w * $wy / $sz / self::PUNKT;
        // brzegi na granicach pól, żeby czarne tło nie zajmowało jednego z dwóch kolorów
        $w = max(8, min(self::SZER, (int) round($w / 8) * 8));
        $h = max(8, min(self::WYS, (int) round($h / 8) * 8));
        $x = intdiv(self::SZER - $w, 16) * 8;
        $y = intdiv(self::WYS - $h, 16) * 8;
        $ekran = imagecreatetruecolor(self::SZER, self::WYS);
        imagefilledrectangle($ekran, $x, $y, $x + $w - 1, $y + $h - 1, 0xffffff);   // przezroczyste rysunki mają zwykle czarne linie
        imagecopyresampled($ekran, $zrodlo, $x, $y, 0, 0, $w, $h, $sz, $wy);

        return $ekran;
    }

    private static function koduj(GdImage $o): string
    {
        [$wr, $wg, $wb] = self::WAGI;
        $kr = $kg = $kb = [];
        foreach (self::KOLORY as [$r, $g, $b]) {
            $kr[] = $r * $wr;
            $kg[] = $g * $wg;
            $kb[] = $b * $wb;
        }
        $pary = [];     // tło, punkty, kierunek między nimi, jego długość do kwadratu
        for ($a = 0; $a < 16; $a++) {
            for ($b = $a + 1; $b < 16; $b++) {
                $dr = $kr[$b] - $kr[$a];
                $dg = $kg[$b] - $kg[$a];
                $db = $kb[$b] - $kb[$a];
                $pary[] = [$a, $b, $dr, $dg, $db, $dr * $dr + $dg * $dg + $db * $db,
                    $kr[$a] * $dr + $kg[$a] * $dg + $kb[$a] * $db, $kr[$a] ** 2 + $kg[$a] ** 2 + $kb[$a] ** 2];
            }
        }
        [$od, $do] = self::zakres($o);
        $jasnosc = [];
        for ($i = 0; $i < 256; $i++) {
            $jasnosc[$i] = max(0.0, min(255.0, ($i - $od) * 255 / ($do - $od)));
        }

        $pr = $pg = $pb = [];
        for ($y = 0, $n = 0; $y < self::WYS; $y++) {
            for ($x = 0; $x < self::SZER; $x++, $n++) {
                $c = imagecolorat($o, $x, $y);
                $r = $jasnosc[($c >> 16) & 255];
                $g = $jasnosc[($c >> 8) & 255];
                $b = $jasnosc[$c & 255];
                $szary = (0.3 * $r + 0.59 * $g + 0.11 * $b) * (1 - self::NASYCENIE);
                $pr[$n] = max(0.0, min(255.0, $szary + $r * self::NASYCENIE)) * $wr;
                $pg[$n] = max(0.0, min(255.0, $szary + $g * self::NASYCENIE)) * $wg;
                $pb[$n] = max(0.0, min(255.0, $szary + $b * self::NASYCENIE)) * $wb;
            }
        }

        // dwa kolory dla każdego pola: suma błędów z samych sum i iloczynów, bez liczenia każdego punktu osobno
        $atryb = '';
        $wybor = [];
        for ($pole = 0; $pole < 2000; $pole++) {
            $start = intdiv($pole, 80) * 8 * self::SZER + ($pole % 80) * 8;
            $sr = $sg = $sb = $rr = $gg = $bb = $rg = $rb = $gb = 0.0;
            for ($l = 0; $l < 8; $l++, $start += self::SZER) {
                for ($i = $start; $i < $start + 8; $i++) {
                    $r = $pr[$i];
                    $g = $pg[$i];
                    $b = $pb[$i];
                    $sr += $r;
                    $sg += $g;
                    $sb += $b;
                    $rr += $r * $r;
                    $gg += $g * $g;
                    $bb += $b * $b;
                    $rg += $r * $g;
                    $rb += $r * $b;
                    $gb += $g * $b;
                }
            }
            $kw = $rr + $gg + $bb;
            $naj = INF;
            $k = 0;
            foreach ($pary as $nr => [$a, , $dr, $dg, $db, $dl, $ad, $aa]) {
                $sd = $sr * $dr + $sg * $dg + $sb * $db;
                $u = ($sd - 64 * $ad) / $dl;                    // suma udziałów drugiego koloru
                $v = ($rr * $dr * $dr + $gg * $dg * $dg + $bb * $db * $db + 2 * ($rg * $dr * $dg + $rb * $dr * $db + $gb * $dg * $db)
                    - 2 * $ad * $sd + 64 * $ad * $ad) / ($dl * $dl);    // suma ich kwadratów
                $blad = $kw - 2 * ($sr * $kr[$a] + $sg * $kg[$a] + $sb * $kb[$a]) + 64 * $aa - $v * $dl;
                $mieszanie = $u - $v;                           // ujemne: punkty leżą poza odcinkiem
                $blad += $dl * ($mieszanie > 0 ? self::ZIARNO * $mieszanie : -$mieszanie);
                if ($blad < $naj) {
                    $naj = $blad;
                    $k = $nr;
                }
            }
            $wybor[$pole] = $pary[$k];
            $atryb .= chr($pary[$k][0] << 4 | $pary[$k][1]);
        }

        // punkty: błąd zaokrąglenia przechodzi na sąsiadów (Floyd-Steinberg), co drugą linię w drugą stronę
        $punkty = '';
        $dr = $dg = $db = array_fill(0, self::SZER + 2, 0.0);
        for ($y = 0; $y < self::WYS; $y++) {
            $nr = $ng = $nb = array_fill(0, self::SZER + 2, 0.0);
            $linia = array_fill(0, 80, 0);
            $krok = $y & 1 ? -1 : 1;
            $er = $eg = $eb = 0.0;
            $wiersz = ($y >> 3) * 80;
            for ($i = 0, $x = $krok === 1 ? 0 : self::SZER - 1; $i < self::SZER; $i++, $x += $krok) {
                [$a, $b, $kir, $kig, $kib, $dl, $ad] = $wybor[$wiersz + ($x >> 3)];
                $n = $y * self::SZER + $x;
                $r = $pr[$n] + max(-60.0, min(60.0, $er + $dr[$x + 1]));
                $g = $pg[$n] + max(-60.0, min(60.0, $eg + $dg[$x + 1]));
                $bl = $pb[$n] + max(-60.0, min(60.0, $eb + $db[$x + 1]));
                if ($r * $kir + $g * $kig + $bl * $kib - $ad > $dl / 2) {
                    $linia[$x >> 3] |= 128 >> ($x & 7);
                    $a = $b;
                }
                $r -= $kr[$a];
                $g -= $kg[$a];
                $bl -= $kb[$a];
                $er = $r * 0.4375;
                $eg = $g * 0.4375;
                $eb = $bl * 0.4375;
                $j = $x + 1;
                $nr[$j - $krok] += $r * 0.1875;
                $ng[$j - $krok] += $g * 0.1875;
                $nb[$j - $krok] += $bl * 0.1875;
                $nr[$j] += $r * 0.3125;
                $ng[$j] += $g * 0.3125;
                $nb[$j] += $bl * 0.3125;
                $nr[$j + $krok] += $r * 0.0625;
                $ng[$j + $krok] += $g * 0.0625;
                $nb[$j + $krok] += $bl * 0.0625;
            }
            $punkty .= pack('C*', ...$linia);
            [$dr, $dg, $db] = [$nr, $ng, $nb];
        }

        return self::ZNAK . $atryb . $punkty;
    }

    /** Najciemniejszy i najjaśniejszy poziom, bez skrajnych 0,5% punktów, żeby blade zdjęcia nabrały kontrastu. @return array{int, int} */
    private static function zakres(GdImage $o): array
    {
        $ile = array_fill(0, 256, 0);
        $razem = 0;
        for ($y = 0; $y < self::WYS; $y += 2) {
            for ($x = 0; $x < self::SZER; $x += 5) {
                $c = imagecolorat($o, $x, $y);
                if ($c !== 0) {     // czarne marginesy
                    $ile[intdiv(($c >> 16 & 255) * 3 + ($c >> 8 & 255) * 6 + ($c & 255), 10)]++;
                    $razem++;
                }
            }
        }
        $prog = $razem / 200;
        for ($od = 0, $s = $ile[0]; $od < 60 && $s <= $prog; $s += $ile[++$od]);
        for ($do = 255, $s = $ile[255]; $do > 170 && $s <= $prog; $s += $ile[--$do]);

        return [$od, $do];
    }
}
