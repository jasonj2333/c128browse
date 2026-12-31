<?php

declare(strict_types=1);

/** Szuka haseł w Wikipedii i układa stronę z wynikami dla C128. */
final class Wyszukiwanie
{
    public const NA_STRONIE = 10;
    private const NAJDLUZSZE = 200;     // znaków w haśle

    /** "commodore+128" z adresu => "commodore 128" */
    public static function haslo(string $zapis): string
    {
        $h = rawurldecode(strtr($zapis, '+', ' '));
        if (! mb_check_encoding($h, 'UTF-8')) {     // C128 wysyła polskie litery jako pojedyncze bajty
            $h = mb_convert_encoding($h, 'UTF-8', 'ISO-8859-2');
        }

        return mb_substr(trim(preg_replace('~[\p{C}\s]+~u', ' ', $h) ?? ''), 0, self::NAJDLUZSZE);
    }

    /** Adres zapytania do Wikipedii w podanym języku; $nr to numer strony wyników. */
    public static function adres(string $haslo, string $jezyk, int $nr): string
    {
        return "https://$jezyk.wikipedia.org/w/api.php?" . http_build_query([
            'action' => 'query', 'format' => 'json', 'formatversion' => 2,
            'generator' => 'search', 'gsrsearch' => $haslo,
            'gsrlimit' => self::NA_STRONIE, 'gsroffset' => ($nr - 1) * self::NA_STRONIE,
            // Wikipedia sama poprawia literówki, np. comodore => commodore
            'gsrinfo' => 'totalhits|rewrittenquery', 'gsrenablerewrites' => 1,
            // początek każdego artykułu jako opis
            'prop' => 'extracts', 'exintro' => 1, 'explaintext' => 1, 'exchars' => 170, 'exlimit' => 'max',
        ]);
    }

    /**
     * Odpowiedź Wikipedii => dane strony z wynikami albo null, gdy to nie są wyniki.
     *
     * @return array{ile: int, poprawione: string, wyniki: list<array{tytul: string, opis: string}>}|null
     */
    public static function odczytaj(string $json): ?array
    {
        $d = json_decode($json, true);
        if (! is_array($d) || isset($d['error']) || ! isset($d['batchcomplete']) && ! isset($d['query'])) {
            return null;
        }
        $strony = $d['query']['pages'] ?? [];
        usort($strony, fn (array $a, array $b): int => ($a['index'] ?? 0) <=> ($b['index'] ?? 0));
        $wyniki = [];
        foreach ($strony as $s) {
            $tytul = (string) $s['title'];
            $opis = trim(preg_replace('~\s+~u', ' ', $s['extract'] ?? '') ?? '');
            // "Commodore 128 – komputer domowy": tytuł jest już w odsyłaczu
            if (preg_match('~^' . preg_quote($tytul, '~') . '\s+[–—-]\s+(.+)$~u', $opis, $c)) {
                $opis = $c[1];
            }
            $wyniki[] = ['tytul' => $tytul, 'opis' => $opis];
        }
        $info = $d['query']['searchinfo'] ?? [];

        return ['ile' => (int) ($info['totalhits'] ?? count($wyniki)), 'poprawione' => (string) ($info['rewrittenquery'] ?? ''), 'wyniki' => $wyniki];
    }

    /**
     * @param array{ile: int, poprawione: string, wyniki: list<array{tytul: string, opis: string}>} $w
     * @param Closure(string): string $odsylacz pełny adres => wartość href
     */
    public static function html(array $w, string $haslo, string $jezyk, int $nr, Closure $odsylacz): string
    {
        $h = fn (string $t): string => Upraszczanie::html(Znaki::dopasuj($t));
        $gdzie = ['pl' => 'polskiej', 'en' => 'angielskiej'];
        $strona = '<h2>' . $h($haslo) . '</h2>';
        if ($w['poprawione'] !== '') {
            $strona .= '<p>Wyniki dla poprawionego hasła: <b>' . $h($w['poprawione']) . '</b></p>';
        }
        if ($w['wyniki'] === []) {
            $strona .= "<p>W $gdzie[$jezyk] Wikipedii nic nie znaleziono.</p>";
        }
        foreach ($w['wyniki'] as $wynik) {
            $adres = "https://$jezyk.wikipedia.org/wiki/" . strtr(rawurlencode(strtr($wynik['tytul'], ' ', '_')), ['%2F' => '/', '%3A' => ':', '%28' => '(', '%29' => ')', '%2C' => ',']);
            $strona .= '<p><a href="' . strtr($odsylacz($adres), ['&' => '&amp;']) . '">' . $h($wynik['tytul']) . '</a><br>' . $h($wynik['opis']) . "</p>\n";
        }
        $zapis = strtr(rawurlencode($haslo), ['%20' => '+']);
        $kod = $jezyk === 'pl' ? '' : $jezyk;
        $dol = [];
        if ($nr > 1) {
            $dol[] = "<a href=\"?s$kod" . ($nr > 2 ? $nr - 1 : '') . ",$zapis\">Poprzednie</a>";
        }
        // Wikipedia podaje najwyżej 10000 wyników, a numer strony ma u nas dwie cyfry
        if ($nr * self::NA_STRONIE < $w['ile'] && $nr < 99) {
            $dol[] = "<a href=\"?s$kod" . ($nr + 1) . ",$zapis\">Następne wyniki</a>";
        }
        $drugi = $jezyk === 'pl' ? 'en' : 'pl';
        $dol[] = '<a href="?s' . ($drugi === 'pl' ? '' : $drugi) . ",$zapis\">Szukaj w $gdzie[$drugi] Wikipedii</a>";

        return $strona . "<hr>Strona $nr, znalezionych: $w[ile]. Klawisz S: nowe hasło.<br>" . implode(' | ', $dol);
    }
}
