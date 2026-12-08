"""Masnaa AI e-mail campaign flyer: one-page A4, English and Arabic, from the website's own assets.

    python build.py            (once, so dist/ has the images)
    python flyer/build_flyer.py

Writes flyer/out/: Masnaa-AI-flyer-EN.pdf / -AR.pdf (A4, print quality), Masnaa-AI-flyer-EN.png / -AR.png (2x),
Masnaa-AI-email-EN.jpg / -AR.jpg (1200 px wide, shown at 600 px in the e-mail), and the HTML sources.
Honest wording only: same facts as the website (screens = demo data, forecasts = estimates, S/4HANA set up with the SAP team).
"""
from __future__ import annotations

import base64, html, io, json, subprocess, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "out"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
import build  # noqa: E402  (icons, WhatsApp mark)
from content import PHONES  # noqa: E402

e = html.escape
IMG = (ROOT / "dist" / "assets" / "img").as_uri()
BRAND = (ROOT / "assets" / "brand").as_uri()
FONTS = (ROOT / "assets" / "fonts").as_uri()

T = {
    "en": {
        "dir": "ltr", "lang": "en", "site": "https://masnaa-ai.com/",
        "kicker": "AI for factories, connected to your ERP",
        "title": "Ask your factory.",
        "lead": "Masnaa AI reads your ERP, answers your team in Arabic or English, predicts problems before they happen, "
                "explains why, and prepares the next step. A person approves every change.",
        "chips": ["Arabic and English", "Predictions with accuracy tests", "A person approves every change"],
        "pred_title": "See problems coming, before they cost you",
        "pred": [("calendar", "Late orders", "Chance each order finishes late, with the reasons"),
                 ("box", "Stock-outs", "Run-out date, when and how much to order"),
                 ("wrench", "Breakdowns", "Breakdown risk per machine, alert when you choose"),
                 ("target", "Quality drift", "Spot a process drifting before parts go out of tolerance"),
                 ("truck", "Supplier delays", "Expected arrival for every open purchase line"),
                 ("chart", "Capacity", "Overloaded weeks, bottlenecks and what-if")],
        "shot_cap": "The real Masnaa AI command center with its forecast panel (demo data).",
        "value_title": "What it adds to your plant",
        "value": [("Fewer surprises", "Risks show up early, not in tomorrow's report."),
                  ("Faster decisions", "One question replaces many screens and spreadsheets."),
                  ("Root cause", "Follows the chain across orders, materials, purchasing and quality."),
                  ("Control and trust", "Approvals, an audit log and an ERP change log you can export.")],
        "erp_title": "Works with your ERP",
        "erps": ["SAP Business One", "SAP S/4HANA*", "Oracle Fusion", "Odoo"],
        "deploy": "On-premise or cloud · Arabic and English · Computer, tablet and phone",
        "cta_title": "Book a demo",
        "cta_lead": "See it on your own factory's data. We start read-only, so nothing in your ERP changes.",
        "wa": "WhatsApp", "scan": "Scan to visit",
        "foot": "*SAP S/4HANA (Private and Public Cloud): the connection is set up with your SAP team. Forecasts are statistical "
                "estimates, not promises. Product screens use demo data; some images are AI-generated illustrations. "
                "SAP, Oracle and Odoo are trademarks of their owners. Masnaa AI is operated by Qurtuba Talks, Egypt.",
    },
    "ar": {
        "dir": "rtl", "lang": "ar", "site": "https://masnaa-ai.com/ar/",
        "kicker": "ذكاء اصطناعي للمصانع، متصل بنظام ERP لديك",
        "title": "اسأل مصنعك.",
        "lead": "مصنع AI يقرأ نظام ERP لديك، ويجيب فريقك بالعربية أو الإنجليزية، ويتنبأ بالمشكلات قبل وقوعها، ويشرح أسبابها، "
                "ويجهّز الخطوة التالية. شخص مخوّل يوافق على كل تغيير.",
        "chips": ["عربي وإنجليزي", "تنبؤات مع اختبار دقة", "شخص مخوّل يوافق على كل تغيير"],
        "pred_title": "اعرف المشكلة قبل أن تكلّفك",
        "pred": [("calendar", "تأخر الأوامر", "احتمال تأخر كل أمر مع الأسباب"),
                 ("box", "نفاد المخزون", "تاريخ النفاد، ومتى وكم تطلب"),
                 ("wrench", "أعطال الماكينات", "خطر العطل لكل ماكينة، والتنبيه حين تختار"),
                 ("target", "انحراف الجودة", "اكتشاف الانحراف قبل خروج القطع عن الحدود"),
                 ("truck", "تأخر الموردين", "موعد وصول متوقع لكل بند شراء مفتوح"),
                 ("chart", "الطاقة الإنتاجية", "الأسابيع المحمّلة وعنق الزجاجة وماذا لو")],
        "shot_cap": "مركز القيادة الحقيقي في مصنع AI مع لوحة التوقعات (بيانات تجريبية).",
        "value_title": "ما الذي يضيفه لمصنعك",
        "value": [("مفاجآت أقل", "تظهر المخاطر مبكرًا، لا في تقرير الغد."),
                  ("قرارات أسرع", "سؤال واحد بدل شاشات وجداول كثيرة."),
                  ("السبب الجذري", "يتتبع السلسلة عبر الأوامر والمواد والمشتريات والجودة."),
                  ("تحكم وثقة", "موافقات وسجل تدقيق وسجل تغييرات ERP قابل للتصدير.")],
        "erp_title": "يعمل مع نظام ERP لديك",
        "erps": ["SAP Business One", "SAP S/4HANA*", "Oracle Fusion", "Odoo"],
        "deploy": "داخل المصنع أو على السحابة · عربي وإنجليزي · كمبيوتر وتابلت وموبايل",
        "cta_title": "احجز عرضًا",
        "cta_lead": "شاهده على بيانات مصنعك. نبدأ بالقراءة فقط، فلا يتغير شيء في ERP.",
        "wa": "واتساب", "scan": "امسح لزيارة الموقع",
        "foot": "*SAP S/4HANA (السحابة الخاصة والعامة): يُجهَّز الاتصال مع فريق SAP لديك. التوقعات تقديرات إحصائية وليست وعودًا. "
                "شاشات المنتج ببيانات تجريبية، وبعض الصور توضيحية مولّدة بالذكاء الاصطناعي. SAP وOracle وOdoo علامات تجارية لأصحابها. "
                "يُدار مصنع AI بواسطة قرطبة توكس، مصر.",
    },
}


def qr_svg(url: str) -> str:
    import segno
    q = segno.make(url, error="m")
    buf = io.BytesIO()
    q.save(buf, kind="svg", scale=1, border=2, dark="#0a1f44", light="#ffffff", xmldecl=False, svgns=True, omitsize=True)
    return buf.getvalue().decode("utf-8").replace("<svg ", '<svg class="qr-svg" ', 1)


def page(lang: str) -> str:
    t = T[lang]
    rtl = t["dir"] == "rtl"
    preds = "".join(f'<div class="pred">{build.icon(ic, "ico")}<div><b>{e(h)}</b><span>{e(d)}</span></div></div>' for ic, h, d in t["pred"])
    vals = "".join(f'<li>{build.icon("check", "ico")}<div><b>{e(h)}</b> {e(d)}</div></li>' for h, d in t["value"])
    chips = "".join(f"<li>{e(c)}</li>" for c in t["chips"])
    erps = "".join(f'<li dir="ltr">{e(x)}</li>' for x in t["erps"])
    phones = "".join(
        f'<li>{build.wa_icon("ico wa")}<span>{e(t["wa"])} {e(ar if rtl else en)}</span> <bdi dir="ltr">{e(shown)}</bdi></li>'
        for _c, en, ar, shown, _n in PHONES)
    return f"""<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8"><title>Masnaa AI flyer ({lang.upper()})</title>
<style>
@font-face {{ font-family: "Plex Arabic"; src: url("{FONTS}/IBMPlexSansArabic-Regular.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Plex Arabic"; src: url("{FONTS}/IBMPlexSansArabic-SemiBold.ttf"); font-weight: 600 700; }}
@font-face {{ font-family: "Readex Pro"; src: url("{FONTS}/ReadexPro.ttf"); font-weight: 200 700; }}
@page {{ size: A4; margin: 0; }}
:root {{ --navy: #0a1f44; --deep: #050c1a; --blue: #1a8cff; --blue2: #0b6fd8; --orange: #ea7316; --ink: #0a1f44; --soft: #4a5b78;
  --line: #d9e2ee; --paper: #f5f8fc; --green: #25d366; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 210mm; height: 297mm; }}
body {{ font: 400 10.5pt/1.45 "Plex Arabic", "Segoe UI", sans-serif; color: var(--ink); background: #fff;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
[dir="rtl"] body {{ line-height: 1.6; }}
h1, h2, b {{ font-family: "Readex Pro", "Plex Arabic", sans-serif; }}
.sheet {{ width: 210mm; height: 297mm; overflow: hidden; display: grid; grid-template-rows: auto auto auto auto 1fr auto; }}
.ico {{ width: 16px; height: 16px; flex: none; }}
/* hero */
.hero {{ position: relative; color: #fff; padding: 8mm 12mm 7mm; overflow: hidden; background: var(--deep); }}
.hero-bg {{ position: absolute; inset: 0; background: url("{IMG}/hero-plant-1600.webp") center/cover; opacity: .85; {"transform: scaleX(-1);" if rtl else ""} }}
.hero::after {{ content: ""; position: absolute; inset: 0;
  background: linear-gradient({270 if rtl else 90}deg, rgba(5,12,26,.97) 0%, rgba(5,12,26,.85) 45%, rgba(5,12,26,.25) 100%),
              linear-gradient(0deg, rgba(5,12,26,.75), transparent 45%); }}
.hero > *:not(.hero-bg) {{ position: relative; z-index: 1; }}
.logo {{ height: 13mm; display: block; }}
.kicker {{ margin-top: 4mm; display: inline-flex; align-items: center; gap: 2mm; font-size: 9pt; font-weight: 600; color: #dbe7fb;
  background: rgba(255,255,255,.08); border: 1px solid rgba(255,255,255,.2); border-radius: 99px; padding: 1.2mm 3.5mm; }}
.kicker::before {{ content: ""; width: 2mm; height: 2mm; border-radius: 50%; background: var(--orange); }}
h1 {{ margin-top: 2.5mm; font-size: 34pt; line-height: 1.05; font-weight: 700; letter-spacing: -.01em;
  background: linear-gradient(100deg, #fff 30%, #6fb6ff 75%, #ff9a4a); -webkit-background-clip: text; color: transparent; }}
[dir="rtl"] h1 {{ line-height: 1.3; letter-spacing: 0; }}
.lead {{ margin-top: 2.5mm; max-width: 122mm; color: #c9d7ee; font-size: 10pt; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 2mm; margin-top: 3.5mm; list-style: none; }}
.chips li {{ font-size: 8.5pt; font-weight: 600; color: #cfe4ff; background: rgba(74,163,255,.18); border: 1px solid rgba(74,163,255,.35);
  border-radius: 99px; padding: 1mm 3mm; }}
/* sections */
.sec {{ padding: 5mm 12mm 0; }}
h2 {{ font-size: 14pt; font-weight: 600; display: flex; align-items: center; gap: 2.5mm; }}
h2::before {{ content: ""; width: 7mm; height: 1.2mm; border-radius: 1mm; background: var(--orange); }}
.preds {{ margin-top: 3mm; display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.5mm; }}
.pred {{ display: flex; gap: 2.2mm; align-items: flex-start; padding: 2.4mm 2.8mm; border-radius: 3mm; background: var(--paper); border: 1px solid var(--line); }}
.pred .ico {{ width: 20px; height: 20px; color: var(--blue2); margin-top: .5mm; }}
.pred b {{ display: block; font-size: 10pt; font-weight: 600; }}
.pred span {{ display: block; font-size: 8pt; color: var(--soft); line-height: 1.35; margin-top: .5mm; }}
.split {{ display: grid; grid-template-columns: 1.15fr 1fr; gap: 6mm; align-items: start; }}
.shot {{ border-radius: 3mm; overflow: hidden; border: 1px solid #c3cfdf; box-shadow: 0 3mm 8mm rgba(10,31,68,.15); background: #fff; }}
.bar {{ display: flex; gap: 1.2mm; padding: 1.6mm 2.5mm; background: #edf2f9; border-bottom: 1px solid var(--line); }}
.bar i {{ width: 2mm; height: 2mm; border-radius: 50%; background: #c3cfdf; }}
.bar i:nth-child(1) {{ background: #ff6b5e; }} .bar i:nth-child(2) {{ background: #ffbd2e; }} .bar i:nth-child(3) {{ background: #28c940; }}
.shot img {{ display: block; width: 100%; height: 47mm; object-fit: cover; object-position: top {"right" if rtl else "left"}; }}
.cap {{ margin-top: 1.8mm; font-size: 7.6pt; color: var(--soft); }}
.vals {{ list-style: none; display: grid; gap: 2.2mm; margin-top: 3mm; }}
.vals li {{ display: flex; gap: 2mm; font-size: 8.8pt; color: var(--soft); line-height: 1.4; }}
.vals .ico {{ color: #127a4a; margin-top: .6mm; }}
.vals b {{ color: var(--ink); font-weight: 600; }}
.erp-row {{ display: flex; align-items: center; gap: 3mm 5mm; flex-wrap: wrap; }} .erp-row .erps {{ margin-top: 0; }}
.erps {{ list-style: none; display: flex; flex-wrap: wrap; gap: 2mm; margin-top: 2.5mm; }}
.erps li {{ font: 600 9pt "Readex Pro", sans-serif; padding: 1.6mm 3.5mm; border-radius: 2mm; background: #fff; border: 1.5px solid var(--navy); }}
.deploy {{ margin-top: 2.5mm; font-size: 8.8pt; color: var(--soft); }}
/* call to action */
.cta {{ margin: 5mm 12mm 0; border-radius: 4mm; background: linear-gradient(120deg, #0a1f44, #0b2d63 60%, #0b6fd8); color: #fff;
  padding: 5mm 6mm; display: grid; grid-template-columns: 1fr auto; gap: 5mm; align-items: center; align-self: end; }}
.cta h2 {{ font-size: 17pt; color: #fff; }}
.cta p {{ margin-top: 1.5mm; color: #c9d7ee; font-size: 9.5pt; max-width: 112mm; }}
.contacts {{ list-style: none; margin-top: 3mm; display: grid; grid-template-columns: auto auto; justify-content: start; gap: 1.6mm 6mm; font-size: 8.8pt; }}
.contacts li {{ display: flex; align-items: center; gap: 1.8mm; white-space: nowrap; }}
.contacts .ico {{ color: #7cc0ff; }} .contacts .wa {{ color: var(--green); }}
.contacts bdi {{ font-weight: 600; }}
.qr {{ background: #fff; border-radius: 3mm; padding: 2.2mm; text-align: center; color: var(--ink); width: 31mm; }}
.qr-svg {{ width: 26.5mm; height: 26.5mm; display: block; margin: 0 auto; shape-rendering: crispEdges; }}
.qr span {{ display: block; margin-top: 1mm; font-size: 7.5pt; font-weight: 600; }}
.foot {{ padding: 3.5mm 12mm 5mm; font-size: 6.6pt; line-height: 1.45; color: #6b7a93; }}
</style></head>
<body><div class="sheet">
  <header class="hero"><div class="hero-bg"></div>
    <img class="logo" src="{BRAND}/masnaa-logo-on-dark.png" alt="Masnaa AI | مصنع AI">
    <div><p class="kicker">{e(t['kicker'])}</p></div>
    <h1>{e(t['title'])}</h1>
    <p class="lead">{e(t['lead'])}</p>
    <ul class="chips">{chips}</ul>
  </header>
  <section class="sec"><h2>{e(t['pred_title'])}</h2><div class="preds">{preds}</div></section>
  <section class="sec split">
    <div><div class="shot"><div class="bar"><i></i><i></i><i></i></div><img src="{IMG}/shot-command-{lang}-1600.webp" alt=""></div>
      <p class="cap">{e(t['shot_cap'])}</p></div>
    <div><h2>{e(t['value_title'])}</h2><ul class="vals">{vals}</ul></div>
  </section>
  <section class="sec"><div class="erp-row"><h2>{e(t['erp_title'])}</h2><ul class="erps">{erps}</ul></div><p class="deploy">{e(t['deploy'])}</p></section>
  <section class="cta">
    <div><h2>{e(t['cta_title'])}</h2><p>{e(t['cta_lead'])}</p>
      <ul class="contacts">
        <li>{build.icon('globe', 'ico')}<bdi dir="ltr">masnaa-ai.com</bdi></li>
        <li>{build.icon('mail', 'ico')}<bdi dir="ltr">info@qurtubatalks.com</bdi></li>
        {phones}
      </ul></div>
    <div class="qr">{qr_svg(t['site'])}<span>{e(t['scan'])}</span></div>
  </section>
  <p class="foot">{e(t['foot'])}</p>
</div></body></html>"""


def render(html_path: Path, pdf_path: Path, png_path: Path) -> None:
    """Headless Chrome over CDP: A4 PDF and a 2x PNG of the same page."""
    import websocket
    port = 9341
    prof = OUT / ".chrome-profile"
    proc = subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new",
                             f"--remote-debugging-port={port}", f"--user-data-dir={prof}", "--no-first-run",
                             "--allow-file-access-from-files", "about:blank"])
    try:
        for _ in range(50):
            try:
                tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json")); break
            except Exception:
                time.sleep(0.2)
        ws = websocket.create_connection([t for t in tabs if t["type"] == "page"][0]["webSocketDebuggerUrl"], timeout=90)
        n = [0]

        def call(m, **p):
            n[0] += 1; ws.send(json.dumps({"id": n[0], "method": m, "params": p}))
            while True:
                r = json.loads(ws.recv())
                if r.get("id") == n[0]:
                    if "error" in r:
                        raise RuntimeError(r["error"])
                    return r.get("result", {})
        call("Emulation.setDeviceMetricsOverride", width=794, height=1123, deviceScaleFactor=2, mobile=False)
        call("Page.enable")
        call("Page.navigate", url=html_path.as_uri())
        time.sleep(3)
        call("Runtime.evaluate", expression="document.fonts.ready.then(()=>1)", awaitPromise=True)
        time.sleep(0.5)
        pdf = call("Page.printToPDF", printBackground=True, preferCSSPageSize=True, marginTop=0, marginBottom=0,
                   marginLeft=0, marginRight=0)["data"]
        pdf_path.write_bytes(base64.b64decode(pdf))
        png = call("Page.captureScreenshot", format="png", clip={"x": 0, "y": 0, "width": 794, "height": 1123, "scale": 1})["data"]
        png_path.write_bytes(base64.b64decode(png))
    finally:
        proc.terminate()


def main() -> None:
    from PIL import Image
    OUT.mkdir(exist_ok=True)
    for lang in ("en", "ar"):
        L = lang.upper()
        hp = OUT / f"flyer-{lang}.html"
        hp.write_text(page(lang), encoding="utf-8")
        pdf, png = OUT / f"Masnaa-AI-flyer-{L}.pdf", OUT / f"Masnaa-AI-flyer-{L}.png"
        render(hp, pdf, png)
        im = Image.open(png).convert("RGB")
        im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS).save(OUT / f"Masnaa-AI-email-{L}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
        print(L, pdf.stat().st_size // 1024, "KB pdf,", im.size)


if __name__ == "__main__":
    main()
