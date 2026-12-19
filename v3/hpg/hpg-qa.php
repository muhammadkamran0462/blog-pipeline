<?php
/**
 * hpg-qa.php — the quality gate. Pure functions, no WordPress.
 * hpg_qa(array $a): array of failure strings. Empty array = passed.
 * $a keys: country, slug, title, rm_title, rm_desc, focus, html
 */
function hpg_text($html) {
    $h = preg_replace('#<(script|style)[^>]*>.*?</\1>#si', ' ', $html);
    // close block elements with a full stop so headings, cells and list items
    // do not run into the next one and look like comma splices
    $h = preg_replace('#</(h1|h2|h3|h4|h5|h6|p|li|td|th|dt|dd|div|section|figcaption|summary|blockquote)>#i', '. ', $h);
    $h = preg_replace('#<(br|hr)\s*/?>#i', '. ', $h);
    $h = preg_replace('#<[^>]+>#', ' ', $h);
    $h = html_entity_decode($h, ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $h = preg_replace('/\s+/', ' ', $h);
    return preg_replace('/(\.\s*)+\./', '.', $h);
}

function hpg_qa(array $a) {
    $e = [];  // blocking
    $w = [];  // advisory
    $html = (string)($a['html'] ?? '');
    $txt  = hpg_text($html);
    $words = str_word_count($txt);

    $DOM = ['uk'  => 'uk.healthcarepractises.com',
            'ie'  => 'ie.healthcarepractises.com',
            'ca'  => 'ca.healthcarepractises.com',
            'ftp' => 'ftpethicscourses.co.uk'];
    // brand string the articles on each site must use
    $BRAND = ['uk' => 'Healthcare Practises', 'ie' => 'Healthcare Practises',
              'ca' => 'Healthcare Practises', 'ftp' => 'FTP Ethics Courses'];
    $c = strtolower((string)($a['country'] ?? ''));
    if (!isset($DOM[$c])) { return ['errors' => ['unknown country "' . $c . '"'], 'warnings' => []]; }

    // --- required fields
    foreach (['slug','title','rm_title','rm_desc','focus'] as $k) {
        if (trim((string)($a[$k] ?? '')) === '') $e[] = "missing field: $k";
    }
    if ($html === '') { return ['errors' => ['empty html'], 'warnings' => []]; }

    // --- shape
    if (preg_match('#<(html|body|head)[\s>]#i', $html)) $e[] = 'fragment contains <html>/<body>/<head>';
    $h1 = preg_match_all('#<h1[\s>]#i', $html);
    if ($h1 !== 1) $e[] = "expected exactly 1 <h1>, found $h1";
    if (strpos($html, '/wp-content/uploads/hpg/hpg.css') === false) $e[] = 'stylesheet link missing';
    if (strpos($html, '<style>') !== false) $e[] = 'inline <style> present (CSS must stay in hpg.css)';

    // --- length
    if ($words < 1800) $e[] = "too short: $words words (min 1800)";

    // --- brand
    if ($c === 'ftp') {
        // this site must not carry the other network's brand at all
        if (preg_match('/Healthcare Practises?/i', $html)) $e[] = 'wrong brand: this site is "FTP Ethics Courses", not Healthcare Practises';
    } else {
        if (preg_match('/Healthcare Practise(?!s)/', $html)) $e[] = 'brand name missing the "s" (Healthcare Practises)';
    }

    // --- focus keyword 6-7 times in the body text
    $kw = (string)($a['focus'] ?? '');
    if ($kw !== '') {
        $n = preg_match_all('/' . preg_quote($kw, '/') . '/i', $txt);
        if ($n < 6 || $n > 7) $e[] = "focus keyword \"$kw\" used {$n}x (needs 6-7)";
    }

    // --- meta limits
    if (mb_strlen((string)$a['rm_title']) > 60)  $e[] = 'meta title over 60 chars (' . mb_strlen($a['rm_title']) . ')';
    if (mb_strlen((string)$a['rm_desc'])  > 155) $e[] = 'meta description over 155 chars (' . mb_strlen($a['rm_desc']) . ')';

    // --- links must stay on this country's domain
    if (preg_match_all('#https?://([a-z0-9.\-]*(?:healthcarepractises?\.com|ftpethicscourses\.co\.uk))#i', $html, $m)) {
        foreach (array_unique($m[1]) as $host) {
            if (strtolower($host) !== $DOM[$c]) $e[] = "link to wrong site: $host (expected {$DOM[$c]})";
        }
    }

    // --- course cards
    $cards = preg_match_all('#class="hpg-pc"#', $html) + preg_match_all('#<div class="hpg-sc[^"]*">#', $html);
    if (preg_match_all('#hpg-sc[\s"]#', $html) < 1) $e[] = 'shop block (hpg-sc) missing';
    $buy = preg_match_all('#class="hpg-t"#', $html);
    if ($buy < 3 || $buy > 5) $e[] = "course cards: $buy (needs 3-4, +1 sidebar)";

    // --- schema: all three, valid JSON
    $need = ['Article' => 0, 'FAQPage' => 0, 'BreadcrumbList' => 0];
    if (preg_match_all('#<script type="application/ld\+json">(.*?)</script>#s', $html, $s)) {
        foreach ($s[1] as $json) {
            $d = json_decode(trim($json), true);
            if ($d === null) { $e[] = 'invalid JSON-LD block'; continue; }
            $t = $d['@type'] ?? '';
            if (isset($need[$t])) $need[$t]++;
        }
    }
    foreach ($need as $t => $n) if ($n < 1) $e[] = "schema missing: $t";

    // --- comma splice: ", and/but/so/yet " joining two independent clauses (best effort)
    $sp = [];
    foreach (preg_split('/(?<=[.!?])\s+/', $txt) as $sent) {
        // a sentence carrying 2+ commas before the conjunction is almost always
        // a serial list, not a splice
        if (!preg_match('/(.*?),\s+(and|but|so|yet|for|nor|or)\s+(I|you|we|they|he|she|it|this|there)\s+\w+/i', $sent, $m)) continue;
        if (substr_count($m[1], ',') >= 1) continue;
        $sp[] = trim(mb_substr($sent, 0, 90));
    }
    foreach ($sp as $s1) $w[] = "possible comma splice: \"$s1...\"";

    return ['errors' => $e, 'warnings' => $w];
}
