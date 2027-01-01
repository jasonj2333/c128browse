<?php

declare(strict_types=1);

require_once __DIR__ . '/Adres.php';
require_once __DIR__ . '/Znaki.php';

/**
 * Zamienia zwykłą stronę WWW na prosty HTML dla przeglądarki C128.
 * Używa tylko znaczników, które zna src/html.asm: p br b a h2 li ul pre hr div.
 * Wynik to lista bloków, a czesci() dzieli ją na części mieszczące się w pamięci VDC.
 */
final class Upraszczanie
{
    // Program mieści 320 wierszy, 250 odsyłaczy (razem z przeniesionymi do następnego wiersza) i 16 KB ich adresów
    private const WIERSZY = 290;
    private const ODSYLACZY = 170;
    private const BAJTOW = 14000;

    private const POMIJANE = ['script', 'style', 'noscript', 'template', 'svg', 'canvas', 'video', 'audio', 'iframe', 'object', 'embed',
        'input', 'button', 'select', 'textarea', 'label', 'legend', 'datalist', 'dialog', 'math', 'map', 'head', 'title', 'link', 'meta'];
    private const BLOKI = ['address', 'article', 'aside', 'blockquote', 'body', 'center', 'dd', 'details', 'div', 'dl', 'dt', 'fieldset',
        'figcaption', 'figure', 'footer', 'form', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'hr', 'li', 'main', 'menu', 'nav', 'ol', 'p',
        'pre', 'section', 'summary', 'table', 'tbody', 'td', 'tfoot', 'th', 'thead', 'tr', 'ul'];
    private const ROLE = ['navigation', 'banner', 'contentinfo', 'complementary', 'search', 'dialog', 'alertdialog', 'menu', 'menubar', 'toolbar', 'tablist'];
    // pojedyncze słowa w atrybutach class i id
    private const KLASY = '~(?:^|\s)(?:cookies?|cookie-[\w-]+|cookies-[\w-]+|gdpr[\w-]*|rodo|consent[\w-]*|newsletter[\w-]*|advert[\w-]*|ads?|ad-[\w-]+|reklama[\w-]*'
        . '|share|sharing|share-[\w-]+|social|social-[\w-]+|breadcrumbs?|sidebar|skip-link|skip-to-[\w-]+|sr-only|visually-hidden|screen-reader-text'
        . '|mw-editsection|mw-cite-backlink|mw-jump-link|noprint|navbox|vertical-navbox|metadata|toc|catlinks|printfooter|authority-control|mw-portlet[\w-]*|vector-(?:menu|dropdown|page-toolbar|toc)[\w-]*|interlanguage-link[\w-]*)(?=\s|$)~i';

    public string $tytul = '';
    public bool $okrojona = false;

    /** @var list<array{h: string, w: int, o: int, b: int, li: bool}> */
    private array $bloki = [];
    private string $adres;
    private string $baza;
    /** @var Closure(string): string */
    private Closure $odsylacz;
    /** @var (Closure(string): string)|null */
    private ?Closure $obraz;
    private bool $cala;

    // składany właśnie kawałek tekstu
    private string $bufor = '';
    private int $dl = 0;            // widoczne znaki
    private int $ods = 0;           // odsyłacze
    private int $baj = 0;           // długość ich adresów
    private int $lam = 0;           // wiersze z <br>
    private bool $spacja = true;    // na końcu bufora jest spacja

    private int $plasko = 0;        // > 0: znaczniki blokowe nie dzielą tekstu
    private bool $pre = false;
    private bool $pogrub = false;
    private int $wLinku = 0;
    private string $alt = '';
    private ?string $linkNaglowka = null;
    private bool $jestH1 = false;
    private int $wTresci = 0;       // wewnątrz <main> albo <article>
    private int $cytat = 0;
    /** @var list<int|null> stos list: numer następnego punktu albo null */
    private array $listy = [];
    private ?string $punkt = null;
    private int $znakow = 0;

    /**
     * @param Closure(string): string $odsylacz pełny adres strony => wartość href
     * @param (Closure(string): string)|null $obraz pełny adres obrazka => wartość href; null: sam opis obrazka
     */
    public function __construct(string $html, string $adres, Closure $odsylacz, bool $cala = false, ?Closure $obraz = null)
    {
        $this->obraz = $obraz;
        $this->adres = $adres;
        $this->baza = $adres;
        $this->odsylacz = $odsylacz;
        $this->cala = $cala;

        $dom = new DOMDocument();
        $bylo = libxml_use_internal_errors(true);
        // bez deklaracji w treści, bo tekst jest już w UTF-8
        $html = preg_replace('~^\s*<\?xml[^>]*\?>~i', '', $html) ?? '';
        $html = preg_replace('~<meta[^>]+charset[^>]*>~i', '', $html) ?? '';
        $html = preg_replace('~&nbsp(?!;)~', '&nbsp;', $html) ?? '';
        $dom->loadHTML('<?xml encoding="UTF-8">' . $html, LIBXML_NONET | LIBXML_COMPACT | LIBXML_PARSEHUGE);
        libxml_clear_errors();
        libxml_use_internal_errors($bylo);

        $x = new DOMXPath($dom);
        $tytul = $x->query('//title[not(ancestor::*[local-name()="svg"])]')->item(0);
        $this->tytul = trim(preg_replace('~\s+~u', ' ', Znaki::dopasuj($tytul?->textContent ?? '')) ?? '');
        $b = $x->query('//base[@href]')->item(0);
        if ($b instanceof DOMElement) {
            $this->baza = Adres::rozwin($b->getAttribute('href'), $adres) ?? $adres;
        }
        $cialo = $x->query('//body')->item(0) ?? $dom->documentElement;
        if ($cialo === null) {
            return;
        }
        $korzen = $cala ? $cialo : $this->znajdzTresc($x, $cialo);
        $this->przejdz($korzen);
        $this->zamknij();
        if (! $cala && $this->znakow < 200) {   // za dużo odrzucone: próbujemy z całą stroną
            $mam = [$this->bloki, $this->znakow, $this->okrojona, $this->jestH1];
            [$this->bloki, $this->znakow, $this->jestH1, $this->cala] = [[], 0, false, true];
            $this->przejdz($cialo);
            $this->zamknij();
            $this->okrojona = false;
            if ($this->znakow < 2 * $mam[1]) {
                [$this->bloki, $this->znakow, $this->okrojona, $this->jestH1] = $mam;
            }
        }
        if (! $this->jestH1 && $this->tytul !== '' && $this->bloki !== []) {
            array_unshift($this->bloki, ['h' => '<h1>' . self::html($this->tytul) . '</h1>', 'w' => 3, 'o' => 0, 'b' => 0, 'li' => false]);
        }
    }

    /** Zwykły tekst dzielony na części tak samo jak strona. */
    public static function tekst(string $t, string $adres): self
    {
        $u = new self('', $adres, fn (string $a): string => $a);
        $t = Znaki::dopasuj(strtr($t, ["\r\n" => "\n", "\r" => "\n"]));
        $u->dodajPre(self::html(rtrim($t)));
        $u->znakow = strlen($t);

        return $u;
    }

    public function znakow(): int
    {
        return $this->znakow;
    }

    /** @return list<string> */
    public function czesci(): array
    {
        $czesci = [];
        $h = '';
        $w = $o = $b = 0;
        $lista = false;
        foreach ($this->bloki as $blok) {
            if ($h !== '' && ($w + $blok['w'] > self::WIERSZY || $o + $blok['o'] > self::ODSYLACZY || $b + $blok['b'] > self::BAJTOW)) {
                $czesci[] = $h . ($lista ? '</ul>' : '');
                $h = '';
                $w = $o = $b = 0;
                $lista = false;
            }
            if ($lista && ! $blok['li']) {
                $h .= '</ul>';
            }
            $lista = $blok['li'];
            $h .= $blok['h'] . "\n";
            $w += $blok['w'];
            $o += $blok['o'];
            $b += $blok['b'];
        }
        if ($h !== '') {
            $czesci[] = $h . ($lista ? '</ul>' : '');
        }

        return $czesci;
    }

    public static function html(string $t): string
    {
        return strtr($t, ['&' => '&amp;', '<' => '&lt;', '>' => '&gt;']);
    }

    private function znajdzTresc(DOMXPath $x, DOMNode $cialo): DOMNode
    {
        foreach (['//main', '//*[@role="main"]', '//article'] as $gdzie) {
            $n = $x->query($gdzie);
            if ($n->length === 1 && mb_strlen(trim($n->item(0)->textContent)) > 400) {
                $this->okrojona = true;
                $this->wTresci++;

                return $n->item(0);
            }
        }

        return $cialo;
    }

    private function dzieci(DOMNode $n): void
    {
        for ($d = $n->firstChild; $d !== null; $d = $d->nextSibling) {
            $this->przejdz($d);
        }
    }

    private function przejdz(DOMNode $n): void
    {
        if ($n instanceof DOMText) {        // także CDATA
            $this->dopisz($n->data);

            return;
        }
        if (! $n instanceof DOMElement) {
            return;
        }
        $z = strtolower($n->localName);
        if ((in_array($z, self::POMIJANE, true) && ! ($this->pre && $z === 'button')) || $this->zbedny($n, $z)) {
            return;
        }
        switch ($z) {
            case 'br':
                $this->br();
                break;
            case 'img':
                $this->obrazek($n);
                break;
            case 'a':
                $this->link($n);
                break;
            case 'b':
            case 'strong':
                $this->pogrub($n);
                break;
            case 'q':
                $this->dopisz('"');
                $this->dzieci($n);
                $this->dopisz('"');
                break;
            case 'sup':
                $t = trim($n->textContent);
                if (preg_match('~^\[.*\]$~u', $t)) {
                    break;                  // przypisy
                }
                if (preg_match('~^[+−-]?\d+$~u', $t)) {
                    $this->dopisz('^');
                }
                $this->dzieci($n);
                break;
            default:
                if (! in_array($z, self::BLOKI, true)) {
                    $this->dzieci($n);
                } elseif ($this->plasko > 0) {
                    $this->dopisz($this->pre ? '' : ' ');
                    $this->dzieci($n);
                    $this->dopisz($this->pre ? "\n" : ' ');
                } else {
                    $this->blok($n, $z);
                }
        }
    }

    private function zbedny(DOMElement $n, string $z): bool
    {
        if ($n->hasAttribute('hidden') || preg_match('~display\s*:\s*none|visibility\s*:\s*hidden~i', $n->getAttribute('style'))) {
            return true;
        }
        if ($this->cala || $z === 'body' || $z === 'main') {
            return false;
        }
        $tak = in_array($z, ['nav', 'aside'], true)
            || (in_array($z, ['header', 'footer'], true) && $this->wTresci === 0)
            || $n->getAttribute('aria-hidden') === 'true'
            || in_array(strtolower($n->getAttribute('role')), self::ROLE, true)
            || preg_match(self::KLASY, $n->getAttribute('class') . ' ' . $n->getAttribute('id')) === 1;
        if ($tak && trim($n->textContent) !== '') {
            $this->okrojona = true;
        }

        return $tak;
    }

    private function blok(DOMElement $n, string $z): void
    {
        $this->zamknij();
        switch ($z) {
            case 'h1':
            case 'h2':
            case 'h3':
            case 'h4':
            case 'h5':
            case 'h6':
                $this->naglowek($n, $z);
                break;
            case 'hr':
                $this->dodaj('<hr>', 1);
                break;
            case 'pre':
                $this->plasko++;
                $this->pre = true;
                $this->dzieci($n);
                $this->plasko--;
                $this->pre = false;
                $h = rtrim($this->bufor);
                [$dl, $ods, $baj] = [$this->dl, $this->ods, $this->baj];
                $this->czysc();
                $this->znakow += $dl;
                $this->dodajPre($h, $ods, $baj);
                break;
            case 'ul':
            case 'menu':
            case 'ol':
                $this->listy[] = $z === 'ol' ? max(1, (int) ($n->getAttribute('start') ?: 1)) : null;
                $this->dzieci($n);
                $this->zamknij();
                array_pop($this->listy);
                $this->punkt = null;
                break;
            case 'li':
                $k = count($this->listy) - 1;
                $this->punkt = $k > 0 ? '- ' : '';
                if ($k >= 0 && $this->listy[$k] !== null) {
                    $this->punkt .= $this->listy[$k]++ . '. ';
                }
                $this->dzieci($n);
                $this->zamknij();
                $this->punkt = null;
                break;
            case 'table':
                $this->tabela($n);
                break;
            case 'dt':
                $this->pogrub($n);
                $this->zamknij('div');
                break;
            case 'blockquote':
                $this->cytat++;
                $this->dzieci($n);
                $this->zamknij('p');
                $this->cytat--;
                break;
            case 'article':
                $this->wTresci++;
                $this->dzieci($n);
                $this->zamknij();
                $this->wTresci--;
                break;
            default:
                $this->dzieci($n);
                $this->zamknij($z === 'p' ? 'p' : '');
        }
    }

    /** Dopisuje zwykły tekst do bufora. */
    private function dopisz(string $t): void
    {
        if ($t === '') {
            return;
        }
        $t = Znaki::dopasuj($t);
        if (! $this->pre) {
            $t = preg_replace('~[\s\x{a0}]+~u', ' ', $t) ?? '';
            if ($this->spacja) {
                $t = ltrim($t, ' ');
            }
        }
        if ($t === '') {
            return;
        }
        $this->spacja = ! $this->pre && str_ends_with($t, ' ');
        $this->dl += mb_strlen($t);
        $this->bufor .= self::html($t);
    }

    private function br(): void
    {
        if ($this->pre) {
            $this->dopisz("\n");
        } elseif ($this->plasko > 0) {
            $this->dopisz(' ');
        } elseif ($this->dl > 0 && ! str_ends_with($this->bufor, '<br><br>')) {
            $this->bufor .= '<br>';
            $this->lam++;
            $this->spacja = true;
        }
    }

    private function obrazek(DOMElement $n): void
    {
        $alt = trim(preg_replace('~\s+~u', ' ', Znaki::dopasuj($n->getAttribute('alt'))) ?? '');
        if (mb_strlen($alt) < 3 || preg_match('~\.(jpe?g|png|gif|webp|svg)$|^(image|logo|icon|obrazek|zdjęcie|ilustracja|grafika|photo)$~iu', $alt)) {
            $alt = '';
        }
        if (mb_strlen($alt) > 100) {
            $alt = mb_substr($alt, 0, 97) . '...';
        }
        if ($this->wLinku === 0 && ($cel = $this->adresObrazka($n, $alt !== '')) !== null) {
            $this->wstawObraz($cel, $alt);

            return;
        }
        if ($alt === '') {
            return;
        }
        if ($this->wLinku > 0) {
            $this->alt = $alt;      // przyda się tylko wtedy, gdy odsyłacz nie ma tekstu
        } else {
            $this->dopisz(" [$alt] ");
        }
    }

    /** Adres obrazka wart osobnego odsyłacza; null: ikona, ozdoba albo rodzaj, którego Obraz.php nie zamieni. */
    private function adresObrazka(DOMElement $n, bool $opisany): ?string
    {
        if ($this->obraz === null) {
            return null;
        }
        // po słowie data- strony chowają obrazki, które JavaScript wczytuje dopiero po przewinięciu
        $src = $n->getAttribute('src');
        if ($src === '' || str_starts_with($src, 'data:')) {
            $src = $n->getAttribute('data-src') ?: $n->getAttribute('data-original') ?: $n->getAttribute('data-lazy-src');
        }
        // z kilku rozmiarów najmniejszy, który wypełni ekran C128
        $naj = 0.0;
        preg_match_all('~(\S+)\s+([\d.]+)([wx])\s*(?:,|$)~', $n->getAttribute('srcset') ?: $n->getAttribute('data-srcset'), $wersje, PREG_SET_ORDER);
        foreach ($wersje as [, $a, $ile, $jedn]) {
            $sz = (float) $ile * ($jedn === 'x' ? max(200, (int) $n->getAttribute('width')) : 1);
            if ($naj === 0.0 || ($naj < 640 ? $sz > $naj : $sz >= 640 && $sz < $naj)) {
                [$naj, $src] = [$sz, $a];
            }
        }
        $cel = $src === '' ? null : Adres::rozwin($src, $this->baza);
        $sciezka = strtolower((string) parse_url($cel ?? '', PHP_URL_PATH));
        if ($cel === null || str_ends_with($sciezka, '.svg') || str_ends_with($sciezka, '.avif')) {
            return null;
        }
        $szer = (int) $n->getAttribute('width');
        $wys = (int) $n->getAttribute('height');
        if (($szer > 0 && $szer < 90) || ($wys > 0 && $wys < 60)) {
            return null;
        }
        // bez opisu i rozmiaru: zdjęcia tak, małe grafiki GIF i PNG raczej są ozdobami
        return $opisany || $szer > 0 || $n->parentNode?->nodeName === 'figure' || preg_match('~\.(jpe?g|webp)$~', $sciezka) ? $cel : null;
    }

    private function wstawObraz(string $cel, string $alt): void
    {
        $href = ($this->obraz)($cel);
        $opis = $alt === '' ? '[Obraz]' : "[Obraz: $alt]";
        if ($this->dl > 0 && ! $this->spacja) {
            $this->bufor .= ' ';
        }
        $this->bufor .= '<a href="' . strtr($href, ['&' => '&amp;', '"' => '%22']) . '">' . self::html($opis) . '</a>' . ($this->pogrub ? '<b>' : '') . ($this->pre ? '' : ' ');
        $this->spacja = ! $this->pre;
        $this->ods++;
        $this->baj += strlen($href) + 1;
        $this->dl += mb_strlen($opis) + 7;
    }

    private function pogrub(DOMElement $n): void
    {
        if ($this->pogrub || $this->wLinku > 0 || $this->pre) {
            $this->dzieci($n);

            return;
        }
        $this->pogrub = true;
        [$bufor, $dl] = [$this->bufor, $this->dl];
        $this->bufor .= '<b>';
        $this->dzieci($n);
        $this->pogrub = false;
        if ($this->plasko === 0 && ! str_starts_with($this->bufor, $bufor . '<b>')) {
            // w środku był blok, który opróżnił bufor
            if ($this->dl > 0) {
                $this->bufor .= '</b>';
            }

            return;
        }
        if ($this->dl === $dl) {
            $this->bufor = $bufor;
        } elseif (str_ends_with($this->bufor, '<b>')) {
            $this->bufor = substr($this->bufor, 0, -3);     // odsyłacz na końcu już przywrócił biały kolor
        } else {
            $this->bufor .= '</b>';
        }
    }

    private function link(DOMElement $n): void
    {
        $cel = $n->hasAttribute('href') ? Adres::rozwin($n->getAttribute('href'), $this->baza) : null;
        if ($cel === null || $cel === explode('#', $this->adres)[0] || $this->wLinku > 0
            || str_contains($cel, '&redlink=1')) {        // w Wikipedii: strona, której jeszcze nie ma
            $this->dzieci($n);

            return;
        }
        // miniatura prowadząca do samego obrazka albo do jego strony w Wikipedii: od razu pokazujemy obrazek
        $img = $n->getElementsByTagName('img');
        if ($this->obraz !== null && $img->length === 1 && trim($n->textContent) === '') {
            $wiki = str_contains($n->getAttribute('class'), 'mw-file-description');
            if ($wiki && $this->adresObrazka($img->item(0), true) === null) {
                return;         // ikonka
            }
            if ($wiki || preg_match('~\.(jpe?g|png|gif|webp)$~i', $cel) && ! preg_match('~/wiki/~', $cel)) {
                if (! $wiki) {
                    $img->item(0)->setAttribute('src', $cel);
                    $img->item(0)->removeAttribute('srcset');
                    $img->item(0)->removeAttribute('width');
                    $img->item(0)->removeAttribute('height');
                }
                $this->obrazek($img->item(0));

                return;
            }
        }
        if ($this->plasko === 0) {
            foreach (['h1', 'h2', 'h3', 'h4', 'h5', 'h6'] as $h) {  // karta z nagłówkiem: odsyłaczem staje się nagłówek
                if ($n->getElementsByTagName($h)->length > 0) {
                    $this->linkNaglowka = $cel;
                    $this->dzieci($n);
                    $this->linkNaglowka = null;

                    return;
                }
            }
        }
        $this->wstawLink($n, $cel);
    }

    private function wstawLink(DOMElement $n, string $cel): void
    {
        $bufor = $this->bufor;
        $spacja = $this->spacja;
        $dl = $this->dl;
        $this->bufor = '';
        $this->spacja = true;
        $this->alt = '';
        $this->wLinku++;
        $this->plasko++;
        $this->dzieci($n);
        if (trim($this->bufor) === '') {
            $this->bufor = '';
            $this->dl = $dl;
            $this->spacja = true;
            $opis = $this->alt !== '' ? "[$this->alt]" : ($n->getAttribute('aria-label') ?: $n->getAttribute('title'));
            $this->dopisz($opis);
        }
        $this->plasko--;
        $this->wLinku--;
        $this->alt = '';
        $tresc = $this->bufor;
        if (trim($tresc) === '') {
            $this->bufor = $bufor;
            $this->dl = $dl;
            $this->spacja = $spacja;

            return;
        }
        // spacja sprzed tekstu odsyłacza, a dwa odsyłacze obok siebie zawsze rozdzielamy
        if ($spacja === false && ! $this->pre && (preg_match('~^\s~', $n->textContent) || preg_match('~</a>(<b>)?$~', $bufor))) {
            $bufor .= ' ';
        }
        $href = ($this->odsylacz)($cel);
        $po = $this->spacja && ! $this->pre ? ' ' : '';
        $a = '<a href="' . strtr($href, ['&' => '&amp;', '"' => '%22']) . '">' . ($this->pre ? $tresc : trim($tresc)) . '</a>';
        if ($this->pogrub) {
            $a .= '<b>';            // po </a> przeglądarka wraca do białego koloru
        }
        $this->bufor = $bufor . $a . $po;
        $this->ods++;
        $this->baj += strlen($href) + 1;
        $this->dl += 5;             // numer odsyłacza, np. "[12]"
    }

    private function naglowek(DOMElement $n, string $z): void
    {
        $this->plasko++;
        $bylo = $this->pogrub;
        $this->pogrub = true;
        if ($this->linkNaglowka !== null) {
            $this->wstawLink($n, $this->linkNaglowka);
        } else {
            $this->dzieci($n);
        }
        $this->pogrub = $bylo;
        $this->plasko--;
        $h = preg_replace('~<b>$~', '', trim($this->bufor));
        [$dl, $ods, $baj] = [$this->dl, $this->ods, $this->baj];
        $this->czysc();
        if (! preg_match('~[\p{L}\p{N}]~u', strip_tags($h))) {
            return;
        }
        if ($z === 'h1') {
            $this->jestH1 = true;
        }
        $this->znakow += $dl;
        if ($z > 'h3') {
            $h = str_replace('<b>', '', $h);    // żółty kolor po odsyłaczu pasuje tylko do h1-h3
        }
        // h1 ma litery dwa razy większe: 39 w wierszu, po dwa wiersze ekranu
        $this->dodaj("<$z>$h</$z>", $z === 'h1' ? 2 * intdiv($dl, 35) + 4 : intdiv($dl, 74) + 3, $ods, $baj);
    }

    private function tabela(DOMElement $t): void
    {
        $x = new DOMXPath($t->ownerDocument);
        $wiersze = iterator_to_array($x->query('./tr|./thead/tr|./tbody/tr|./tfoot/tr', $t));
        $uklad = $t->getElementsByTagName('table')->length > 0;
        $prosta = $t->getElementsByTagName('a')->length === 0 && $t->getElementsByTagName('br')->length === 0
            && $x->query('.//*[@colspan>1 or @rowspan>1]', $t)->length === 0;
        $komorki = [];
        foreach ($wiersze as $i => $w) {
            $komorki[$i] = iterator_to_array($x->query('./td|./th', $w));
        }
        $podpis = $x->query('./caption', $t)->item(0);
        if ($podpis instanceof DOMElement) {
            $this->plasko++;
            $this->pogrub($podpis);
            $this->plasko--;
            $this->zamknij('p');
        }
        if ($uklad) {               // tabela użyta do rozmieszczenia elementów strony
            foreach ($komorki as $i => $kk) {
                if (! $this->zbedny($wiersze[$i], 'tr')) {
                    foreach ($kk as $k) {
                        if (! $this->zbedny($k, 'td')) {
                            $this->dzieci($k);
                            $this->zamknij();
                        }
                    }
                }
            }

            return;
        }
        if ($prosta && $this->tabelaWKolumnach($komorki)) {
            return;
        }
        foreach ($komorki as $i => $kk) {
            if ($this->zbedny($wiersze[$i], 'tr')) {
                continue;
            }
            if (max([0, ...array_map(fn (DOMElement $k): int => mb_strlen(trim($k->textContent)), $kk)]) > 300) {
                foreach ($kk as $k) {   // długa treść w komórce: zwykłe akapity
                    $this->przejdz($k);
                }
                continue;
            }
            $this->plasko++;
            $kreska = false;
            foreach ($kk as $k) {
                if ($this->zbedny($k, 'td')) {
                    continue;
                }
                $przed = [$this->bufor, $this->dl, $this->spacja];
                if ($kreska) {
                    $this->bufor = rtrim($this->bufor) . ' | ';
                    $this->dl += 3;
                    $this->spacja = true;
                }
                $dl = $this->dl;
                strtolower($k->localName) === 'th' ? $this->pogrub($k) : $this->dzieci($k);
                if ($this->dl === $dl) {
                    [$this->bufor, $this->dl, $this->spacja] = $przed;
                } else {
                    $kreska = true;
                }
            }
            $this->plasko--;
            $this->zamknij('div');
        }
    }

    /** Mała tabela bez odsyłaczy: równe kolumny. Zwraca false, gdy nie mieści się na ekranie. */
    private function tabelaWKolumnach(array $komorki): bool
    {
        $dane = [];
        $szer = [];
        foreach ($komorki as $kk) {
            $w = [];
            foreach ($kk as $i => $k) {
                $this->plasko++;
                $this->wLinku++;    // bez znaczników w środku
                $this->dzieci($k);
                $this->wLinku--;
                $this->plasko--;
                $w[$i] = trim(html_entity_decode($this->bufor, ENT_QUOTES, 'UTF-8'));
                $szer[$i] = max($szer[$i] ?? 0, mb_strlen($w[$i]));
                $this->czysc();
            }
            if (implode('', $w) !== '') {
                $dane[] = $w;
            }
        }
        if (count($szer) < 2 || count($dane) < 2 || array_sum($szer) + 2 * count($szer) > 78) {
            return false;
        }
        $h = '';
        foreach ($dane as $w) {
            $wiersz = '';
            foreach ($w as $i => $t) {
                $wiersz .= $t . str_repeat(' ', $szer[$i] - mb_strlen($t) + 2);
            }
            $h .= self::html(rtrim($wiersz)) . "\n";
        }
        $this->znakow += strlen($h);
        $this->dodajPre(rtrim($h));

        return true;
    }

    /** Kończy składany kawałek i dodaje go do strony. */
    private function zamknij(string $rodzaj = ''): void
    {
        if ($this->plasko > 0) {
            return;
        }
        $h = trim(preg_replace('~(<br>\s*)+$~', '', trim($this->bufor)) ?? '');
        [$dl, $ods, $baj, $lam] = [$this->dl, $this->ods, $this->baj, $this->lam];
        $this->czysc();
        // sama kreska, kropka albo strzałka nic nie wnosi
        if ($h === '' || ! preg_match('~[\p{L}\p{N}]~u', strip_tags($h))) {
            return;
        }
        if ($this->pogrub && ! str_starts_with($h, '<b>')) {
            $h = "<b>$h</b>";
        }
        $this->znakow += $dl;
        $wierszy = intdiv($dl, 74) + 1 + $lam;
        if ($this->listy !== []) {
            if ($this->punkt !== null) {
                $h = '<li>' . $this->punkt . $h;
                $this->punkt = null;
            } else {
                $h = "<div>$h</div>";
            }
            $this->dodaj($h, $wierszy, $ods, $baj, true);

            return;
        }
        if ($this->cytat > 0) {
            $h = '&gt; ' . $h;
        }
        if ($rodzaj === '') {
            $rodzaj = $dl > 70 || $this->cytat > 0 ? 'p' : 'div';
        }
        $this->dodaj("<$rodzaj>$h</$rodzaj>", $wierszy + ($rodzaj === 'p' ? 1 : 0), $ods, $baj);
    }

    private function dodajPre(string $h, int $ods = 0, int $baj = 0): void
    {
        $h = trim($h, "\n");
        if (trim(strip_tags($h)) === '') {
            return;
        }
        $wiersze = explode("\n", $h);
        // długi tekst dzielimy na kawałki, żeby zmieścił się w częściach strony
        $kawalki = $ods === 0 ? array_chunk($wiersze, 60) : [$wiersze];
        foreach ($kawalki as $k) {
            $w = 2;
            foreach ($k as $jeden) {
                $w += intdiv(max(0, mb_strlen(html_entity_decode(strip_tags($jeden))) - 1), 80) + 1;
            }
            $this->dodaj('<pre>' . implode("\n", $k) . '</pre>', $w, $ods, $baj);
        }
    }

    private function dodaj(string $h, int $w, int $o = 0, int $b = 0, bool $li = false): void
    {
        $ostatni = end($this->bloki);
        if ($ostatni !== false && $ostatni['h'] === $h) {
            return;                 // ten sam odsyłacz lub tytuł dwa razy pod rząd
        }
        $this->bloki[] = ['h' => $h, 'w' => $w, 'o' => $o, 'b' => $b, 'li' => $li];
    }

    private function czysc(): void
    {
        $this->bufor = '';
        $this->dl = $this->ods = $this->baj = $this->lam = 0;
        $this->spacja = true;
    }
}
