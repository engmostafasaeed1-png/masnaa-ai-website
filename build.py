"""Build the Masnaa AI static website.

    python build.py            -> writes dist/ (index.html = English, ar/index.html = Arabic)

Text lives in src/content.py; styles and script in assets/. No tracking, no external requests.
Needs Python 3.10+, Pillow (logos to WebP) and fontTools + brotli (font subsets to WOFF2).
"""
from __future__ import annotations

import html
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from content import AR, CONTACT_EMAIL, EN, INDEXABLE, PHONES, SITE_URL, WA_LABELS, WA_TEXT  # noqa: E402
import legal  # noqa: E402

DIST = ROOT / "dist"
ASSETS = ROOT / "assets"

e = html.escape

# Simple line icons (24x24, stroke = currentColor).
ICONS = {
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
    "gauge": '<path d="M4 16a8 8 0 1 1 16 0"/><path d="M12 16l4-5"/><circle cx="12" cy="16" r="1.4"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4M8 14h3"/>',
    "wrench": '<path d="M14.5 5.5a4 4 0 0 0 4.9 4.9L11 18.8a2 2 0 0 1-2.8-2.8l8.4-8.4"/><path d="M14.5 5.5 17 3l1 3 3 1-2.5 2.5"/>',
    "truck": '<path d="M3 6h11v10H3zM14 10h4l3 3v3h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "box": '<path d="M12 3 4 7v10l8 4 8-4V7z"/><path d="M4 7l8 4 8-4M12 11v10"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4"/>',
    "search": '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.5-4.5"/>',
    "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
    "chart": '<path d="M4 20h16M7 16v-4M12 16V7M17 16v-7"/>',
    "target": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "check": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "user-x": '<circle cx="9" cy="8" r="3.5"/><path d="M3 20a6 6 0 0 1 12 0M16 8l5 5M21 8l-5 5"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "list": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6z"/><path d="M9 12h6"/>',
    "server": '<rect x="4" y="4" width="16" height="7" rx="1.5"/><rect x="4" y="13" width="16" height="7" rx="1.5"/><path d="M8 7.5h.01M8 16.5h.01"/>',
    "cpu": '<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    "moon": '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}


def wa_icon(cls: str = "ico wa-ico") -> str:
    """WhatsApp mark (filled), used only to link to WhatsApp chats."""
    return (f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<path fill="currentColor" d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2 22l5.17-1.5A9.93 9.93 0 1 0 12.04 2zm0 18.13a8.2 8.2 0 0 1-4.2-1.15'
            'l-.3-.18-3.07.89.9-2.99-.2-.31a8.22 8.22 0 1 1 6.87 3.74zm4.5-6.15c-.25-.12-1.46-.72-1.69-.8-.23-.08-.39-.12-.55.12-.16.25-.63.8'
            '-.78.96-.14.17-.29.19-.53.06-.25-.12-1.04-.38-1.98-1.22-.73-.65-1.23-1.46-1.37-1.7-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.12'
            '-.15.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.31c-.22.25-.86.84'
            '-.86 2.05s.88 2.38 1 2.54c.12.17 1.73 2.64 4.2 3.7.59.25 1.04.4 1.4.52.59.19 1.12.16 1.55.1.47-.07 1.46-.6 1.66-1.17.21-.58.21'
            '-1.07.14-1.17-.06-.1-.22-.17-.47-.29z"/></svg>')


def wa_href(lang: str, number: str) -> str:
    return f"https://wa.me/{number}?text={quote(WA_TEXT[lang])}"


def wa_links(lang: str, cls: str) -> str:
    """One link per number: country name + number, opening WhatsApp with a ready greeting."""
    out = []
    for code, en_name, ar_name, shown, number in PHONES:
        name = ar_name if lang == "ar" else en_name
        out.append(f'<a class="{cls}" href="{wa_href(lang, number)}" target="_blank" rel="noopener" '
                   f'aria-label="{e(WA_LABELS[lang]["chat"])}: {e(name)} {e(shown)}">{wa_icon()}'
                   f'<span class="wa-txt"><span class="wa-name">{e(name)}</span> <bdi dir="ltr" class="wa-num">{e(shown)}</bdi></span></a>')
    return "".join(out)


def wa_float(lang: str) -> str:
    """Floating WhatsApp button (every page): opens a small choice of the two numbers. Works without JS (<details>)."""
    lab = WA_LABELS[lang]
    return (f'<details class="wa-float"><summary aria-label="{e(lab["choose"])}" title="{e(lab["choose"])}">{wa_icon("wa-big")}</summary>'
            f'<div class="wa-menu" role="group" aria-label="{e(lab["choose"])}"><p>{e(lab["choose"])}</p>{wa_links(lang, "wa-item")}</div></details>')


def icon(name: str, cls: str = "ico") -> str:
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


def logo(p: str, variant: str, cls: str, alt: str, eager: bool = False) -> str:
    """Light and on-dark logo; CSS shows the one that matches the theme."""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    w, h = (404, 120) if variant == "compact" else (404, 120)
    name = "masnaa-logo-compact" if variant == "compact" else "masnaa-logo"
    return (f'<span class="{cls}">'
            f'<img class="on-light" src="{p}assets/brand/{name}.webp" width="{w}" height="{h}" alt="{e(alt)}" {load} decoding="async">'
            f'<img class="on-dark" src="{p}assets/brand/{name}-on-dark.webp" width="{w}" height="{h}" alt="" {load} decoding="async">'
            f'</span>')


def pic(p: str, name: str, alt: str, cls: str = "", sizes: str = "100vw", eager: bool = False) -> str:
    """Responsive WebP picture (800 and 1600 px wide versions made by build_images)."""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    w, h = IMG_SIZES.get(name, (1600, 900))
    return (f'<img class="{cls}" src="{p}assets/img/{name}-1600.webp" '
            f'srcset="{p}assets/img/{name}-800.webp 800w, {p}assets/img/{name}-1600.webp 1600w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}" {load} decoding="async">')


IMG_SIZES: dict[str, tuple[int, int]] = {}  # filled by build_images
ASSET_VER = "0"  # short hash of site.css + site.js, set in main(): browsers fetch the new files after every change


def social_meta(self_path: str) -> str:
    """Share preview (LinkedIn, WhatsApp, X): absolute URLs, so only when SITE_URL is set."""
    if not SITE_URL:
        return ""
    base = SITE_URL.rstrip("/")
    return (f'<meta property="og:url" content="{base}{self_path}">'
            f'<meta property="og:image" content="{base}/assets/brand/og-image.jpg">'
            f'<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="Masnaa AI | مصنع AI — Ask your factory.">'
            f'<meta name="twitter:card" content="summary_large_image">')


def org_jsonld(c: dict) -> str:
    """Company details for search engines (schema.org): only facts the owner gave (name, operator, e-mail, Egypt)."""
    if not SITE_URL:
        return ""
    import json
    base = SITE_URL.rstrip("/")
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": f"{base}/#org", "name": "Masnaa AI", "alternateName": "مصنع AI", "url": f"{base}/",
             "logo": f"{base}/assets/brand/masnaa-logo.webp", "email": legal.EMAIL,
             "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": "+" + ph[4],
                               "areaServed": ph[0].upper(), "availableLanguage": ["en", "ar"]} for ph in PHONES],
             "address": {"@type": "PostalAddress", "addressCountry": "EG"},
             "parentOrganization": {"@type": "Organization", "name": "Qurtuba Talks"}},
            {"@type": "WebSite", "@id": f"{base}/#website", "url": f"{base}/", "name": "Masnaa AI | مصنع AI",
             "inLanguage": ["en", "ar"], "publisher": {"@id": f"{base}/#org"}},
            {"@type": "SoftwareApplication", "name": "Masnaa AI", "applicationCategory": "BusinessApplication",
             "operatingSystem": "Web", "description": c["meta"]["description"], "publisher": {"@id": f"{base}/#org"}},
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def not_found_page() -> str:
    """Bilingual 404 page for GitHub Pages (served for any missing path, so every link is absolute)."""
    en, ar = legal.LABELS["en"], legal.LABELS["ar"]
    main_html = f"""<section class="legal nf"><div class="wrap narrow nf-box">
  <p class="nf-code" aria-hidden="true">404</p>
  <h1>{e(en['nf_title'])}</h1><p class="lead">{e(en['nf_text'])}</p>
  <p><a class="btn btn-primary" href="/">{e(en['nf_home'])}</a></p>
  <div lang="ar" dir="rtl" class="nf-ar"><h2>{e(ar['nf_title'])}</h2><p class="lead">{e(ar['nf_text'])}</p>
    <p><a class="btn btn-ghost" href="/ar/">{e(ar['nf_home'])}</a></p></div>
</div></section>"""
    html = page(EN, "/", "/ar/", "/404.html", "/ar/", home="/", main_html=main_html, title=f"404 — {en['nf_title']} | Masnaa AI")
    return html.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')


def write_security_txt() -> None:
    """RFC 9116 security contact (/.well-known/security.txt)."""
    import datetime
    if not SITE_URL:
        return
    exp = (datetime.date.today() + datetime.timedelta(days=360)).isoformat() + "T00:00:00Z"
    wk = DIST / ".well-known"
    wk.mkdir(parents=True, exist_ok=True)
    (wk / "security.txt").write_text(
        f"Contact: mailto:{legal.EMAIL}\nExpires: {exp}\nPreferred-Languages: en, ar\n"
        f"Canonical: {SITE_URL.rstrip('/')}/.well-known/security.txt\n", encoding="utf-8")


def legal_root(c: dict) -> str:
    return "/ar/" if c["lang"] == "ar" else "/"


def legal_footer(c: dict) -> str:
    """Footer row: links to the legal pages, who operates the site, and the contact address."""
    lab = legal.LABELS[c["lang"]]
    links = "".join(f'<li><a href="{legal_root(c)}{s}/">{e(lab[s])}</a></li>' for s in legal.PAGES)
    return (f'<nav class="legal-links" aria-label="{e(lab["legal"])}"><ul>{links}</ul>'
            f'<p>{e(lab["operated"])} {e(lab["contact"])}: <a href="mailto:{legal.EMAIL}" dir="ltr">{legal.EMAIL}</a></p></nav>')


def legal_page(c: dict, slug: str) -> str:
    lang = c["lang"]
    doc, lab = legal.DOCS[slug][lang], legal.LABELS[lang]
    def para(x) -> str:
        if isinstance(x, dict):  # a list of links
            items = []
            for text, href in x["links"]:
                ext = ' rel="noopener" target="_blank"' if href.startswith("http") else ""
                items.append(f'<li><a href="{e(href)}"{ext}>{e(text)}</a></li>')
            return f'<ul class="legal-links-list">{"".join(items)}</ul>'
        return f"<p>{e(x)}</p>"
    secs = "".join(f'<section><h2>{e(h)}</h2>{"".join(para(x) for x in ps)}</section>' for h, ps in doc["sections"])
    toc = "".join(f'<li><a href="{legal_root(c)}{s}/"{" aria-current=\"page\"" if s == slug else ""}>{e(lab[s])}</a></li>'
                  for s in legal.PAGES)
    main_html = f"""<section class="legal"><div class="wrap legal-grid">
  <nav class="legal-toc" aria-label="{e(lab['info'])}"><p class="kicker">{e(lab['info'])}</p><ul>{toc}</ul>
    <a class="legal-back" href="{legal_root(c)}">{e(lab['back'])}</a></nav>
  <article class="legal-doc">
    <h1>{e(doc['title'])}</h1>
    <p class="legal-meta">{e(legal.UPDATED[lang])} · {e(legal.OPERATOR[lang])}</p>
    <p class="lead">{e(doc['intro'])}</p>
    {secs}
  </article>
</div></section>"""
    other = "/" if lang == "ar" else "/ar/"
    self_path = f"{legal_root(c)}{slug}/"
    return page(c, "../../" if lang == "ar" else "../", f"{other}{slug}/", self_path, f"{other}{slug}/",
                home=legal_root(c), main_html=main_html, title=f"{doc['title']} | {'مصنع AI' if lang == 'ar' else 'Masnaa AI'}",
                alt_paths=(f"/{slug}/", f"/ar/{slug}/"))


def mail_href(c: dict) -> str:
    if not CONTACT_EMAIL:
        return ""
    return f"mailto:{CONTACT_EMAIL}?subject={quote(c['pilot']['mail_subject'])}"


def section_head(kicker: str, title: str, lead: str = "", hid: str = "") -> str:
    out = f'<p class="kicker">{e(kicker)}</p><h2 id="{hid}">{e(title)}</h2>'
    if lead:
        out += f'<p class="lead">{e(lead)}</p>'
    return f'<header class="sec-head">{out}</header>'


def page(c: dict, p: str, other_href: str, self_path: str, other_path: str,
         home: str = "", main_html: str | None = None, title: str | None = None, alt_paths: tuple[str, str] | None = None) -> str:
    """One page. Home pages: home="" (in-page anchors). Legal pages: home="/" or "/ar/", main_html = the article."""
    n, h, m = c["nav"], c["hero"], c["mock"]
    rtl = c["dir"] == "rtl"
    alt = "Masnaa AI | مصنع AI"
    mh = mail_href(c)

    def cta(label: str, cls: str = "btn btn-primary") -> str:
        if mh:
            return f'<a class="{cls}" href="{e(mh)}">{icon("mail")}<span>{e(label)}</span></a>'
        return f'<a class="{cls}" href="{home}#pilot">{e(label)}</a>'

    # ---- head ----
    canonical = ""
    if SITE_URL:
        base = SITE_URL.rstrip("/")
        en_p, ar_p = alt_paths or ("/", "/ar/")
        canonical = (f'<link rel="canonical" href="{base}{self_path}">'
                     f'<link rel="alternate" hreflang="en" href="{base}{en_p}">'
                     f'<link rel="alternate" hreflang="ar" href="{base}{ar_p}">'
                     f'<link rel="alternate" hreflang="x-default" href="{base}{en_p}">')
    head = f"""<!doctype html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title or c['meta']['title'])}</title>
<meta name="description" content="{e(c['meta']['description'])}">
<meta name="robots" content="{'index, follow' if INDEXABLE else 'noindex, nofollow'}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f5f8fc" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#060e1c" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{e(c['meta']['title'])}">
<meta property="og:description" content="{e(c['meta']['description'])}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'ar_EG' if rtl else 'en_US'}">
<meta property="og:site_name" content="Masnaa AI | مصنع AI">
{social_meta(self_path)}
{canonical}
{org_jsonld(c) if main_html is None else ''}
<link rel="icon" type="image/png" sizes="64x64" href="{p}assets/brand/favicon.png">
<link rel="preload" href="{p}assets/fonts/{'plex-arabic-400' if rtl else 'readex'}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css?v={ASSET_VER}">
<script>(function(){{try{{var t=localStorage.getItem('masnaa-theme');}}catch(_){{}}if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t;}})();</script>
<script src="{p}assets/site.js?v={ASSET_VER}" defer></script>
</head>"""

    # ---- header ----
    n = {**n, "tour": c["tour"]["kicker"]}
    links = [("how", "#how"), ("pred", "#predictions"), ("tour", "#tour"), ("features", "#features"),
             ("security", "#security"), ("faq", "#faq")]
    nav_items = "".join(f'<li><a href="{home}{href}">{e(n[k])}</a></li>' for k, href in links)
    header = f"""<a class="skip" href="#main">{e(c['skip'])}</a>
<header class="site-header" id="top">
  <div class="wrap bar">
    <a class="brand" href="#top" aria-label="{e(alt)}">{logo(p, 'compact', 'logo', alt, eager=True)}</a>
    <nav class="nav" id="site-nav" aria-label="{e(n['menu'])}">
      <ul>{nav_items}</ul>
    </nav>
    <div class="tools">
      <a class="tool lang" href="{other_href}" hreflang="{'en' if rtl else 'ar'}" lang="{'en' if rtl else 'ar'}" title="{e(n['lang_title'])}">{icon('globe')}<span>{e(n['lang_label'])}</span></a>
      <button class="tool theme" type="button" data-theme-toggle aria-label="{e(n['theme'])}" title="{e(n['theme'])}">{icon('sun', 'ico i-sun')}{icon('moon', 'ico i-moon')}</button>
      {cta(n['cta'], 'btn btn-primary btn-sm hide-sm')}
      <button class="tool menu-btn" type="button" aria-controls="site-nav" aria-expanded="false" aria-label="{e(n['menu'])}">{icon('menu')}</button>
    </div>
  </div>
</header>"""

    # ---- hero ----
    chips = "".join(f'<li>{e(x)}</li>' for x in h["chips"])
    rows = "".join(
        f'<li><span class="mono">{e(o)}</span><span class="why">{e(w)}</span>'
        f'<span class="meter" style="--v:{pc}"><i></i></span><b class="mono">{e(pc)}</b></li>'
        for o, w, pc in m["rows"])
    mx, im = c["mock_extra"], c["img"]
    ticker_items = "".join(f'<li>{icon("chat", "ico")}<span>{e(q)}</span></li>' for q in c["ticker"])
    hero = f"""<section class="hero" id="product" aria-labelledby="hero-title">
  <div class="hero-bg" aria-hidden="true">{pic(p, 'hero-plant', '', 'hero-img', eager=True)}</div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow"><span class="dot" aria-hidden="true"></span>{e(h['eyebrow'])}</p>
      <h1 id="hero-title">{e(h['title'])}</h1>
      <p class="hero-lead">{e(h['lead'])}</p>
      <div class="actions">{cta(h['cta'])}<a class="btn btn-ghost" href="#how">{e(h['cta2'])}{icon('arrow', 'ico flip')}</a></div>
      <ul class="chips">{chips}</ul>
    </div>
    <figure class="mock" aria-label="{e(m['label'])}" data-mock>
      <figcaption class="mock-label">{e(m['label'])}</figcaption>
      <div class="mock-body">
        <p class="bubble q" data-step="q" data-text="{e(m['q'])}">{e(m['q'])}</p>
        <p class="typing" data-step="typing" hidden><span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>{e(mx['typing'])}</p>
        <div class="bubble a" data-step="a">
          <p>{e(m['a'])}</p>
          <p class="risk-h">{e(m['risk'])}</p>
          <ul class="risk">{rows}</ul>
        </div>
        <div class="proposal" data-step="prop">
          <div><p class="prop-t">{e(m['prop_title'])}</p><p class="prop-n" data-note="{e(m['prop_note'])}" data-done="{e(mx['approved'])}">{e(m['prop_note'])}</p></div>
          <div class="prop-b"><span class="fake-btn ok">{e(m['approve'])}</span><span class="fake-btn">{e(m['reject'])}</span></div>
        </div>
      </div>
    </figure>
  </div>
</section>
<section class="ticker" aria-label="{e(c['ticker_label'])}">
  <div class="ticker-track"><ul>{ticker_items}</ul><ul aria-hidden="true">{ticker_items}</ul></div>
</section>"""

    # ---- problem ----
    pr = c["problem"]
    qs = "".join(f'<li><span class="qmark" aria-hidden="true">?</span>{e(q)}</li>' for q in pr["questions"])
    problem = f"""<section class="sec problem" aria-labelledby="problem-title"><div class="wrap">
  <div class="split">
    <div class="split-text">
      {section_head(pr['kicker'], pr['title'], pr['lead'], 'problem-title')}
      <ul class="questions">{qs}</ul>
      <p class="close-line">{e(pr['close'])}</p>
    </div>
    <figure class="photo tall parallax">{pic(p, 'control-room', im['problem'], sizes='(min-width: 960px) 45vw, 100vw')}</figure>
  </div>
</div></section>"""

    # ---- how ----
    hw = c["how"]
    steps = "".join(f'<li><span class="num" aria-hidden="true">{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
                    for i, (t, d) in enumerate(hw["steps"], 1))
    how = f"""<section class="sec alt" id="how" aria-labelledby="how-title"><div class="wrap">
  {section_head(hw['kicker'], hw['title'], '', 'how-title')}
  <ol class="steps">{steps}</ol>
</div></section>"""

    # ---- predictions ----
    pd = c["pred"]
    pcards = "".join(
        f'<article class="card pred-card"><div class="pred-top">{icon(ic, "ico big")}<h3>{e(t)}</h3></div>'
        f'<p>{e(d)}</p><p class="pred-value"><b>{e(pd["value_word"])}:</b> {e(v)}</p></article>'
        for ic, t, d, v in pd["items"])
    trust = "".join(f'<li>{icon("check", "ico")}<span>{e(x)}</span></li>' for x in pd["trust"])
    ch = pd["chart"]
    chart = f"""<figure class="pred-chart" aria-label="{e(ch['caption'])}">
      <svg viewBox="0 0 600 250" role="img" aria-hidden="true" focusable="false" preserveAspectRatio="none">
        <g class="grid">{''.join(f'<line x1="0" x2="600" y1="{y}" y2="{y}"/>' for y in (40, 95, 150, 205))}</g>
        <line class="today" x1="330" x2="330" y1="20" y2="230"/>
        <polygon class="band" points="330,98 380,104 430,112 480,124 530,140 590,160 590,236 530,214 480,196 430,178 380,160 330,140"/>
        <polyline class="hist" points="10,60 50,58 90,70 130,66 170,82 210,80 250,96 290,104 330,118"/>
        <polyline class="fore" points="330,118 380,132 430,145 480,160 530,177 590,198"/>
        <line class="limit" x1="0" x2="600" y1="205" y2="205"/>
        <circle class="hit" cx="561" cy="205" r="6"/>
      </svg>
      <figcaption>
        <ul class="legend"><li><i class="l-hist"></i>{e(ch['history'])}</li><li><i class="l-fore"></i>{e(ch['forecast'])}</li>
          <li><i class="l-band"></i>{e(ch['range'])}</li><li><i class="l-limit"></i>{e(ch['limit'])}</li></ul>
        <span>{e(ch['caption'])}</span>
      </figcaption>
    </figure>"""
    predictions = f"""<section class="sec pred" id="predictions" aria-labelledby="pred-title"><div class="wrap">
  {section_head(pd['kicker'], pd['title'], pd['lead'], 'pred-title')}
  <div class="pred-split">
    {chart}
    <div class="pred-trust"><h3>{e(pd['trust_title'])}</h3><ul>{trust}</ul><p class="note">{e(pd['note'])}</p></div>
  </div>
  <div class="grid g3 pred-grid">{pcards}</div>
</div></section>"""

    # ---- added value ----
    va = c["value"]
    vcards = "".join(f'<li>{icon(ic, "ico big")}<div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for ic, t, d in va["items"])
    value = f"""<section class="sec alt value" id="value" aria-labelledby="value-title"><div class="wrap">
  {section_head(va['kicker'], va['title'], va['lead'], 'value-title')}
  <ul class="value-list">{vcards}</ul>
  <p class="note">{e(va['note'])}</p>
</div></section>"""

    # ---- product tour (real screenshots, demo data) ----
    tr = c["tour"]
    lang = c["lang"]
    tabs = "".join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}" '
                   f'tabindex="{0 if i == 0 else -1}" class="tour-tab"><span>{e(t)}</span><i class="tour-prog" aria-hidden="true"></i></button>'
                   for i, (k, t, d) in enumerate(tr["tabs"]))
    panels = "".join(
        f'<div class="tour-panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}"{"" if i == 0 else " hidden"}>'
        f'<div class="browser"><div class="browser-bar" aria-hidden="true"><i></i><i></i><i></i><span>Masnaa AI · {e(t)}</span></div>'
        f'<a class="shot-link" href="{p}assets/img/shot-{k}-{lang}-1600.webp" target="_blank" rel="noopener">'
        f'{pic(p, f"shot-{k}-{lang}", t + " — " + tr["badge"], "shot", "(min-width: 1180px) 1100px, 100vw")}'
        f'<span class="zoom-hint">{"اضغط لتكبير الشاشة" if lang == "ar" else "Tap to see full size"}</span></a></div>'
        f'<p class="tour-cap">{e(d)}</p></div>'
        for i, (k, t, d) in enumerate(tr["tabs"]))
    tour = f"""<section class="sec tour" id="tour" aria-labelledby="tour-title"><div class="wrap">
  {section_head(tr['kicker'], tr['title'], tr['lead'], 'tour-title')}
  <div class="tour-box" data-tour data-play="{e(tr['play'])}" data-pause="{e(tr['auto'])}">
    <div class="tour-top"><span class="live-badge"><span class="dot" aria-hidden="true"></span>{e(tr['badge'])}</span>
      <button type="button" class="tool tour-toggle" aria-pressed="false">{e(tr['auto'])}</button></div>
    <div class="tour-tabs" role="tablist" aria-label="{e(tr['title'])}">{tabs}</div>
    {panels}
  </div>
</div></section>"""

    # ---- features ----
    f = c["features"]
    cards = ""
    area_imgs = ["floor-tablet", "planning-tablet", "production-lathe", "maintenance-motor", "suppliers-containers", "warehouse-pallets"]
    for n_area, (ic, title, st, items) in enumerate(f["areas"]):
        li = "".join(f"<li>{e(x)}</li>" for x in items)
        cards += (f'<article class="card feat"><figure class="card-media">{pic(p, area_imgs[n_area], im["areas"][n_area], sizes="(min-width: 1024px) 380px, (min-width: 700px) 50vw, 100vw")}</figure>'
                  f'<div class="card-top">{icon(ic, "ico big")}'
                  + (f'<span class="tag tag-{st}">{e(f[st])}</span>' if f[st] else '')
                  + f'</div><h3>{e(title)}</h3><ul class="ticks">{li}</ul></article>')
    new_cards = "".join(f'<article class="card newf">{icon(ic, "ico big")}'
                        + (f'<span class="tag tag-new">{e(f["new_tag"])}</span>' if f["new_tag"] else '')
                        + f'<h3>{e(t)}</h3><p>{e(d)}</p></article>' for ic, t, d in f["soon_items"])
    later = "".join(f'<article class="card soon">{icon(ic, "ico big")}<span class="tag tag-soon">{e(f["soon"])}</span>'
                    f'<h3>{e(t)}</h3><p>{e(d)}</p></article>' for ic, t, d in f["later_items"])
    features = f"""<section class="sec" id="features" aria-labelledby="features-title"><div class="wrap">
  {section_head(f['kicker'], f['title'], f['lead'], 'features-title')}
  <div class="grid g3">{cards}</div>
  <div class="soon-block">
    <h3 class="sub-h">{e(f['soon_title'])}</h3>
    <p class="lead">{e(f['soon_lead'])}</p>
    <div class="grid g3">{new_cards}</div>
  </div>
  {f'''<div class="soon-block later"><h3 class="sub-h">{e(f["later_title"])}</h3><div class="grid g3">{later}</div></div>''' if later else ""}
</div></section>"""

    # ---- roles ----
    r = c["roles"]
    roles = "".join(f'<li><h3>{e(t)}</h3><p>{e(d)}</p></li>' for t, d in r["items"])
    roles = f"""<section class="sec alt" aria-labelledby="roles-title"><div class="wrap">
  {section_head(r['kicker'], r['title'], '', 'roles-title')}
  <figure class="photo wide parallax">{pic(p, 'team-machines', im['team'], sizes='(min-width: 1180px) 1180px, 100vw')}</figure>
  <ul class="roles">{roles}</ul>
</div></section>"""

    # ---- integrations ----
    it = c["integrations"]
    ints = "".join(f'<article class="card erp"><div class="card-top"><h3 dir="ltr">{e(nm)}</h3>'
                   + (f'<span class="tag tag-now">{e(stt)}</span>' if stt else '') + f'</div><p>{e(d)}</p></article>'
                   for i, (nm, stt, d) in enumerate(it["items"]))
    integrations = f"""<section class="sec" id="integrations" aria-labelledby="int-title"><div class="wrap">
  {section_head(it['kicker'], it['title'], it['lead'], 'int-title')}
  <figure class="flow-visual">
    {pic(p, 'data-flow', im['flow'], 'flow-img', '(min-width: 1180px) 1180px, 100vw')}
    <div class="flow" aria-hidden="true">
      <span class="node">ERP</span><span class="wire"></span><span class="node core">{'مصنع AI' if rtl else 'Masnaa AI'}</span><span class="wire"></span><span class="node">{'المعتمِد' if rtl else 'Approver'}</span>
    </div>
  </figure>
  <div class="grid g4">{ints}</div>
  <div class="card ai-card">{icon('cpu', 'ico big')}<div><h3>{e(it['ai_title'])}</h3><p>{e(it['ai_text'])}</p></div></div>
</div></section>"""

    # ---- security ----
    s = c["security"]
    sec_items = "".join(f'<li>{icon(ic, "ico big")}<div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for ic, t, d in s["items"])
    security = f"""<section class="sec dark-band" id="security" aria-labelledby="sec-title"><div class="wrap">
  {section_head(s['kicker'], s['title'], s['lead'], 'sec-title')}
  <ul class="sec-list">{sec_items}</ul>
  <div class="deploy">{icon('server', 'ico big')}<div><h3>{e(s['deploy_title'])}</h3><p>{e(s['deploy_text'])}</p></div></div>
  <p class="note">{e(s['honest'])}</p>
</div></section>"""

    # ---- status ----
    stt = c["status"]
    trs = "".join(f'<tr><th scope="row">{e(a)}</th><td><span class="pill pill-{k}">{e(stt["labels"][k])}</span></td><td>{e(nt)}</td></tr>'
                  for a, k, nt in stt["rows"])
    cols = "".join(f'<th scope="col">{e(x)}</th>' for x in stt["cols"])
    status = f"""<section class="sec" id="status" aria-labelledby="status-title"><div class="wrap narrow">
  {section_head(stt['kicker'], stt['title'], stt['lead'], 'status-title')}
  <div class="table-wrap"><table class="status"><thead><tr>{cols}</tr></thead><tbody>{trs}</tbody></table></div>
</div></section>"""

    # ---- pilot ----
    pl = c["pilot"]
    psteps = "".join(f'<li><span class="num" aria-hidden="true">{i}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>'
                     for i, (t, d) in enumerate(pl["steps"], 1))
    pilot_cta = (f'<a class="btn btn-primary btn-lg" href="{e(mh)}">{icon("mail")}<span>{e(pl["cta"])}</span></a>'
                 f'<p class="mail" dir="ltr">{e(CONTACT_EMAIL)}</p>') if mh else \
        f'<span class="btn btn-primary btn-lg is-disabled" aria-disabled="true">{icon("mail")}<span>{e(pl["cta"])}</span></span><p class="mail">{e(pl["placeholder"])}</p>'
    pilot_cta += (f'<p class="wa-or">{e(WA_LABELS[c["lang"]]["or"])}</p>'
                  f'<div class="wa-btns">{wa_links(c["lang"], "btn btn-wa")}</div>')
    pilot = f"""<section class="sec pilot" id="pilot" aria-labelledby="pilot-title">
  <div class="pilot-bg" aria-hidden="true">{pic(p, 'hero-factory', '', 'pilot-img')}</div>
  <div class="wrap">
  <div class="pilot-box">
    <div>{section_head(pl['kicker'], pl['title'], pl['lead'], 'pilot-title')}<div class="pilot-cta">{pilot_cta}</div></div>
    <ol class="psteps">{psteps}</ol>
  </div>
</div></section>"""

    # ---- faq ----
    fq = c["faq"]
    qa = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in fq["items"])
    faq = f"""<section class="sec alt" id="faq" aria-labelledby="faq-title"><div class="wrap narrow">
  {section_head(fq['kicker'], fq['title'], '', 'faq-title')}
  <div class="faq">{qa}</div>
</div></section>"""

    # ---- footer ----
    ft = c["footer"]
    lab = legal.LABELS[c["lang"]]
    root = legal_root(c)
    demo_href = e(mh) if mh else f"{home}#pilot"
    col = lambda title, items: (f'<nav class="foot-col" aria-label="{e(title)}"><h2>{e(title)}</h2><ul>'
                                + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in items) + "</ul></nav>")
    product_links = [(n[k], f"{home}{href}") for k, href in links] + [(c["value"]["kicker"], f"{home}#value"),
                                                                     (c["integrations"]["kicker"], f"{home}#integrations")]
    company_links = [(lab["demo"], demo_href), (c["notes"]["link"], f"{home}#notes"),
                     (lab["credits"], f"{root}credits/"), (lab["sitemap"], f"{root}sitemap/")]
    legal_links = [(lab[s], f"{root}{s}/") for s in legal.LEGAL_PAGES]
    footer = f"""<footer class="site-footer"><div class="wrap foot">
  <div class="foot-brand">{logo(p, 'full', 'logo logo-foot', alt)}<p>{e(ft['about'])}</p>
    <p class="foot-op">{e(lab['operated'])}</p></div>
  <div class="foot-cols">
    {col(lab['product'], product_links)}
    {col(lab['company'], company_links)}
    {col(lab['legal'], legal_links)}
    <div class="foot-col"><h2>{e(lab['contact'])}</h2><ul>
      <li><a href="mailto:{legal.EMAIL}" dir="ltr">{icon('mail', 'ico')}<span>{legal.EMAIL}</span></a></li>
      <li>{wa_links(c['lang'], 'foot-wa')}</li>
      <li><span class="foot-plain">{icon('globe', 'ico')}<span>{e(lab['location'])}</span></span></li>
      <li><a href="{other_href}" lang="{'en' if rtl else 'ar'}" hreflang="{'en' if rtl else 'ar'}">{icon('globe', 'ico')}<span>{e(ft['lang_label'])}</span></a></li>
    </ul></div>
  </div>
  <section class="notes" id="notes" aria-labelledby="notes-title">
    <h2 id="notes-title">{e(c['notes']['title'])}</h2>
    <dl class="notes-grid">{''.join(f'<div><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in c['notes']['items'])}</dl>
  </section>
  <div class="foot-bottom"><p class="rights">{e(ft['rights'])} · {e(lab['operated'])}</p>
    <a class="to-top" href="#top">{icon('arrow', 'ico up')}<span>{e(lab['top'])}</span></a></div>
</div></footer>
{wa_float(c['lang'])}"""

    if main_html is not None:
        return head + f"""
<body data-no-rail>
{header}
<main id="main">
{main_html}
</main>
{footer}
</body>
</html>
"""

    body = f"""<body>
{header}
<main id="main">
{hero}
{problem}
{how}
{predictions}
{tour}
{features}
{roles}
{value}
{integrations}
{security}
{pilot}
{faq}
</main>
{footer}
</body>
</html>
"""
    return head + "\n" + body


# ---------------------------------------------------------------- assets

def all_text() -> str:
    parts: list[str] = []

    def walk(x):
        if isinstance(x, str):
            parts.append(x)
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, (list, tuple)):
            for v in x:
                walk(v)
    walk(EN)
    walk(AR)
    return "".join(parts)


def build_fonts(out: Path) -> None:
    """Subset the bundled fonts to the characters the site uses (plus ASCII) and save as WOFF2."""
    from fontTools import subset

    text = all_text() + "".join(chr(i) for i in range(32, 127)) + "©—–•…“”‘’«»٠١٢٣٤٥٦٧٨٩،؟؛"
    jobs = [("IBMPlexSansArabic-Regular.ttf", "plex-arabic-400.woff2"),
            ("IBMPlexSansArabic-SemiBold.ttf", "plex-arabic-600.woff2"),
            ("ReadexPro.ttf", "readex.woff2")]
    for src, dst in jobs:
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        font = subset.load_font(str(ASSETS / "fonts" / src), opts)
        sub = subset.Subsetter(opts)
        sub.populate(text=text)
        sub.subset(font)
        subset.save_font(font, str(out / dst), opts)
    for lic in (ASSETS / "fonts").glob("OFL-*.txt"):
        shutil.copy2(lic, out / lic.name)


def build_images(out: Path) -> None:
    from PIL import Image

    for name in ("masnaa-logo", "masnaa-logo-on-dark", "masnaa-logo-compact", "masnaa-logo-compact-on-dark"):
        im = Image.open(ASSETS / "brand" / f"{name}.png").convert("RGBA")
        im = im.resize((404, round(im.height * 404 / im.width)), Image.LANCZOS)
        im.save(out / f"{name}.webp", "WEBP", quality=90, method=6)
    # favicon: the robot arm part of the compact logo
    im = Image.open(ASSETS / "brand" / "masnaa-logo.png").convert("RGBA")
    arm = im.crop((0, 0, 240, 240)).resize((64, 64), Image.LANCZOS)
    arm.save(out / "favicon.png")
    # Share image 1200x630: the hero illustration, darkened, with the on-dark logo (it carries "Ask your factory.")
    from PIL import ImageDraw
    bg = Image.open(ASSETS / "photos" / "ai" / "hero-plant.png").convert("RGB")
    s = max(1200 / bg.width, 630 / bg.height)
    bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
    left, top = (bg.width - 1200) // 2, (bg.height - 630) // 2
    bg = bg.crop((left, top, left + 1200, top + 630)).convert("RGBA")
    shade = Image.new("RGBA", (1200, 630))
    d = ImageDraw.Draw(shade)
    for x in range(1200):  # dark on the left, lighter on the right
        d.line([(x, 0), (x, 630)], fill=(5, 12, 26, int(235 - 150 * x / 1200)))
    bg = Image.alpha_composite(bg, shade)
    lg = Image.open(ASSETS / "brand" / "masnaa-logo-on-dark.png").convert("RGBA")
    lg = lg.resize((640, round(lg.height * 640 / lg.width)), Image.LANCZOS)
    bg.alpha_composite(lg, (80, (630 - lg.height) // 2))
    d = ImageDraw.Draw(bg)
    d.rectangle([80, 630 - 70, 80 + 120, 630 - 64], fill=(234, 115, 22, 255))
    bg.convert("RGB").save(out / "og-image.jpg", "JPEG", quality=86, optimize=True)


def build_photos(out: Path) -> None:
    """Photos, AI images and product screenshots -> WebP at 800 and 1600 px wide."""
    from PIL import Image

    out.mkdir(parents=True, exist_ok=True)
    sources = [*(ASSETS / "photos" / "stock").glob("*.jpg"), *(ASSETS / "photos" / "ai").glob("*.png")]
    sources += [(f, "shot-" + f.stem) for f in (ASSETS / "shots").glob("*.png")]
    for item in sources:
        src, name = item if isinstance(item, tuple) else (item, item.stem)
        im = Image.open(src).convert("RGB")
        for w in (800, 1600):
            r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
            r.save(out / f"{name}-{w}.webp", "WEBP", quality=80 if name.startswith("shot-") else 74, method=6)
        IMG_SIZES[name] = (1600, round(im.height * 1600 / im.width))


def write_robots_and_sitemap() -> None:
    """robots.txt and sitemap.xml (every page in both languages, with hreflang alternates)."""
    if not (INDEXABLE and SITE_URL):
        (DIST / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
        return
    base = SITE_URL.rstrip("/")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    pairs = [("/", "/ar/")] + [(f"/{s}/", f"/ar/{s}/") for s in legal.PAGES]
    rows = []
    for en, ar in pairs:
        alts = (f'<xhtml:link rel="alternate" hreflang="en" href="{base}{en}"/>'
                f'<xhtml:link rel="alternate" hreflang="ar" href="{base}{ar}"/>'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{base}{en}"/>')
        for loc in (en, ar):
            rows.append(f"  <url><loc>{base}{loc}</loc>{alts}</url>")
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")


def main() -> None:
    DIST.mkdir(exist_ok=True)
    for child in DIST.iterdir():  # empty, but keep the folder (a preview server may be serving it)
        shutil.rmtree(child, ignore_errors=True) if child.is_dir() else child.unlink()  # OneDrive may lock folders
    (DIST / "ar").mkdir(parents=True, exist_ok=True)
    for sub in ("fonts", "brand"):
        (DIST / "assets" / sub).mkdir(parents=True, exist_ok=True)
    css_parts = ("site.css", "motion.css", "rail.css")
    (DIST / "assets" / "site.css").write_text("\n".join((ASSETS / f).read_text(encoding="utf-8") for f in css_parts), encoding="utf-8")
    js_parts = ("site.js", "rail.js")
    (DIST / "assets" / "site.js").write_text("\n".join((ASSETS / f).read_text(encoding="utf-8") for f in js_parts), encoding="utf-8")
    import hashlib
    global ASSET_VER
    ASSET_VER = hashlib.sha256((DIST / "assets" / "site.css").read_bytes() + (DIST / "assets" / "site.js").read_bytes()).hexdigest()[:10]
    build_fonts(DIST / "assets" / "fonts")
    build_images(DIST / "assets" / "brand")
    build_photos(DIST / "assets" / "img")
    (DIST / "index.html").write_text(page(EN, "", "ar/", "/", "/ar/"), encoding="utf-8")
    (DIST / "ar" / "index.html").write_text(page(AR, "../", "../", "/ar/", "/"), encoding="utf-8")
    for slug in legal.PAGES:  # legal pages: /privacy/ and /ar/privacy/ etc.
        for c, folder in ((EN, DIST / slug), (AR, DIST / "ar" / slug)):
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "index.html").write_text(legal_page(c, slug), encoding="utf-8")
    write_robots_and_sitemap()
    write_security_txt()
    # E-mail campaign flyer (made by flyer/build_flyer.py): served at /flyer/ so e-mail tools can load the images.
    fl = ROOT / "flyer" / "out"
    if fl.exists():
        (DIST / "flyer").mkdir(exist_ok=True)
        for f in list(fl.glob("Masnaa-AI-email-*.jpg")) + list(fl.glob("Masnaa-AI-flyer-*.pdf")):
            shutil.copy2(f, DIST / "flyer" / f.name)
    (DIST / "404.html").write_text(not_found_page(), encoding="utf-8")
    if SITE_URL:  # GitHub Pages: custom domain, and serve the files as they are (no Jekyll)
        (DIST / "CNAME").write_text(SITE_URL.split("://", 1)[-1].strip("/") + "\n", encoding="utf-8")
        (DIST / ".nojekyll").write_text("", encoding="utf-8")
    print("built", DIST)


if __name__ == "__main__":
    main()
