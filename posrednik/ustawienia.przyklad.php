<?php

declare(strict_types=1);

// Wzór ustawień: skopiuj ten plik jako ustawienia.php i zmień w kopii, co trzeba.
return [
    // Pusty klucz: pośrednik odpowiada tylko komputerom z sieci lokalnej.
    // Na serwerze w internecie wpisz tu długie hasło z liter i cyfr. Adres pośrednika to wtedy
    // http://serwer/posrednik/index.php/HASLO/ i bez hasła nikt go nie użyje.
    'klucz' => '',

    // Osobne hasło dla użytkowników dyskietki publicznej, z limitami pobrań: dla jednego adresu IP
    // na godzinę i dla wszystkich gości razem na dzień. Pusty klucz wyłącza dostęp dla gości.
    // Działa tylko razem z hasłem głównym (klucz wyżej).
    'goscie' => ['klucz' => '', 'na_godzine' => 60, 'na_dzien' => 2000],

    // Strony przygotowane dla C128: przeglądarka otwiera je sama, bez upraszczania.
    'bezposrednio' => [
        'jasonek.pl/c128net/',
        'teensy.jasonek.pl/',
    ],

    // Odsyłacze na stronie głównej pośrednika: adres => opis.
    'polecane' => [
        'pl.wikipedia.org/wiki/Commodore_128' => 'Wikipedia: Commodore 128',
        'pl.wikipedia.org/' => 'Wikipedia: strona główna',
        'www.c64-wiki.com/wiki/C128' => 'C64-Wiki: C128 (po angielsku)',
        'news.ycombinator.com/' => 'Hacker News (po angielsku)',
        'www.php.net/manual/en/language.oop5.php' => 'Podręcznik PHP: klasy i obiekty (po angielsku)',
    ],

    // Po ilu sekundach strona jest pobierana z internetu od nowa.
    'pamiec' => 600,
];
