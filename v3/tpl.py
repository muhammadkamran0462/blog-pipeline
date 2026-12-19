# -*- coding: utf-8 -*-
import json, html as _h
from css import css
import fig

def e(s): return _h.escape(str(s), quote=False)

def render(A):
    C=A["country"]; H=A["home"]; o=[]; a=o.append
    a(css(C)); a('<div class="hpg">')
    p=A["primary"]
    # ---------- HERO ----------
    a('<header class="hpg-hero"><div class="hpg-hwrap"><div>')
    a('<span class="hpg-kick">%s</span>'%e(A["kicker"]))
    a('<h1>%s</h1>'%e(A["h1"]))
    a('<p class="hpg-lede">%s</p>'%A["lede"])
    if A.get("cmp"):
        a('<div class="hpg-cmp">')
        for lab,txt in A["cmp"]:
            a('<div><span class="hpg-cl">%s</span><p>%s</p></div>'%(e(lab),e(txt)))
        a('</div>')
    a('<div class="hpg-hbuy"><p><a href="%s%s"><strong>%s</strong></a> %s</p>'
      '<a class="hpg-btn" href="%s%s">%s</a></div>'%(H,p["u"],e(p["n"]),p["hero"],H,p["u"],e(p["cta"])))
    a('</div><aside class="hpg-rev"><div class="hpg-rh"><span class="hpg-tick">&#10003;</span>%s</div><ul>'%e(A["rev_t"]))
    for r in A["rev"]: a('<li>%s</li>'%e(r))
    a('</ul></aside></div></header>')
    # ---------- STATS ----------
    a('<div class="hpg-stats"><div class="hpg-sw">')
    for n,t in A["stats"]: a('<div class="hpg-st"><span class="hpg-n">%s</span><p>%s</p></div>'%(e(n),e(t)))
    a('</div></div>')
    # ---------- MAIN ----------
    a('<div class="hpg-main"><nav class="hpg-toc"><div class="hpg-tl">IN THIS GUIDE</div><ol>')
    for i,s in enumerate(A["sections"],1):
        a('<li><a href="#c%d">%s</a></li>'%(i,e(s["toc"])))
    a('<li><a href="#faq">%s</a></li>'%e(A["faq_toc"]))
    a('</ol>')
    a('<div class="hpg-sidecta"><span class="hpg-lab">START HERE</span><b>%s</b><p>%s</p><a href="%s%s">%s</a></div>'
      %(e(p["n"]),e(A["side_blurb"]),H,p["u"],e(p["cta"])))
    a('<div class="hpg-ask"><b>%s</b><p>%s</p><a href="%s%s">%s</a></div></nav>'
      %(e(A["ask"][0]),e(A["ask"][1]),H,A["ask"][2],e(A["ask"][3])))
    a('<div class="hpg-art">')
    a('<div class="hpg-brief"><span class="hpg-bl">IN BRIEF</span>%s</div>'%A["brief"])
    a('<div class="hpg-mcta"><span class="hpg-lab">START HERE</span><b>%s</b><p>%s</p><a href="%s%s">%s</a></div>'
      %(e(p["n"]),e(A["side_blurb"]),H,p["u"],e(p["cta"])))
    def shop():
        o=['<section class="hpg-shop"><h3>%s</h3><p class="hpg-si">%s</p>'%(e(A["shop_h"]),e(A["shop_i"]))]
        o.append('<div class="hpg-pc"><a class="hpg-t" href="%s%s">%s</a><p>%s</p><a class="hpg-btn" href="%s%s">%s</a></div>'
          %(H,p["u"],e(p["n"]),p["d"],H,p["u"],e(p["cta"])))
        cs=A["cards"]
        o.append('<div class="hpg-sc%s">'%(" hpg-n3" if len(cs)==3 else ""))
        for c in cs:
            o.append('<div><a class="hpg-t" href="%s%s">%s</a><p>%s</p><a class="hpg-btn2" href="%s%s">%s</a></div>'
              %(H,c["u"],e(c["n"]),c["d"],H,c["u"],e(c["cta"])))
        o.append('</div><p class="hpg-dis">%s</p></section>'%A["shop_dis"])
        return "".join(o)
    at = A.get("shop_after",4)
    fat = A.get("fig_after",2)          # visual summary closes this chapter
    for i,s in enumerate(A["sections"],1):
        extra = figure(A) if (i==fat and A.get("fig_title")) else ""
        a('<section id="c%d"><span class="hpg-ch">CHAPTER %02d</span><h2>%s</h2>%s%s</section>'%(i,i,e(s["h2"]),s["body"],extra))
        if i==at: a(shop())
    # ---------- FAQ ----------
    a('<section class="hpg-faq" id="faq"><h2>%s</h2>'%e(A["faq_h"]))
    for q,ans in A["faq"]:
        a('<details><summary>%s</summary><div class="hpg-ans">%s</div></details>'%(e(q),ans))
    a('</section>')
    # ---------- CLOSE ----------
    a('<section><span class="hpg-ch">LAST THING</span><h2>%s</h2>%s</section>'%(e(A["close_h"]),A["close"]))
    a('<div class="hpg-endband"><div><b>%s</b><p>%s</p></div><a href="%s%s">%s</a></div>'
      %(e(A["band_h"]),e(A["band_p"]),H,p["u"],e(p["cta"])))
    a('<div class="hpg-edt"><span class="hpg-tick">&#10003;</span><div><b>%s</b><p>%s</p></div></div>'%(e(A["edt_t"]),A["edt"]))
    a('<details class="hpg-src"><summary>Official sources (%d)</summary><ol>'%len(A["src"]))
    for t,u in A["src"]: a('<li><a href="%s" rel="nofollow noopener" target="_blank">%s</a></li>'%(u,e(t)))
    a('</ol></details>')
    a('</div></div></div>')
    # ---------- JSON-LD ----------
    art={"@context":"https://schema.org","@type":"Article","headline":A["h1"],
      "description":A["meta_desc"],"inLanguage":A["lang"],
      "datePublished":A["pub"],"dateModified":A["pub"],
      "author":{"@type":"Organization","name":A["org"],"url":H},
      "publisher":{"@type":"Organization","name":A["org"],"url":H},
      "mainEntityOfPage":{"@type":"WebPage","@id":H+A["slug"]},
      "about":[{"@type":"Thing","name":t} for t in A["about"]],
      "articleSection":A["cat"]}
    faq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":_h.unescape(
        __import__("re").sub(r"<[^>]+>","",ans))}} for q,ans in A["faq"]]}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":i+1,"name":n,"item":H+u} for i,(n,u) in enumerate(A["crumbs"])]}
    for d in (art,faq,bc):
        a('<script type="application/ld+json">%s</script>'%json.dumps(d,ensure_ascii=False,separators=(",",":")))
    a('</div>')
    return "".join(o)

def figure(A):
    return ('<figure>%s<figcaption>%s</figcaption></figure>'
            %(fig.card(A["country"],A["site"],A["site_tag"],A["pill"],A["flag"],
                       A["fig_title"],A["fig_sub"],A["fig_checks"],A["fig_stat"],A["fig_statlab"]),
              e(A["fig_cap"])))
