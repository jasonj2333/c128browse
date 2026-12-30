<?php
$h=$_SERVER['HTTP_HOST'];file_put_contents('/tmp/t/srv.log',"$h $_SERVER[REQUEST_URI]\n",FILE_APPEND);
if(str_starts_with($h,'10.')){$_SERVER['SCRIPT_NAME']='/przegladarkaC128/posrednik/index.php';require '/tmp/t/www/przegladarkaC128/posrednik/index.php';return true;}
if($h==='start.test'){echo '<title>Start</title><h1>Test</h1><a href="https://pypi.org/project/requests/">pypi</a><p><a href="https://dlugi.test/">dlugi</a><p><a href="https://hackage.haskell.org/">hackage</a>';return true;}
$u='https://'.($h==='dlugi.test'?'pypi.org/'.str_repeat('a',210):$h.$_SERVER['REQUEST_URI']);
header("Location: $u",true,301);
