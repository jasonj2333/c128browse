<?php

declare(strict_types=1);

// Buduje build/przegladarka.prg i przegladarka.d64.
// Użycie: php buduj.php [adres strony startowej] [adres pośrednika HTTPS] [nazwa dyskietki bez .d64]
// Domyślny adres pośrednika i ścieżki narzędzi: buduj-lokalne.php (wzór: buduj-lokalne.przyklad.php).
// Narzędzia można też wskazać zmiennymi środowiskowymi TASS i C1541.
if (PHP_SAPI !== 'cli') {
    exit;
}
$lokalne = is_file(__DIR__ . '/buduj-lokalne.php') ? require __DIR__ . '/buduj-lokalne.php' : [];
chdir(__DIR__ . '/src');

$adres = $argv[1] ?? 'http://jasonek.pl/c128net/';
if (! preg_match('~^http://[A-Za-z0-9.-]+(:\d+)?/[\x21\x23-\x7a]*$~D', $adres) || strlen($adres) > 200) {
    exit("Nieprawidłowy adres (potrzebny pełny, np. http://serwer.pl/): $adres\n");
}
$posrednik = $argv[2] ?? $lokalne['posrednik'] ?? '';
if ($posrednik === '') {
    exit("Podaj adres pośrednika jako drugi argument albo w pliku buduj-lokalne.php.\n");
}
if (! preg_match('~^http://[A-Za-z0-9.-]+(:\d+)?/[\x21\x23-\x7a]*\?$~D', $posrednik) || strlen($posrednik) > 120) {
    exit("Nieprawidłowy adres pośrednika (ma kończyć się znakiem zapytania): $posrednik\n");
}
$nazwa = $argv[3] ?? 'przegladarka';
if (! preg_match('~^[a-z0-9-]{1,40}$~D', $nazwa)) {
    exit("Nieprawidłowa nazwa dyskietki: $nazwa\n");
}
$d64 = "../$nazwa.d64";
$tass = getenv('TASS') ?: $lokalne['tass'] ?? '64tass';
$c1541 = getenv('C1541') ?: $lokalne['c1541'] ?? 'c1541';

function uruchom(array $polecenie): void
{
    $proces = proc_open($polecenie, [1 => STDOUT, 2 => STDERR], $rury);
    if ($proces === false || proc_close($proces) !== 0) {
        exit(1);
    }
}

if (! is_dir('../build')) {
    mkdir('../build');
}
file_put_contents('adres_start.asm', "; Tworzy buduj.php\nADRES_START = \"$adres\"\nPOSREDNIK = \"$posrednik\"\n");
uruchom([$tass, '-a', '-q', '-Wall', '--cbm-prg', '-l', '../build/przegladarka.lbl', '-o', '../build/przegladarka.prg', 'przegladarka.asm']);

// Zakładki zapisane na poprzedniej dyskietce przechodzą na nową
$zakladki = '../build/zakladki.seq';
if (is_file($zakladki)) {
    unlink($zakladki);
}
if (is_file($d64)) {
    $proces = proc_open([$c1541, $d64, '-read', 'zakladki,s', $zakladki], [1 => ['pipe', 'w'], 2 => ['pipe', 'w']], $rury);
    if ($proces !== false) {
        stream_get_contents($rury[1]);
        stream_get_contents($rury[2]);
        proc_close($proces);
    }
}
$dysk = [$c1541, '-format', 'przegladarka,pl', 'd64', $d64, '-write', '../build/przegladarka.prg', 'przegladarka'];
if (is_file($zakladki) && filesize($zakladki) > 0) {
    array_push($dysk, '-write', $zakladki, 'zakladki,s');
    echo "Przenoszę zakładki z poprzedniej dyskietki.\n";
}
uruchom($dysk);
echo 'Gotowe: ', realpath($d64), ' (program ', filesize('../build/przegladarka.prg'), " bajtów, start: $adres)\n";
