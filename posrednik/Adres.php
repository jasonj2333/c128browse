<?php

declare(strict_types=1);

/** Składanie i sprawdzanie adresów stron. */
final class Adres
{
    /** Adres wpisany przez użytkownika => pełny adres http(s) albo null. Bez podanego rodzaju przyjmuje https. */
    public static function popraw(string $adres): ?string
    {
        $adres = trim(rawurldecode($adres) === '' ? '' : $adres);
        if ($adres === '') {
            return null;
        }
        if (! preg_match('~^https?://~i', $adres)) {
            $adres = 'https://' . ltrim($adres, '/');
        }
        // spacje, cudzysłowy i litery spoza ASCII zapisujemy jako %xx (nazwę serwera osobno, niżej)
        if (! preg_match('~^(https?)://([^/?#]*)([^#]*)~i', $adres, $c)) {
            return null;
        }
        $serwer = $c[2];
        if (str_contains($serwer, '@')) {
            return null;
        }
        $port = '';
        if (preg_match('~^(.*):(\d*)$~', $serwer, $s)) {
            [$serwer, $port] = [$s[1], $s[2]];
        }
        $serwer = rtrim($serwer, '.');
        if (preg_match('~[^\x00-\x7f]~', $serwer)) {
            $serwer = function_exists('idn_to_ascii') ? (string) idn_to_ascii($serwer) : '';
        }
        $serwer = strtolower($serwer);
        // Nazwa typu "0x7f.1" jest dla curla liczbą, dlatego końcówka musi zaczynać się od litery
        if (! preg_match('~^([a-z0-9_-]+\.)+[a-z][a-z0-9-]+$~', $serwer)
            && ! filter_var($serwer, FILTER_VALIDATE_IP, FILTER_FLAG_IPV4)) {
            return null;
        }
        $rodzaj = strtolower($c[1]);
        if ($port === ($rodzaj === 'https' ? '443' : '80')) {
            $port = '';
        }
        $reszta = preg_replace_callback(
            '~[^\x21\x23-\x3b\x3d\x3f-\x7e]~',
            fn (array $z): string => sprintf('%%%02X', ord($z[0])),
            $c[3]
        );
        if ($reszta === '' || $reszta[0] !== '/') {
            $reszta = '/' . $reszta;
        }

        return "$rodzaj://$serwer" . ($port === '' ? '' : ":$port") . $reszta;
    }

    /** Odsyłacz ze strony $baza => pełny adres bez części "#..." albo null, gdy to nie jest strona WWW. */
    public static function rozwin(string $odn, string $baza): ?string
    {
        $odn = trim(preg_replace('~[\r\n\t]~', '', $odn));
        $odn = explode('#', $odn, 2)[0];
        if ($odn === '') {
            return null;
        }
        if (preg_match('~^([a-z][a-z0-9+.-]*):~i', $odn, $r)) {
            return in_array(strtolower($r[1]), ['http', 'https'], true) ? self::popraw($odn) : null;
        }
        if (! preg_match('~^(https?):(//[^/?#]*)([^?#]*)~i', $baza, $b)) {
            return null;
        }
        if (str_starts_with($odn, '//')) {
            return self::popraw("$b[1]:$odn");
        }
        $sciezka = $b[3] === '' ? '/' : $b[3];
        if ($odn[0] === '?') {
            return self::popraw("$b[1]:$b[2]$sciezka$odn");
        }
        [$plik, $zapytanie] = array_pad(explode('?', $odn, 2), 2, null);
        if ($plik[0] !== '/') {
            $plik = substr($sciezka, 0, strrpos($sciezka, '/') + 1) . $plik;
        }
        $wynik = [];
        $czesci = explode('/', $plik);
        $ostatnia = count($czesci) - 1;
        foreach ($czesci as $i => $cz) {
            if ($cz === '..') {
                if (count($wynik) > 1) {
                    array_pop($wynik);
                }
            } elseif ($cz !== '.') {
                $wynik[] = $cz;
                continue;
            }
            if ($i === $ostatnia) {
                $wynik[] = '';
            }
        }

        return self::popraw("$b[1]:$b[2]" . implode('/', $wynik) . ($zapytanie === null ? '' : "?$zapytanie"));
    }

    /** Czy adres IP należy do internetu, a nie do sieci domowej albo samego komputera. */
    public static function publiczny(string $ip): bool
    {
        if (! filter_var($ip, FILTER_VALIDATE_IP, FILTER_FLAG_IPV4 | FILTER_FLAG_NO_PRIV_RANGE | FILTER_FLAG_NO_RES_RANGE)) {
            return false;
        }
        $n = ip2long($ip);

        // 100.64.0.0/10: sieci operatorów; 192.0.0.0/24, 198.18.0.0/15: zakresy specjalne; od 224: grupowe
        return ($n >> 22) !== (ip2long('100.64.0.0') >> 22)
            && ($n >> 8) !== (ip2long('192.0.0.0') >> 8)
            && ($n >> 17) !== (ip2long('198.18.0.0') >> 17)
            && ($n >> 24) < 224;
    }

    /** Czy łączący się komputer jest w sieci lokalnej (albo to ten sam komputer). */
    public static function lokalny(string $ip): bool
    {
        if (preg_match('~^::ffff:([\d.]+)$~i', $ip, $c)) {
            $ip = $c[1];
        }

        return $ip === '::1' || preg_match('~^(127|10)\.|^192\.168\.|^172\.(1[6-9]|2\d|3[01])\.|^169\.254\.~', $ip) === 1;
    }
}
