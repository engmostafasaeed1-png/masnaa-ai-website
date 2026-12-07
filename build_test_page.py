"""Build ONE self-contained test page (both languages, everything inlined) for a private claude.ai link.

    python build.py && python build_test_page.py   -> dist-test/masnaa-ai-website.html

The link shows English by default; "#ar" (or any "#ar-..." anchor) shows Arabic. Fonts and logos are inlined
as data URIs because the claude.ai page frame only loads the page's own content.
"""
from __future__ import annotations

import base64
import re
from pathlib import Path

import build
from content import AR, EN

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
OUT = ROOT / "dist-test"


def data_uri(path: Path, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def body_of(html: str) -> str:
    return html.split("<body>", 1)[1].split("</body>", 1)[0]


def localise_ids(body: str, lang: str) -> str:
    """Prefix ids and in-page links with the language so both copies can live in one page."""
    body = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{lang}-{m.group(1)}"', body)
    body = re.sub(r'\b(aria-labelledby|aria-controls)="([^"]+)"', lambda m: f'{m.group(1)}="{lang}-{m.group(2)}"', body)
    body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{lang}-{m.group(1)}"', body)
    return body


def main() -> None:
    OUT.mkdir(exist_ok=True)
    brand = DIST / "assets" / "brand"
    fonts = DIST / "assets" / "fonts"

    # Photos and screenshots are published as separate files next to the page (img/...), not inlined.
    from PIL import Image
    import shutil
    img_out = OUT / "img"
    img_out.mkdir(exist_ok=True)
    for f in (DIST / "assets" / "img").glob("*.webp"):
        shutil.copy2(f, img_out / f.name)
        if f.stem.endswith("-1600"):
            build.IMG_SIZES[f.stem[:-5]] = Image.open(f).size

    parts = []
    for c, lang, other in ((EN, "en", "#ar"), (AR, "ar", "#en")):
        html = build.page(c, "@@/", "@@OTHER@@", "/", "/")
        b = localise_ids(body_of(html), lang).replace("@@OTHER@@", other).replace("@@/assets/img/", "img/")
        b = re.sub(r'@@/assets/brand/([\w-]+)\.webp', lambda m: data_uri(brand / f"{m.group(1)}.webp", "image/webp"), b)
        parts.append(f'<div class="lang-root" data-lang="{lang}" lang="{lang}" dir="{c["dir"]}"{" hidden" if lang == "ar" else ""}>{b}</div>')

    css = (DIST / "assets" / "site.css").read_text(encoding="utf-8")
    css = re.sub(r'url\("fonts/([\w-]+)\.woff2"\)', lambda m: f'url("{data_uri(fonts / (m.group(1) + ".woff2"), "font/woff2")}")', css)
    # Sticky header clears the phone's status bar; dark palette also when the viewer follows the system theme.
    css += "\n.site-header{top:env(safe-area-inset-top,0px)}\n"
    dark = re.search(r':root\[data-theme="dark"\] \{(.*?)\n\}', css, re.S).group(1)
    css += f'@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{{dark}\n}} }}\n'
    js = (DIST / "assets" / "site.js").read_text(encoding="utf-8")

    lang_js = """
(function(){
  var r=document.documentElement;
  try{var t=localStorage.getItem('masnaa-theme'); if(t) r.dataset.theme=t;}catch(_){}
  // Load pictures as they come near the screen (native lazy loading misses pictures that were hidden at first).
  var near = 'IntersectionObserver' in window ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if(e.isIntersecting){ e.target.loading='eager'; near.unobserve(e.target); } });
  }, {rootMargin:'900px 0px'}) : null;
  function show(){
    var lang=(location.hash||'').slice(1,3)==='ar'?'ar':'en';
    document.querySelectorAll('.lang-root').forEach(function(el){el.hidden=el.dataset.lang!==lang;});
    r.lang=lang; r.dir=lang==='ar'?'rtl':'ltr';
    document.title=lang==='ar'?'مصنع AI | Masnaa AI':'Masnaa AI | مصنع AI';
  }
  window.addEventListener('hashchange',show); show();
  document.querySelectorAll('img[loading="lazy"]').forEach(function(i){ if(near) near.observe(i); else i.loading='eager'; });

})();"""

    page = f"""<meta charset="utf-8">
<title>Masnaa AI | مصنع AI</title>
<meta name="robots" content="noindex, nofollow">
<style>
{css}
</style>
{''.join(parts)}
<script>{lang_js}</script>
<script>{js}</script>
"""
    out = OUT / "masnaa-ai-website.html"
    out.write_text(page, encoding="utf-8")
    print("built", out, f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
