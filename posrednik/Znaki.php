<?php

declare(strict_types=1);

/** Zamienia tekst na znaki, które przeglądarka C128 umie narysować. */
final class Znaki
{
    // Zakres łaciński i pojedyncze znaki z tablicy "unil/unih" w src/znaki.asm
    private const OBCE = '~[^\x{20}-\x{7e}\x{a0}-\x{ac}\x{ae}-\x{17f}\x{218}-\x{21b}\x{2010}-\x{2015}\x{2018}-\x{201a}\x{201c}-\x{201e}\x{2022}\x{2026}\x{2039}\x{203a}\x{20ac}\x{2122}\x{2190}-\x{2192}\x{2212}\x{2500}\n\t]+~u';

    private const ZAMIANY = [
        '≤' => '<=', '≥' => '>=', '≠' => '!=', '≈' => '~', '✓' => 'v', '✔' => 'v', '✗' => 'x', '✘' => 'x',
        '•' => '•', '▪' => '•', '●' => '•', '◦' => '•', '■' => '•', '·' => '·', '⋅' => '·', '′' => "'", '″' => '"', '‟' => '"',
        '⟨' => '<', '⟩' => '>', '∞' => 'nieskonczonosc', '√' => 'sqrt', '↓' => 'v', '↔' => '<->', '⇒' => '=>', '→' => '→',
        '⁄' => '/', '∕' => '/', '№' => 'nr ', "\u{2028}" => "\n", "\u{2029}" => "\n", "\r" => '',
        '─' => '─', '━' => '─', '│' => '|', '┃' => '|', '┌' => '+', '┐' => '+', '└' => '+', '┘' => '+', '├' => '+', '┤' => '+', '┼' => '+', '┬' => '+', '┴' => '+',
        '═' => '=', '║' => '|', '█' => '#', '⁰' => '^0', '⁴' => '^4', '⁵' => '^5', '⁶' => '^6', '⁷' => '^7', '⁸' => '^8', '⁹' => '^9',
    ];

    private static ?object $latin = null;

    public static function dopasuj(string $t): string
    {
        if (! preg_match('~[^\x20-\x7e\n]~', $t)) {
            return $t;
        }
        // znaki złożone (litera i osobny ogonek) w jeden znak
        if (class_exists('Normalizer') && ($n = Normalizer::normalize($t)) !== false) {
            $t = $n;
        }
        $t = strtr($t, self::ZAMIANY);
        // różne szerokości spacji to dla nas zwykła spacja
        $t = preg_replace('~[\x{2000}-\x{200a}\x{202f}\x{205f}\x{3000}]~u', ' ', $t) ?? '';

        return preg_replace_callback(self::OBCE, fn (array $z): string => self::obce($z[0]), $t) ?? '';
    }

    private static function obce(string $z): string
    {
        // emoji, znaki sterujące, niewidoczne i ikony z czcionek po prostu znikają
        $z = preg_replace('~[\p{C}\p{So}\p{Sk}\p{M}]+~u', '', $z) ?? '';
        if ($z === '') {
            return '';
        }
        if (class_exists('Transliterator')) {   // cyrylica, greka i inne pisma na litery łacińskie
            self::$latin ??= Transliterator::create('Any-Latin; Latin-ASCII') ?? new stdClass;
            if (self::$latin instanceof Transliterator) {
                $z = self::$latin->transliterate($z) ?: $z;
            }
        }

        // znaki wymowy bez odpowiednika (np. hamza) pomijamy, resztę zastępuje znak zapytania
        return preg_replace(['~[\p{Lm}\p{Sk}\p{M}]~u', '~[^\x20-\x7e]~u'], ['', '?'], $z) ?? '?';
    }

    /** Treść strony w dowolnym kodowaniu => UTF-8. */
    public static function utf8(string $tresc, string $typ): string
    {
        if (str_starts_with($tresc, "\xef\xbb\xbf")) {
            return mb_scrub(substr($tresc, 3), 'UTF-8');
        }
        if (preg_match('~^(\xff\xfe|\xfe\xff)~', $tresc)) {
            return (string) mb_convert_encoding($tresc, 'UTF-8', 'UTF-16');
        }
        $kod = '';
        if (preg_match('~charset\s*=\s*["\']?([\w:.-]+)~i', $typ, $c)
            || preg_match('~<meta[^>]+charset\s*=\s*["\']?([\w:.-]+)~i', substr($tresc, 0, 4096), $c)
            || preg_match('~^<\?xml[^>]+encoding=["\']([\w:.-]+)~i', $tresc, $c)) {
            $kod = strtoupper($c[1]);
        }
        if ($kod === '') {
            $kod = mb_check_encoding($tresc, 'UTF-8') ? 'UTF-8' : 'WINDOWS-1250';
        }
        if ($kod === 'ISO-8859-1') {
            $kod = 'WINDOWS-1252';  // tak samo traktują to przeglądarki
        }
        if (! in_array($kod, ['UTF-8', 'UTF8'], true)) {
            $wynik = @iconv($kod, 'UTF-8//IGNORE', $tresc);
            if ($wynik !== false && $wynik !== '') {
                return $wynik;
            }
        }

        return mb_scrub($tresc, 'UTF-8');
    }
}
