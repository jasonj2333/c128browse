<?php

declare(strict_types=1);

/*
 * Pośrednik dla przeglądarki C128: pobiera strony (także HTTPS) i upraszcza je.
 *
 * Adresy:  ?pl.wikipedia.org/wiki/C64      strona (bez podanego rodzaju: https)
 *          ?http://serwer.pl/              strona po zwykłym http
 *          ?3,serwer.pl/                   trzecia część długiej strony
 *          ?!,serwer.pl/                   cała strona, razem z menu i stopką
 *          ?=1a2b3c4d5e                    zapamiętany długi adres
 *          ?i,serwer.pl/zdjecie.jpg       obrazek zamieniony na dane dla układu VDC (Obraz.php)
 *          ?s,commodore+128                szukanie w Wikipedii (?s2, druga strona wyników, ?sen, po angielsku)
 */
require __DIR__ . '/Pobieranie.php';
require __DIR__ . '/Upraszczanie.php';
require __DIR__ . '/Wyszukiwanie.php';
require __DIR__ . '/Obraz.php';

const WERSJA = '3';
const NAJDLUZSZY = 200;     // dłuższy adres nie zmieści się w zakładkach na C128

$ust = require __DIR__ . '/ustawienia.php';
ini_set('display_errors', '0');
// Po tym nagłówku widać, które wersje plików naprawdę działają na serwerze (strony / obrazki).
define('WERSJA_OBRAZOW', defined('Obraz::WERSJA') ? constant('Obraz::WERSJA') : 'stara');
header('X-Posrednik: ' . WERSJA . '/' . WERSJA_OBRAZOW);

function wyslij(string $tytul, string $tresc, int $kod = 200): never
{
    http_response_code($kod);
    header('Content-Type: text/html; charset=utf-8');
    header('X-Robots-Tag: noindex');
    echo '<title>', Upraszczanie::html($tytul), "</title>\n", $tresc;
    exit;
}

function komunikat(string $tekst, int $kod, string $dodatek = ''): never
{
    wyslij('Pośrednik', '<h2>Nie udało się otworzyć strony</h2><p>' . Upraszczanie::html(Znaki::dopasuj($tekst))
        . "</p>$dodatek<p><a href=\"?\">Strona główna pośrednika</a></p>", $kod);
}

function przenies(string $adres): never
{
    http_response_code(302);
    header("Location: $adres");
    exit;
}

// --- kto może korzystać ---
$ip = $_SERVER['REMOTE_ADDR'] ?? '';
$podany = trim((string) ($_SERVER['PATH_INFO'] ?? ''), '/');
$goscie = $ust['goscie'] ?? ['klucz' => ''];
$gosc = false;
if ($ust['klucz'] !== '') {
    $wolno = hash_equals($ust['klucz'], $podany);
} else {
    // nagłówki innego pośrednika oznaczają, że REMOTE_ADDR nie jest adresem prawdziwego klienta
    $wolno = Adres::lokalny($ip) && ! isset($_SERVER['HTTP_X_FORWARDED_FOR']) && ! isset($_SERVER['HTTP_X_REAL_IP']) && ! isset($_SERVER['HTTP_FORWARDED']);
}
if (! $wolno && $ust['klucz'] !== '' && $goscie['klucz'] !== '') {
    $wolno = $gosc = hash_equals($goscie['klucz'], $podany);
}
if (! $wolno) {
    komunikat('Brak dostępu do pośrednika. Jeśli używasz dyskietki publicznej, pobierz jej nowszą wersję.', 403);
}

// --- pamięć podręczna ---
$katalog = sys_get_temp_dir() . '/c128-posrednik-' . substr(md5(__DIR__), 0, 8);
if (! is_dir($katalog)) {
    @mkdir($katalog, 0700, true);
}
if (random_int(1, 40) === 1) {
    foreach (glob("$katalog/*") ?: [] as $plik) {
        $dni = str_ends_with($plik, '.adres') ? 180 : 1;
        if (@filemtime($plik) < time() - $dni * 86400) {
            @unlink($plik);
        }
    }
}

/** Dolicza jedno pobranie do licznika. Zwraca false, gdy limit jest wyczerpany albo licznika nie da się zapisać. */
$policz = function (string $licznik, int $limit) use ($katalog): bool {
    $f = @fopen("$katalog/$licznik.licznik", 'c+');
    if ($f === false || ! flock($f, LOCK_EX)) {
        return false;
    }
    $ile = (int) stream_get_contents($f);
    $wolne = $ile < $limit;
    if ($wolne) {
        rewind($f);
        $wolne = fwrite($f, (string) ($ile + 1)) !== false;
    }
    fclose($f);

    return $wolne;
};

/** Dolicza gościowi jedno pobranie z internetu; po przekroczeniu limitu kończy pracę komunikatem. */
$liczGoscia = function () use ($gosc, $goscie, $ip, $policz): void {
    if (! $gosc) {
        return;
    }
    if (! $policz('g' . date('YmdH') . '-' . substr(hash('sha256', $ip), 0, 16), $goscie['na_godzine'])) {
        komunikat("Limit $goscie[na_godzine] stron na godzinę został wykorzystany. Spróbuj później.", 429);
    }
    if (! $policz('d' . date('Ymd'), $goscie['na_dzien'])) {
        komunikat('Dzienny limit wszystkich gości został wykorzystany. Spróbuj jutro.', 429);
    }
};

// --- odsyłacze na stronach prowadzą z powrotem do pośrednika ---
$moj = 'http://' . ($_SERVER['HTTP_HOST'] ?? '') . strtok($_SERVER['REQUEST_URI'] ?? '/', '?');

/** Czy to strona zrobiona dla C128; wtedy zwraca jej adres po zwykłym http. */
$bezposrednio = function (string $adres) use ($ust): ?string {
    $bez = preg_replace('~^https?://~', '', $adres);
    foreach ($ust['bezposrednio'] as $poczatek) {
        if (str_starts_with($bez, $poczatek)) {
            return "http://$bez";
        }
    }

    return null;
};
/** Pełny adres => krótki zapis do zapytania. */
$skroc = function (string $adres) use ($moj, $katalog): string {
    $krotki = preg_replace('~^https://~', '', $adres);
    if (strlen($moj) + strlen($krotki) + 6 <= NAJDLUZSZY) {
        return $krotki;
    }
    $znak = substr(hash('sha256', $adres), 0, 12);
    $plik = "$katalog/$znak.adres";
    if (! is_file($plik)) {
        file_put_contents($plik, $adres, LOCK_EX);
    } elseif (filemtime($plik) < time() - 86400) {
        touch($plik);
    }

    return "=$znak";
};
/** Usuwa znaczniki śledzące, które tylko wydłużają adres. */
$oczysc = fn (string $adres): string => str_contains($adres, '?')
    ? rtrim(preg_replace('~(?<=[?&])(?:utm_\w+|fbclid|gclid|mc_[ce]id)=[^&]*&?~', '', $adres), '?&')
    : $adres;
$odsylacz = function (string $adres) use ($bezposrednio, $skroc, $oczysc): string {
    $adres = $oczysc($adres);

    return $bezposrednio($adres) ?? '?' . $skroc($adres);
};

$odsylaczObrazka = fn (string $adres): string => '?i,' . $skroc($oczysc($adres));

// --- o co prosi C128 ---
$zapytanie = (string) ($_SERVER['QUERY_STRING'] ?? '');
$obrazek = str_starts_with($zapytanie, 'i,');
if ($obrazek) {
    $zapytanie = substr($zapytanie, 2);
}
$czesc = 1;
$cala = false;
if (! $obrazek && preg_match('~^(\d{0,3})(!?),(.*)$~s', $zapytanie, $c)) {
    $czesc = max(1, (int) $c[1]);
    $cala = $c[2] === '!';
    $zapytanie = $c[3];
}
if (! $obrazek && preg_match('~^s(en)?(\d{0,2}),(.*)$~s', $zapytanie, $c)) {
    $haslo = Wyszukiwanie::haslo($c[3]);
    if ($haslo === '') {
        komunikat('Nie podano, czego szukać. Naciśnij S i wpisz hasło.', 400);
    }
    $jezyk = $c[1] ?: 'pl';
    $nr = max(1, (int) $c[2]);
    $plik = "$katalog/" . hash('sha256', WERSJA . "s $jezyk $nr $haslo") . '.json';
    $wyniki = is_file($plik) && filemtime($plik) > time() - $ust['pamiec'] ? json_decode((string) file_get_contents($plik), true) : null;
    if (! is_array($wyniki)) {
        $liczGoscia();
        $start = microtime(true);
        for ($proba = 1; ; $proba++) {
            try {
                $p = (new Pobieranie())->pobierz(Wyszukiwanie::adres($haslo, $jezyk, $nr));
            } catch (BladPobierania $e) {
                komunikat($e->getMessage(), 502);
            }
            $wyniki = $p['kod'] === 200 ? Wyszukiwanie::odczytaj($p['tresc']) : null;
            if ($wyniki !== null) {
                break;
            }
            if ($proba === 2 || microtime(true) > $start + 3) {     // C128 nie czeka dłużej niż 17 s
                komunikat("Wikipedia nie podała wyników (kod $p[kod]). Spróbuj za chwilę: klawisz R.", 502);
            }
            sleep(1);
        }
        file_put_contents($plik, json_encode($wyniki, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE), LOCK_EX);
    }
    wyslij(Znaki::dopasuj("Szukaj: $haslo"), Wyszukiwanie::html($wyniki, $haslo, $jezyk, $nr, $odsylacz));
}
if ($zapytanie === '') {
    $h = '<h2>Pośrednik C128</h2><p>Otwiera zwykłe strony internetowe, także HTTPS, i upraszcza je dla C128.</p><p><b>Na początek</b></p><ul>';
    foreach ($ust['polecane'] as $adres => $opis) {
        $h .= '<li><a href="' . strtr($odsylacz(Adres::popraw($adres)), ['&' => '&amp;']) . '">' . Upraszczanie::html($opis) . '</a>';
    }
    wyslij('Pośrednik C128', $h . '</ul><p><b>Wikipedia</b></p><p>Naciśnij S i wpisz, czego szukasz.</p><p><b>Inna strona</b></p><p>Naciśnij U i dopisz jej adres po znaku zapytania, np.:</p><p>'
        . Upraszczanie::html(strlen($moj) < 100 ? $moj : '...') . '?pl.wikipedia.org</p>');
}
if ($zapytanie[0] === '=') {
    $plik = "$katalog/" . substr($zapytanie, 1) . '.adres';
    if (! preg_match('~^=[0-9a-f]{12}$~', $zapytanie) || ! is_file($plik)) {
        komunikat('Ten skrócony adres już wygasł. Wejdź na stronę jeszcze raz od początku.', 404);
    }
    $zapytanie = (string) file_get_contents($plik);
}
$adres = Adres::popraw($zapytanie);
if ($adres === null) {
    komunikat("Nieprawidłowy adres: $zapytanie", 400);
}
if ($obrazek) {
    $plik = "$katalog/" . hash('sha256', WERSJA . 'i' . WERSJA_OBRAZOW . " $adres") . '.obraz';
    if (is_file($plik) && filemtime($plik) > time() - 86400) {
        $dane = (string) file_get_contents($plik);
    } else {
        $liczGoscia();
        try {
            $p = (new Pobieranie(10_000_000))->pobierz($adres);
            if ($p['kod'] >= 400) {
                komunikat("Serwer obrazka odpowiedział błędem $p[kod].", 502);
            }
            if (str_contains(strtolower($p['typ']), 'html')) {      // np. strona z opisem zdjęcia
                przenies("$moj?" . $skroc($adres));
            }
            $dane = Obraz::zamien($p['tresc']);
        } catch (BladPobierania $e) {
            komunikat($e->getMessage(), 502);
        } catch (BladObrazka $e) {
            komunikat($e->getMessage(), 415);
        }
        file_put_contents($plik, $dane, LOCK_EX);
    }
    header('Content-Type: ' . Obraz::TYP);
    header('Content-Length: ' . strlen($dane));
    exit($dane);
}
if (($prosto = $bezposrednio($adres)) !== null) {
    przenies($prosto);
}

// --- strona z pamięci albo z internetu ---
$plik = "$katalog/" . hash('sha256', WERSJA . ($cala ? '!' : '') . "$moj $adres") . '.json';
$strona = $stara = null;
if (is_file($plik)) {
    $stara = json_decode((string) file_get_contents($plik), true);
    if (filemtime($plik) > time() - $ust['pamiec']) {
        $strona = $stara;
    }
}
if (! is_array($strona)) {
    $liczGoscia();    // strony z pamięci nic nie kosztują, więc liczymy tylko prawdziwe pobrania
    try {
        $p = (new Pobieranie())->pobierz($adres);
        $blad = $p['kod'] >= 400 && $p['kod'] !== 404;
    } catch (BladPobierania $e) {
        $blad = true;
        $p = null;
    }
    if ($blad && is_array($stara)) {    // serwer chwilowo odmawia: lepsza starsza wersja niż żadna
        $strona = $stara;
    } elseif ($p === null) {
        komunikat($e->getMessage(), 502, '<p>Adres: ' . Upraszczanie::html($adres) . '</p>');
    }
}
if (! is_array($strona)) {
    $typ = strtolower(trim(explode(';', $p['typ'])[0]));
    if (($prosto = $bezposrednio($p['adres'])) !== null) {
        przenies($prosto);
    }
    $htmlowa = str_contains($typ, 'html') || ($typ === '' && preg_match('~<(!doctype|html|body|p|a)\b~i', substr($p['tresc'], 0, 2000)));
    if ($htmlowa) {
        // strona dla C128 z grafiką PETSCII: niech przeglądarka pobierze ją sama
        if (str_starts_with($p['adres'], 'http:') && stripos($p['tresc'], '<petscii') !== false) {
            przenies($p['adres']);
        }
        $u = new Upraszczanie(Znaki::utf8($p['tresc'], $p['typ']), $p['adres'], $odsylacz, $cala, $odsylaczObrazka);
    } elseif (str_starts_with($typ, 'text/') || in_array($typ, ['application/json', 'application/xml', 'application/javascript'], true)) {
        $u = Upraszczanie::tekst(Znaki::utf8($p['tresc'], $p['typ']), $p['adres']);
    } elseif (str_starts_with($typ, 'image/')) {
        przenies($moj . $odsylaczObrazka($adres));
    } else {
        komunikat('To nie jest strona, tylko plik: ' . ($typ ?: 'nieznany rodzaj') . '.', 415);
    }
    if ($p['kod'] >= 400 && $u->znakow() < 200) {
        komunikat("Serwer strony odpowiedział błędem $p[kod]. Spróbuj za chwilę: B (wstecz) i jeszcze raz odsyłacz.", 502);
    }
    if ($u->znakow() < 40) {
        komunikat('Na tej stronie nie ma tekstu do pokazania. Pewnie działa tylko z JavaScriptem.', 502);
    }
    $strona = [
        'adres' => $p['adres'],
        'kod' => $p['kod'],
        'tytul' => $u->tytul !== '' ? $u->tytul : (string) parse_url($p['adres'], PHP_URL_HOST),
        'okrojona' => $u->okrojona,
        'czesci' => $u->czesci(),
    ];
    if ($p['kod'] < 400) {
        file_put_contents($plik, json_encode($strona, JSON_UNESCAPED_UNICODE | JSON_INVALID_UTF8_SUBSTITUTE), LOCK_EX);
    }
}

// --- odpowiedź ---
header('X-Adres: ' . $strona['adres']);     // dokąd naprawdę trafiliśmy po przekierowaniach
$ile = count($strona['czesci']);
$czesc = min($czesc, $ile);
$cel = strtr($skroc($adres), ['&' => '&amp;']);
$tryb = $cala ? '!' : '';
$przejdz = fn (int $nr): string => $nr === 1 && ! $cala ? "?$cel" : "?$nr$tryb,$cel";

$gora = '';
if ($strona['kod'] >= 400) {
    $gora .= "<p>Serwer strony odpowiedział błędem $strona[kod].</p>";
}
if ($czesc > 1) {
    $gora .= "<div>Część $czesc z $ile - <a href=\"" . $przejdz($czesc - 1) . '">poprzednia</a></div>';
}
$dol = [];
if ($czesc < $ile) {
    $dol[] = '<a href="' . $przejdz($czesc + 1) . '">Dalej: część ' . ($czesc + 1) . " z $ile</a>";
}
if ($cala) {
    $dol[] = "<a href=\"?$cel\">Tylko treść</a>";
} elseif ($strona['okrojona']) {
    $dol[] = "<a href=\"?!,$cel\">Cała strona z menu</a>";
}
$dol[] = '<a href="?">Pośrednik</a>';
wyslij($strona['tytul'], $gora . $strona['czesci'][$czesc - 1] . '<hr>' . implode(' | ', $dol));
