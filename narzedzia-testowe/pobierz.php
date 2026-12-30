<?php // test: strona przez proxy kontenera -> uproszczona, + kontrola limitow
require $argv[1].'/Pobieranie.php'; require $argv[1].'/Upraszczanie.php';
class P extends Pobieranie{protected function polaczenie(CurlHandle $c,string $a):void{curl_setopt($c,CURLOPT_CAINFO,getenv('HOME').'/.ccr/ca-bundle.crt');}}
$t=microtime(true);$p=(new P)->pobierz(Adres::popraw($argv[2]));$t1=microtime(true);
$u=new Upraszczanie(Znaki::utf8($p['tresc'],$p['typ']),$p['adres'],fn($a)=>'?'.preg_replace('~^https://~','',$a),isset($argv[3]));
$cz=$u->czesci();fprintf(STDERR,"%d %s %dB pob %.1fs upr %.2fs znakow %d czesci %d [%s] okr=%d\n",$p['kod'],$p['adres'],strlen($p['tresc']),$t1-$t,microtime(true)-$t1,$u->znakow(),count($cz),implode(',',array_map('strlen',$cz)),$u->okrojona);
echo '<title>',$u->tytul,"</title>\n",implode("\n=====\n",$cz);
