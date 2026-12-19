<?php
/**
 * hpg-audit.php — pre-publish SEO / AEO / GEO audit.
 *
 * Runs AFTER hpg_qa() and checks what that gate does not: whether the article
 * is actually findable (SEO), answerable (AEO) and citable (GEO/LLM).
 *
 * Errors block publishing. Warnings must be fixed or justified in the run report.
 *
 * usage (via audit1.php): php audit1.php <article>.html <meta>.json
 */

/**
 * Does this text target the query? Not "does the exact string appear".
 *
 * "nurse practitioner in Ontario" targets "nurse practitioner ontario", and
 * "SSSC Code of Practice" targets "sssc codes of practice". Demanding the exact
 * string forces bad prose for no ranking benefit, so compare normalised token
 * sequences instead: connectors dropped, plurals folded, up to one intervening
 * word allowed between consecutive keyword tokens.
 */
function hpg_kw_tokens($str) {
    $stop = ['of','in','the','for','a','an','and','to','at','on','your','you','with','is','are'];
    $str = mb_strtolower(html_entity_decode((string)$str, ENT_QUOTES, 'UTF-8'));
    $raw = preg_split('/[^a-z0-9]+/u', $str, -1, PREG_SPLIT_NO_EMPTY);
    $out = [];
    foreach ($raw as $t) {
        if (in_array($t, $stop, true)) continue;
        // strip a trailing "s" only: stripping "es" turns "codes" into "cod" while
        // "code" stays "code", and the two then never match. Applied to both sides,
        // plain "s" is consistent even where it is not linguistically right.
        $t = preg_replace('/(?<=[a-z]{3})s$/', '', $t);           // codes -> code
        $out[] = $t;
    }
    return $out;
}

function hpg_kw_present($haystack, $kw) {
    $k = hpg_kw_tokens($kw);
    if (!$k) return true;
    $h = hpg_kw_tokens($haystack);
    $n = count($h); $m = count($k);
    for ($i = 0; $i + $m <= $n + $m; $i++) {
        if (($h[$i] ?? null) !== $k[0]) continue;
        $pos = $i; $ok = true;
        for ($j = 1; $j < $m; $j++) {
            $found = false;
            for ($gap = 1; $gap <= 2; $gap++) {       // allow one intervening word
                if (($h[$pos + $gap] ?? null) === $k[$j]) { $pos += $gap; $found = true; break; }
            }
            if (!$found) { $ok = false; break; }
        }
        if ($ok) return true;
    }
    return false;
}

function hpg_audit(array $a) {
    $e = []; $w = [];
    $html = (string)($a['html'] ?? '');
    $kw   = mb_strtolower(trim((string)($a['focus'] ?? '')));
    $slug = (string)($a['slug'] ?? '');
    $title = (string)($a['rm_title'] ?? '');
    $desc  = (string)($a['rm_desc'] ?? '');

    // ---- strip JSON-LD and tags so "visible text" means visible text ----
    $vis = preg_replace('#<script\b[^>]*>.*?</script>#is', ' ', $html);
    $vis = preg_replace('#<(style|noscript)\b[^>]*>.*?</\1>#is', ' ', $vis);
    // close every block with a full stop, or strip_tags glues separate blocks into
    // one giant pseudo-sentence and every length measurement below becomes nonsense
    $vis = preg_replace('#</(p|h[1-6]|li|td|th|div|section|aside|figcaption|blockquote|dt|dd)>#i', '. ', $vis);
    $vis = preg_replace('#<br\s*/?>#i', '. ', $vis);
    // and separate EVERY remaining tag boundary, or an inline close followed by a
    // heading glues two text runs into one word ("GPhC" + "GPhC Revalidation" ->
    // "gphcgphc"), which destroys the very token the keyword checks look for
    $vis = str_replace('<', ' <', $vis);
    $text = trim(preg_replace('/\s+/u', ' ', html_entity_decode(strip_tags($vis), ENT_QUOTES, 'UTF-8')));
    $text = preg_replace('/\s*\.\s*(\.\s*)+/', '. ', $text);
    $lower = mb_strtolower($text);

    $h1 = ''; if (preg_match('#<h1[^>]*>(.*?)</h1>#is', $html, $m)) $h1 = trim(strip_tags($m[1]));

    // =====================================================================
    // SEO — can a search engine match this page to the query?
    // =====================================================================
    if ($kw !== '') {
        if (!hpg_kw_present($title, $kw))
            $e[] = "SEO: focus keyword not in meta title";
        if (!hpg_kw_present($desc, $kw))
            $e[] = "SEO: focus keyword not in meta description";
        if (!hpg_kw_present($h1, $kw))
            $w[] = "SEO: focus keyword not in <h1> (acceptable only if the H1 reads better without it)";

        // slug: allow the keyword's distinctive words rather than the exact phrase
        $kwords = array_values(array_filter(preg_split('/\s+/', $kw), function ($x) {
            return mb_strlen($x) > 2 && !in_array($x, ['the','and','for','you','your','with','what','does','which','a','an','of','to','in','on','at']);
        }));
        $hit = 0; foreach ($kwords as $kwd) if (strpos($slug, $kwd) !== false) $hit++;
        if ($kwords && $hit < max(1, (int)floor(count($kwords) / 2)))
            $e[] = "SEO: slug \"$slug\" does not carry the focus keyword";

        // first 100 words
        $first = implode(' ', array_slice(preg_split('/\s+/', $lower), 0, 100));
        if (!hpg_kw_present($first, $kw))
            $e[] = "SEO: focus keyword not in the first 100 words";
    }

    $tl = mb_strlen($title);
    if ($tl > 0 && $tl < 30) $w[] = "SEO: meta title only {$tl} chars — room for more of the query";
    $dl = mb_strlen($desc);
    if ($dl > 0 && $dl < 120) $w[] = "SEO: meta description only {$dl} chars (aim 120-155)";
    if (mb_strlen($h1) > 70) $w[] = "SEO: <h1> is " . mb_strlen($h1) . " chars — long for a headline";
    if (mb_strlen($slug) > 60) $w[] = "SEO: slug is " . mb_strlen($slug) . " chars — shorten it";
    if (preg_match('/[^a-z0-9\-\/]/', $slug)) $e[] = "SEO: slug must be lowercase letters, digits and hyphens only";

    // heading hierarchy
    preg_match_all('#<h([1-4])\b#i', $html, $hm);
    $levels = array_map('intval', $hm[1]);
    $seenH2 = false; $prev = 1;
    foreach ($levels as $lv) {
        if ($lv === 2) $seenH2 = true;
        if ($lv === 3 && !$seenH2) { $e[] = "SEO: an <h3> appears before any <h2>"; break; }
        if ($lv - $prev > 1) { $w[] = "SEO: heading level jumps from h{$prev} to h{$lv}"; }
        $prev = $lv;
    }
    $h2n = count(array_keys($levels, 2));
    if ($h2n < 6) $w[] = "SEO: only {$h2n} <h2> sections — thin for a 2,000-word page";

    // images need alt text
    preg_match_all('#<img\b[^>]*>#i', $html, $im);
    foreach ($im[0] as $tag) {
        if (!preg_match('#\balt\s*=\s*"[^"]{3,}"#i', $tag))
            $e[] = "SEO: an <img> has a missing or empty alt attribute";
    }

    // internal links + anchor quality
    $nInt = preg_match_all('#<a\b[^>]*href="(?:https?://[^"/]*)?/[^"]*"#i', $html);
    if ($nInt < 5) $w[] = "SEO: only {$nInt} internal links — aim for 5 or more";
    if (preg_match('#>\s*(click here|read more|here|this link)\s*<#i', $html))
        $w[] = "SEO: generic anchor text (\"click here\" / \"read more\") — describe the destination";

    // =====================================================================
    // AEO — can an answer engine lift a direct answer out of this page?
    // =====================================================================
    if (!preg_match('#class="hpg-lede"#', $html)) $e[] = "AEO: no lede — nothing to lift as the direct answer";
    if (!preg_match('#class="hpg-brief"#', $html)) $e[] = "AEO: no brief block — the up-front summary is what gets quoted";

    if (preg_match('#class="hpg-lede"[^>]*>(.*?)</#is', $html, $lm)) {
        $lw = str_word_count(strip_tags($lm[1]));
        if ($lw < 20 || $lw > 70) $w[] = "AEO: lede is {$lw} words (aim 25-60 so it can be quoted whole)";
    }

    // question-shaped H2s are the single biggest AEO lever
    preg_match_all('#<h2[^>]*>(.*?)</h2>#is', $html, $h2m);
    $qs = 0; $tot = 0; $nonq = [];
    foreach ($h2m[1] as $h) {
        $t = trim(strip_tags($h));
        if ($t === '') continue;
        $tot++;
        if (preg_match('/\?\s*$/u', $t) ||
            preg_match('/^(what|why|how|when|which|who|where|can|do|does|is|are|should|will|must)\b/i', $t)) $qs++;
        else $nonq[] = $t;
    }
    if ($tot > 0) {
        $pct = (int)round($qs * 100 / $tot);
        if ($pct < 60) {
            $e[] = "AEO: only {$pct}% of H2s are question-shaped (need 60%+). Not questions: \"" .
                   implode('", "', array_slice($nonq, 0, 4)) . '"';
        }
    }

    // FAQ: visible pairs and schema must agree
    $faqVis = preg_match_all('#class="hpg-ans"#', $html);
    if ($faqVis < 4) $e[] = "AEO: only {$faqVis} FAQ answers — need at least 4";

    $faqSchema = 0;
    if (preg_match_all('#<script[^>]*application/ld\+json[^>]*>(.*?)</script>#is', $html, $sm)) {
        foreach ($sm[1] as $blk) {
            $d = json_decode(trim($blk), true);
            if (!$d) continue;
            $items = isset($d['@graph']) ? $d['@graph'] : [$d];
            foreach ($items as $it) {
                if (($it['@type'] ?? '') === 'FAQPage' && !empty($it['mainEntity']))
                    $faqSchema += count($it['mainEntity']);
            }
        }
    }
    if ($faqVis > 0 && $faqSchema !== $faqVis)
        $e[] = "AEO: FAQ mismatch — {$faqVis} visible answers but {$faqSchema} in FAQPage schema";

    // extractable paragraph length
    // body prose only: FAQ answers, card blurbs and the shop block are not house-rule paragraphs
    $body = $html;
    // Chrome, not body prose. The house rules on bold LSI keywords and paragraph
    // length are about the prose under H2/H3 headings; bolding inside the lede,
    // the comparison cells, the sidebar or the closing summary just adds noise.
    foreach (['hpg-faq', 'hpg-shop', 'hpg-sc', 'hpg-pc', 'hpg-src', 'hpg-edt', 'hpg-rev', 'hpg-ask',
              'hpg-hero', 'hpg-toc', 'hpg-lede', 'hpg-cmp', 'hpg-sidecta', 'hpg-si', 'hpg-endband',
              'hpg-mcta', 'hpg-cl', 'hpg-stats', 'hpg-dis'] as $cls) {
        $body = preg_replace('#<(section|div|aside)[^>]*class="[^"]*' . $cls . '[^"]*".*?</\1>#is', ' ', $body);
    }
    preg_match_all('#<p[^>]*>(.*?)</p>#is', $body, $pm);
    $longP = 0; $noBold = 0; $pCount = 0;
    foreach ($pm[1] as $p) {
        $pt = trim(strip_tags($p));
        if ($pt === '') continue;
        $pw = str_word_count($pt);
        if ($pw < 12) continue;          // labels and captions
        $pCount++;
        if ($pw > 90) $longP++;
        if (strpos($p, '<strong>') === false) $noBold++;
    }
    if ($longP) $w[] = "AEO: {$longP} paragraph(s) over 90 words — split them so they can be quoted";
    if ($noBold) $w[] = "STYLE: {$noBold} of {$pCount} paragraphs carry no bold LSI keyword (house rule: 2-3 each)";

    if (!preg_match('#<(ul|ol|table)\b#i', $html))
        $w[] = "AEO: no list or table — scannable structure helps extraction";

    // =====================================================================
    // GEO / LLM — would a model cite this page, and can it check the claims?
    // =====================================================================
    if (!preg_match('#class="hpg-src"#', $html)) {
        $e[] = "GEO: no sources block — an uncitable page does not get cited";
    } else {
        preg_match_all('#<a\b[^>]*href="(https?://[^"]+)"#i', $html, $am);
        $ext = [];
        foreach ($am[1] as $u) {
            $host = strtolower(parse_url($u, PHP_URL_HOST) ?: '');
            if ($host && strpos($host, 'healthcarepractises.com') === false
                      && strpos($host, 'ftpethicscourses.co.uk') === false) $ext[$host] = true;
        }
        $ext = array_keys($ext);
        $extUrls = [];
        foreach ($am[1] as $u) {
            $host = strtolower(parse_url($u, PHP_URL_HOST) ?: '');
            if ($host && strpos($host, 'healthcarepractises.com') === false
                      && strpos($host, 'ftpethicscourses.co.uk') === false) $extUrls[$u] = true;
        }
        if (count($extUrls) < 3)
            $e[] = "GEO: only " . count($extUrls) . " external source link(s) — cite at least 3 specific pages";

        // primary = regulator / government / statute
        $primary = '/(\.gov(\.[a-z]{2})?$|\.gov\.uk$|\.ie$|\.ca$|legislation\.gov\.uk|irishstatutebook|canlii|ontario\.ca|gmc-uk|nmc\.org\.uk|hcpc-uk|pharmacyregulation|gdc-uk|optical\.org|osteopathy|gcc-uk|nisccni|socialworkengland|sssc\.uk\.com|coru\.ie|nmbi\.ie|thepsi\.ie|phecc\.ie|cpso\.on\.ca|cno\.org|bccnm\.ca|cpsbc\.ca|oipc|priv\.gc\.ca|ico\.org\.uk|dataprotection\.ie)/i';
        $anyPrimary = false;
        foreach ($ext as $host) if (preg_match($primary, $host)) { $anyPrimary = true; break; }
        if (!$anyPrimary)
            $e[] = "GEO: no primary source cited (regulator, statute or government page) — only: " . implode(', ', $ext);
        foreach ($ext as $host) {
            if (!preg_match($primary, $host))
                $w[] = "GEO: source \"{$host}\" is not a primary source — keep it only if nothing official covers the point";
        }

        if (preg_match('#class="hpg-src"[^>]*>(.*?)</(section|div|aside)>#is', $html, $sb)) {
            if (preg_match('#href="(?!https://)#i', $sb[1]))
                $e[] = "GEO: a source link is not absolute https";
        }
    }

    if (!preg_match('#class="hpg-edt"#', $html)) $e[] = "GEO: no editorial block — no accountability signal";
    if (!preg_match('#class="hpg-rev"#', $html)) $w[] = "GEO: no 'checked against' block — weakens verifiability";
    if (!preg_match('/\b(19|20)\d{2}\b/', $text)) $w[] = "GEO: no year anywhere in the text — undated claims age badly";

    // Article schema completeness
    $art = null;
    if (preg_match_all('#<script[^>]*application/ld\+json[^>]*>(.*?)</script>#is', $html, $sm2)) {
        foreach ($sm2[1] as $blk) {
            $d = json_decode(trim($blk), true);
            if (!$d) continue;
            foreach ((isset($d['@graph']) ? $d['@graph'] : [$d]) as $it) {
                if (in_array(($it['@type'] ?? ''), ['Article', 'BlogPosting', 'NewsArticle'], true)) $art = $it;
            }
        }
    }
    if ($art) {
        foreach (['headline', 'datePublished', 'author', 'publisher'] as $k)
            if (empty($art[$k])) $e[] = "GEO: Article schema missing \"$k\"";
        if (!empty($art['headline']) && mb_strlen($art['headline']) > 110)
            $e[] = "GEO: Article headline over 110 chars (" . mb_strlen($art['headline']) . ")";
        if (empty($art['dateModified'])) $w[] = "GEO: Article schema has no dateModified";
    }

    // specificity — numbers and dates are what gets quoted
    $nums = preg_match_all('/\b\d[\d,\.]*\b/', $text);
    if ($nums < 8) $w[] = "GEO: only {$nums} numbers in the text — specific figures are what models cite";

    // =====================================================================
    // House style
    // =====================================================================
    $bodyText = preg_replace('#<(script|svg|nav)\b[^>]*>.*?</\1>#is', ' ', $body);
    $bodyText = preg_replace('#</(p|h[1-6]|li|td|th|div|section)>#i', '. ', $bodyText);
    $bodyText = str_replace('<', ' <', $bodyText);
    $bodyText = trim(preg_replace('/\s+/u', ' ', html_entity_decode(strip_tags($bodyText), ENT_QUOTES, 'UTF-8')));
    if (preg_match('/\b(in this (article|guide|post)|this (article|guide|post) will|we will (explore|look at|cover)|let us look)\b/i', $bodyText))
        $e[] = "STYLE: self-reference phrase present (\"in this article\" and similar are banned)";

    $sents = preg_split('/(?<=[.!?])\s+/u', $text, -1, PREG_SPLIT_NO_EMPTY);
    $long = 0; $n = 0;
    foreach ($sents as $s) { $c = str_word_count($s); if ($c < 3) continue; $n++; if ($c > 20) $long++; }
    if ($n > 0 && $long * 100 / $n > 40)
        $w[] = "STYLE: " . (int)round($long * 100 / $n) . "% of sentences are over 20 words — vary the length more";

    return ['errors' => $e, 'warnings' => $w];
}
