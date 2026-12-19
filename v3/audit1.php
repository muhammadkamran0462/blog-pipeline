<?php
/**
 * audit1.php — the single pre-publish gate.
 *
 *   php audit1.php <article>.html <meta>.json
 *
 * Runs the build QA (hpg_qa) and the SEO/AEO/GEO audit (hpg_audit) together.
 * Exit code 1 while any ERROR remains. Nothing is published until this exits 0.
 */
require __DIR__.'/hpg/hpg-qa.php';
require __DIR__.'/hpg/hpg-audit.php';

if ($argc < 3) { fwrite(STDERR, "usage: php audit1.php <article>.html <meta>.json\n"); exit(2); }
$f = $argv[1];
if (!is_file($f)) { fwrite(STDERR, "no such article: $f\n"); exit(2); }
$meta = json_decode(file_get_contents($argv[2]), true);
if (!$meta) { fwrite(STDERR, "bad meta json: {$argv[2]}\n"); exit(2); }

$a = $meta;
$a['html'] = file_get_contents($f);

$qa = hpg_qa($a);
$au = hpg_audit($a);

$err = array_merge(
    array_map(function ($x) { return "[BUILD] $x"; }, $qa['errors']),
    $au['errors']
);
$warn = array_merge(
    array_map(function ($x) { return "[BUILD] $x"; }, $qa['warnings']),
    $au['warnings']
);

printf("%s  (%s)\n", basename($f), $meta['country'] ?? '?');
printf("ERRORS (%d):\n", count($err));
foreach ($err as $x) echo "  x $x\n";
printf("WARNINGS (%d):\n", count($warn));
foreach ($warn as $x) echo "  ! $x\n";

if (!$err && !$warn) echo "CLEAN - ready to publish\n";
elseif (!$err)       echo "NO ERRORS - fix or justify each warning before publishing\n";
else                 echo "BLOCKED - do not publish\n";

exit($err ? 1 : 0);
