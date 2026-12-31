<?php

declare(strict_types=1);

require_once __DIR__ . '/Adres.php';

final class BladPobierania extends RuntimeException
{
}

/** Pobiera stronę z internetu. Pilnuje czasu, rozmiaru i tego, żeby nie sięgnąć do sieci domowej. */
class Pobieranie
{
    // C128 czeka na odpowiedź około 17 sekund, więc całość musi zmieścić się w krótszym czasie
    private const CZAS = 12;
    private const PRZEKIEROWANIA = 6;
    private const PORTY = [80, 443, 8080, 8443];

    // odpowiedzi, które bywają chwilowe: odmowa, za dużo zapytań, przeciążenie
    private const CHWILOWE = [403, 429, 502, 503, 504];
    private const PROBY = 3;

    /** @param int $najwiecej limit bajtów; dłuższa treść jest ucinana */
    public function __construct(private int $najwiecej = 3_000_000)
    {
    }

    /** @return array{adres: string, kod: int, typ: string, tresc: string} */
    public function pobierz(string $adres): array
    {
        $koniec = microtime(true) + self::CZAS;
        $proba = 1;
        $ch = curl_init();
        for ($i = 0; $i <= self::PRZEKIEROWANIA; $i++) {
            $tresc = '';
            $dokad = null;
            curl_setopt_array($ch, [
                CURLOPT_URL => $adres,
                CURLOPT_PROTOCOLS => CURLPROTO_HTTP | CURLPROTO_HTTPS,
                CURLOPT_FOLLOWLOCATION => false,    // przekierowania sprawdzamy sami
                CURLOPT_COOKIEFILE => '',           // ciasteczka tylko na czas tego jednego pobrania
                CURLOPT_ENCODING => '',
                CURLOPT_USERAGENT => 'Mozilla/5.0 (compatible; PrzegladarkaC128/1.0; text browser)',
                CURLOPT_HTTPHEADER => ['Accept: text/html,application/xhtml+xml,text/plain;q=0.9,*/*;q=0.1', 'Accept-Language: pl,en;q=0.7'],
                CURLOPT_CONNECTTIMEOUT => 6,
                CURLOPT_HEADERFUNCTION => function ($ch, string $wiersz) use (&$dokad): int {
                    if (preg_match('~^location:\s*(.+?)\s*$~i', $wiersz, $c)) {
                        $dokad = $c[1];
                    }

                    return strlen($wiersz);
                },
                CURLOPT_WRITEFUNCTION => function ($ch, string $porcja) use (&$tresc): int {
                    $tresc .= $porcja;

                    // zwrócenie innej liczby przerywa pobieranie; to, co już jest, wystarczy
                    return strlen($tresc) > $this->najwiecej ? 0 : strlen($porcja);
                },
            ]);
            $this->polaczenie($ch, $adres);
            $zostalo = (int) (($koniec - microtime(true)) * 1000);
            if ($zostalo < 200) {
                throw new BladPobierania('Serwer odpowiada zbyt wolno.');
            }
            curl_setopt($ch, CURLOPT_TIMEOUT_MS, $zostalo);
            curl_exec($ch);
            $blad = curl_errno($ch);
            if ($blad !== 0 && strlen($tresc) <= $this->najwiecej && ! ($blad === CURLE_OPERATION_TIMEDOUT && strlen($tresc) > 20000)) {
                throw new BladPobierania(self::opisz($blad));
            }
            $kod = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
            if ($kod >= 300 && $kod < 400 && $dokad !== null) {
                $nowy = Adres::rozwin($dokad, $adres);
                if ($nowy === null) {
                    throw new BladPobierania('Strona przenosi pod nieprawidłowy adres.');
                }
                $adres = $nowy;
                continue;
            }
            if (in_array($kod, self::CHWILOWE, true) && $proba < self::PROBY && microtime(true) < $koniec - 5) {
                $proba++;
                $i--;
                sleep(1);
                continue;
            }

            return [
                'adres' => $adres,
                'kod' => $kod,
                'typ' => (string) curl_getinfo($ch, CURLINFO_CONTENT_TYPE),
                'tresc' => $tresc,
            ];
        }
        throw new BladPobierania('Strona przenosi w kółko pod kolejne adresy.');
    }

    /** Sprawdza, dokąd prowadzi nazwa serwera, i łączy dokładnie z tym sprawdzonym adresem IP. */
    protected function polaczenie(CurlHandle $ch, string $adres): void
    {
        $serwer = (string) parse_url($adres, PHP_URL_HOST);
        $port = parse_url($adres, PHP_URL_PORT) ?? (str_starts_with($adres, 'https:') ? 443 : 80);
        if (! in_array($port, self::PORTY, true)) {
            throw new BladPobierania("Port $port nie jest dozwolony.");
        }
        $ip = gethostbynamel($serwer);
        if (! $ip) {
            throw new BladPobierania("Nie ma takiego serwera: $serwer");
        }
        foreach ($ip as $jeden) {
            if (! Adres::publiczny($jeden)) {
                throw new BladPobierania('Pośrednik nie otwiera adresów z sieci lokalnej.');
            }
        }
        curl_setopt_array($ch, [
            CURLOPT_PROXY => '',
            CURLOPT_IPRESOLVE => CURL_IPRESOLVE_V4,
            CURLOPT_RESOLVE => ["$serwer:$port:" . implode(',', $ip)],
        ]);
        // Windows bez pliku z certyfikatami w php.ini: bierzemy je z systemu
        if (PHP_OS_FAMILY === 'Windows' && ! ini_get('curl.cainfo') && ! ini_get('openssl.cafile') && defined('CURLSSLOPT_NATIVE_CA')) {
            curl_setopt($ch, CURLOPT_SSL_OPTIONS, CURLSSLOPT_NATIVE_CA);
        }
    }

    private static function opisz(int $blad): string
    {
        return match ($blad) {
            CURLE_COULDNT_RESOLVE_HOST => 'Nie ma takiego serwera.',
            CURLE_COULDNT_CONNECT => 'Nie można połączyć się z serwerem.',
            CURLE_OPERATION_TIMEDOUT => 'Serwer odpowiada zbyt wolno.',
            CURLE_SSL_CACERT, CURLE_SSL_PEER_CERTIFICATE => 'Certyfikat strony jest nieprawidłowy albo PHP nie ma pliku z certyfikatami (curl.cainfo w php.ini).',
            default => 'Błąd pobierania: ' . curl_strerror($blad) . " ($blad)",
        };
    }
}
