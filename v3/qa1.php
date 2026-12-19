<?php
require __DIR__.'/hpg/hpg-qa.php';
$f = $argv[1]; $meta = json_decode(file_get_contents($argv[2]), true);
$a = $meta; $a['html'] = file_get_contents($f);
$r = hpg_qa($a);
echo "ERRORS (".count($r['errors'])."):\n";
foreach($r['errors'] as $e) echo "  - $e\n";
echo "WARNINGS (".count($r['warnings'])."):\n";
foreach($r['warnings'] as $w) echo "  - $w\n";
