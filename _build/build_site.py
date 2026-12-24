"""Builds the Stock Market Guru Ji website pages.

Run from anywhere:  python _build/build_site.py
It rewrites index.html, courses.html, tools.html, learn.html, community.html and contact.html
in the website folder. policies.html, assets/site.css and assets/site.js are edited by hand.
Course cards come from COURSES in assets/site.js.
Folders starting with "_" are not published by GitHub Pages, so this file stays private to the repo.
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = "https://journal.stockmarketguruji.co.in/"
ICO = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%230b2545'/><rect x='7' y='17' width='4.5' height='8' rx='1.2' fill='%2322c55e'/><rect x='13.75' y='12' width='4.5' height='10' rx='1.2' fill='%2322c55e'/><rect x='20.5' y='7' width='4.5' height='9' rx='1.2' fill='%2322c55e'/></svg>"
MARK = '<span class="lm"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.6 9v11M12 6v12M18.4 3v10" stroke="#22c55e" stroke-width="1.4" stroke-linecap="round"/><rect x="3.9" y="12" width="3.4" height="6" rx=".9" fill="#22c55e"/><rect x="10.3" y="8.5" width="3.4" height="7.5" rx=".9" fill="#22c55e"/><rect x="16.7" y="5" width="3.4" height="6.5" rx=".9" fill="#22c55e"/></svg></span><span class="wm">STOCK MARKET <b>GURU JI</b></span>'
TICK = '<svg class="i" viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"/></svg>'
I = {
 "cap": '<svg class="i" viewBox="0 0 24 24"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/></svg>',
 "tool": '<svg class="i" viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/></svg>',
 "book": '<svg class="i" viewBox="0 0 24 24"><path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M8 7h7"/></svg>',
 "users": '<svg class="i" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14c2.8 0 5 2.2 5 5"/></svg>',
 "journal": '<svg class="i" viewBox="0 0 24 24"><path d="M5 4h11l3 3v13H5z"/><path d="M9 12h6M9 16h6M9 8h3"/></svg>',
 "target": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
 "scale": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3v18M5 7h14M7 7l-3 7a3 3 0 006 0zM17 7l-3 7a3 3 0 006 0z"/></svg>',
 "chart": '<svg class="i" viewBox="0 0 24 24"><path d="M4 20V4M4 20h16"/><path d="M7 15l4-4 3 3 5-6"/></svg>',
 "grow": '<svg class="i" viewBox="0 0 24 24"><path d="M3 17l6-6 4 4 8-9"/><path d="M15 6h6v6"/></svg>',
 "search": '<svg class="i" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/></svg>',
 "bars": '<svg class="i" viewBox="0 0 24 24"><path d="M5 20v-6M10 20V9M15 20v-9M20 20V5"/></svg>',
 "mail": '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "pin": '<svg class="i" viewBox="0 0 24 24"><path d="M12 21s-7-6.3-7-11.5a7 7 0 0114 0C19 14.7 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
 "shield": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/></svg>',
 "dot": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.5"/></svg>',
 "cal": '<svg class="i" viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "rupee": '<svg class="i" viewBox="0 0 24 24"><path d="M7 5h10M7 9h10M7 5c5 0 7 1.5 7 4s-3 4-7 4l7 6"/></svg>',
}
from menu import menu_html  # the top menu lives in _build/menu.py
# Pages that also exist in Hindi under /hi/. The EN | हिंदी button switches between the two.
HI_PAGES = {"index.html", "tools.html", "holidays.html", "brokerage.html", "courses.html", "sip.html", "journal.html",
            "learn.html", "community.html", "contact.html", "game.html", "policies.html", "paper-trading.html", "account.html"}
def hil(h):
    """A link written for an English page, as seen from a page in /hi/."""
    if h.startswith(("http", "mailto:", "#", "../", "data:", "tel:")): return h
    return h if h.split("#")[0].split("?")[0] in HI_PAGES else "../" + h
RISK_HI = '''<section style="padding-top:20px;padding-bottom:64px"><div class="wrap"><div class="risk"><svg class="i" viewBox="0 0 24 24"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>
<div><b>जोखिम की सूचना।</b> Stock Market Guru Ji, SEBI में investment adviser या research analyst के रूप में रजिस्टर्ड नहीं है। इस वेबसाइट और हमारे चैनलों का सारा कंटेंट सिर्फ़ शिक्षा के लिए है। यह किसी भी शेयर को खरीदने, बेचने या रखने की सलाह नहीं है। शेयर और डेरिवेटिव (F&amp;O) ट्रेडिंग में नुकसान का बड़ा जोखिम है; SEBI की एक स्टडी के अनुसार, equity F&amp;O में लगभग 10 में से 9 ट्रेडर्स को नुकसान हुआ। निवेश से पहले किसी SEBI-रजिस्टर्ड सलाहकार से सलाह लें।</div></div></div></section>'''
RISK = '''<section style="padding-top:20px;padding-bottom:64px"><div class="wrap"><div class="risk"><svg class="i" viewBox="0 0 24 24"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>
<div><b>Risk disclosure.</b> Stock Market Guru Ji is not registered with SEBI as an investment adviser or research analyst. All content on this website and our channels is for educational purposes only and is not a recommendation to buy, sell or hold any security. Trading in securities and derivatives involves substantial risk of loss; according to a SEBI study, about 9 out of 10 individual traders in equity F&amp;O incurred net losses. Please consult a SEBI-registered adviser before investing.</div></div></div></section>'''

# Live chat (Tawk.to) is loaded by assets/chat.js

# Visitor counts: Cloudflare Web Analytics (no cookies). Snippet from the Cloudflare dashboard; the token is public.
ADSENSE = '''<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5138073262557902" crossorigin="anonymous"></script>'''
CF_BEACON = '''<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "6bc8cdb4bda94f87891571186d7daf40"}'></script><!-- End Cloudflare Web Analytics -->'''

FOOT_EN = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="brand" href="index.html" aria-label="Stock Market Guru Ji home">{MARK}</a>Learn · Trade · Grow<br>Stock market education for a better tomorrow.</div>
      <div><h4>Learn</h4><a href="courses.html">Courses</a><a href="sip.html">SIP calculator</a><a href="paper-trading.html">Paper trading</a><a href="tools.html">Trading tools</a><a href="journal.html">Trading journal</a><a href="game.html">Bubble game</a><a href="learn.html">Free learning</a><a href="glossary.html">Glossary A–Z</a><a href="market-recap.html">Daily market recap</a><a href="community.html">Community</a></div>
      <div><h4>Legal</h4><a href="policies.html#terms">Terms of Use</a><a href="policies.html#privacy">Privacy Policy</a><a href="policies.html#refund">Refund Policy</a><a href="policies.html#disclaimer">Disclaimer</a></div>
      <div><h4>Connect</h4><a href="contact.html">Contact us</a><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a><a href="https://www.youtube.com/@stockmarketguruji07">YouTube</a><a href="https://www.instagram.com/stockmarketguruji/">Instagram</a></div>
    </div>
    <div class="legal">© <span id="yr"></span> Stock Market Guru Ji, a brand of CMS Tech Services, Mohali. All rights reserved. For educational purposes only. Not investment advice.</div>
  </div>
</footer>'''
FOOT_HI = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="brand" href="./" aria-label="Stock Market Guru Ji home">{MARK}</a>सीखें · ट्रेड करें · आगे बढ़ें<br>बेहतर कल के लिए शेयर मार्केट की शिक्षा।</div>
      <div><h4>सीखें</h4><a href="courses.html">कोर्स</a><a href="sip.html">SIP कैलकुलेटर</a><a href="paper-trading.html">पेपर ट्रेडिंग</a><a href="tools.html">ट्रेडिंग टूल्स</a><a href="journal.html">ट्रेडिंग जर्नल</a><a href="game.html">बबल गेम</a><a href="learn.html">फ्री लर्निंग</a><a href="glossary.html">शब्दकोश A–Z</a><a href="market-recap.html">डेली मार्केट रिकैप</a><a href="community.html">कम्युनिटी</a></div>
      <div><h4>कानूनी</h4><a href="policies.html#terms">उपयोग की शर्तें</a><a href="policies.html#privacy">प्राइवेसी पॉलिसी</a><a href="policies.html#refund">रिफंड पॉलिसी</a><a href="policies.html#disclaimer">डिस्क्लेमर</a></div>
      <div><h4>जुड़ें</h4><a href="contact.html">संपर्क करें</a><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a><a href="https://www.youtube.com/@stockmarketguruji07">YouTube</a><a href="https://www.instagram.com/stockmarketguruji/">Instagram</a></div>
    </div>
    <div class="legal">© <span id="yr"></span> Stock Market Guru Ji, CMS Tech Services, मोहाली का ब्रांड। सर्वाधिकार सुरक्षित। सिर्फ़ शिक्षा के लिए। निवेश की सलाह नहीं।</div>
  </div>
</footer>'''

def page(fname, title, desc, body, active, lang="en", private=False):
    hi = lang == "hi"; P = "../" if hi else ""; L = hil if hi else (lambda h: h)
    links = menu_html(active, hi, L)
    SITE = "https://stockmarketguruji.co.in/"; slug = "" if fname == "index.html" else fname
    canon = SITE + ("hi/" if hi else "") + slug
    both = fname in HI_PAGES
    alt = (("../" + slug) or "../") if hi else (("hi/" + slug) if both else None)
    if hi and not slug: alt = "../"
    alt_attr = f' data-alt="{alt}"' if both else ""
    hreflang = (f'<link rel="alternate" hreflang="en" href="{SITE}{slug}">\n<link rel="alternate" hreflang="hi" href="{SITE}hi/{slug}">\n<link rel="alternate" hreflang="x-default" href="{SITE}{slug}">\n') if both else ""
    lbtn = (f'<a class="langbtn" href="{alt}" hreflang="en" lang="en" data-lang="en" aria-label="Read this page in English">EN</a>' if hi
            else f'<a class="langbtn" href="{alt or "hi/"}" hreflang="hi" lang="hi" data-lang="hi" aria-label="हिंदी में पढ़ें">हिंदी</a>')
    foot = FOOT_HI if hi else FOOT_EN
    # The account page is not for search engines, and carries no ads or chat scripts.
    ADS = '<meta name="robots" content="noindex">' if private else ADSENSE
    CHAT = "" if private else f'<script src="{P}assets/chat.js?v=1"></script>\n'
    html = f'''<!DOCTYPE html>
<html lang="{lang}"{alt_attr}>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1b33">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://stockmarketguruji.co.in/img/guruji-badge.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canon}">
{hreflang}<link rel="icon" href="{ICO}">
<link rel="stylesheet" href="{P}assets/site.css?v=25">
<title>{title}</title>
{ADS}
</head>
<body>

<nav>
  <div class="wrap">
    <a class="brand" href="{"./" if hi else "index.html"}" aria-label="Stock Market Guru Ji home">{MARK}</a>
    <div class="links" id="links">{links}</div>
    {lbtn}
    <button id="menuBtn" aria-label="Open menu"><svg class="i" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</nav>
{body}
{RISK_HI if hi else RISK}
{foot}
<script src="{P}assets/site.js?v=22"></script>
<script src="{P}assets/account.js?v=8"></script>
{CHAT}{CF_BEACON}
</body>
</html>
'''
    if hi: os.makedirs(os.path.join(OUT, "hi"), exist_ok=True)
    open(os.path.join(OUT, "hi", fname) if hi else os.path.join(OUT, fname), "w", encoding="utf-8", newline="\n").write(html)

def phead(kicker, h1, p, crumb, hi=False):
    return f'''<header class="phead"><span class="bgblob" style="background:#22c55e;bottom:-300px;left:-200px;opacity:.18"></span><div class="wrap intro" style="position:relative">
  <div class="crumbs"><a href="{"./" if hi else "index.html"}">{"होम" if hi else "Home"}</a> / {crumb}</div><div class="kicker">{kicker}</div><h1>{h1}</h1><p>{p}</p></div></header>'''

def card(icon, cls, h, p, link, label, badge=""):
    return f'<div class="card"><div class="ico {cls}">{I[icon]}</div><h3>{h}{badge}</h3><p>{p}</p><a class="more" href="{link}">{label} →</a></div>'

GAME_CSS = """<style>
.bg-wrap{max-width:900px;margin:0 auto}
.bg-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px}
.bg-target{font-weight:800;font-size:18px;color:var(--navy);background:#fff;border:2px solid #22c55e;border-radius:14px;padding:8px 14px;transition:transform .2s,background .2s}
.bg-target.flash{transform:scale(1.08);background:#dcfce7}
.bg-stats{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.bg-stat{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:6px 12px;font-weight:800;color:var(--navy);font-size:16px;min-width:64px;text-align:center}
.bg-stat small{display:block;font-size:11px;font-weight:700;color:var(--muted);text-transform:uppercase;letter-spacing:.04em}
.bg-stage{position:relative;height:min(68vh,520px);border-radius:22px;overflow:hidden;background:radial-gradient(circle at 30% 20%,#1e3a8a,#0b1530 70%);touch-action:manipulation;user-select:none;-webkit-user-select:none;box-shadow:0 20px 50px -20px rgba(11,21,48,.6)}
.bub{position:absolute;left:0;top:0;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;color:#fff;cursor:pointer;line-height:1.1;padding:8px;box-sizing:border-box;will-change:transform;
 background:radial-gradient(circle at 30% 28%,rgba(255,255,255,.8),rgba(255,255,255,.15) 22%,var(--c) 62%);border:2px solid rgba(255,255,255,.55);box-shadow:inset -6px -8px 18px rgba(0,0,0,.25),0 6px 18px rgba(0,0,0,.25);text-shadow:0 1px 3px rgba(0,0,0,.6);overflow-wrap:normal;word-break:keep-all}
.bub.pop{animation:bpop .28s ease-out forwards;pointer-events:none}
.bub.bad{animation:bbad .35s ease-out forwards;pointer-events:none}
@keyframes bpop{to{opacity:0;scale:1.6;filter:blur(2px)}}
@keyframes bbad{30%{scale:1.1;background:#ef4444}to{opacity:0;scale:.4}}
.fx{position:absolute;font-weight:900;font-size:20px;pointer-events:none;animation:fxup .7s ease-out forwards;z-index:3}
.fx.g{color:#4ade80}.fx.r{color:#f87171}
@keyframes fxup{to{transform:translateY(-50px);opacity:0}}
.bg-over{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(11,21,48,.78);backdrop-filter:blur(3px);z-index:5;padding:16px}
.bg-over[hidden]{display:none}
.bg-card{background:#fff;border-radius:20px;padding:22px;max-width:420px;width:100%;text-align:center;max-height:100%;overflow:auto}
.bg-card h2{margin:0 0 6px;color:var(--navy)}.bg-card p{color:var(--muted);margin:6px 0}
.bg-card .big{font-size:46px;font-weight:900;color:#16a34a;margin:4px 0}
.bg-res{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:12px 0}
.bg-res div{background:#f8fafc;border-radius:12px;padding:8px;font-weight:800;color:var(--navy);font-size:18px}.bg-res small{display:block;font-size:11px;color:var(--muted);font-weight:700}
.bg-rules{text-align:left;font-size:15px;color:#334155;margin:10px 0 14px;padding-left:20px}.bg-rules li{margin:5px 0}
.bg-hud{position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(255,255,255,.15);z-index:2}
.bg-hud i{display:block;height:100%;width:100%;background:#22c55e}
@media (max-width:560px){.bg-stats .bg-stat{min-width:54px;padding:5px 8px;font-size:15px}.bg-target{font-size:16px;width:100%}
 .bg-bar.low{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.bg-bar.low .bg-stat{min-width:0;padding:5px 4px}.bg-bar.low small{font-size:9.5px}}
.bg-mute{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px;cursor:pointer;font-size:16px}
.bq{position:relative}
.bq-top{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:#16a34a;margin-bottom:6px}
.bq-top span:last-child{color:var(--muted)}
.bq-q{font-size:18px;font-weight:800;color:var(--navy);margin:2px 0 10px;line-height:1.3}
.bq-opts{display:grid;gap:7px}
.bq-opt{font:inherit;font-weight:700;font-size:15px;text-align:left;padding:9px 12px;border-radius:12px;border:1.5px solid #cbd5e1;background:#fff;color:var(--navy);cursor:pointer;transition:transform .12s,background .2s}
.bq-opt:hover:not(:disabled){transform:translateY(-1px);border-color:#22c55e}
.bq-opt:disabled{cursor:default}
.bq-opt.ok{background:#16a34a;border-color:#16a34a;color:#fff;animation:bqok .45s ease-out}
.bq-opt.no{background:#dc2626;border-color:#dc2626;color:#fff;animation:bqno .4s}
@keyframes bqok{40%{transform:scale(1.06)}}
@keyframes bqno{25%{transform:translateX(-6px)}50%{transform:translateX(6px)}75%{transform:translateX(-3px)}}
.bq-why{min-height:20px;font-size:13.5px;margin:8px 0 0 !important;color:var(--muted)}
.bq-wow{position:absolute;left:50%;top:38%;transform:translate(-50%,-50%);font-size:34px;font-weight:900;color:#16a34a;white-space:nowrap;pointer-events:none;z-index:4;text-shadow:0 2px 0 #fff,0 0 18px rgba(34,197,94,.7);animation:bqwow 1s ease-out forwards}
@keyframes bqwow{0%{opacity:0;transform:translate(-50%,-50%) scale(.3)}25%{opacity:1;transform:translate(-50%,-50%) scale(1.15)}60%{transform:translate(-50%,-50%) scale(1)}100%{opacity:0;transform:translate(-50%,-90%) scale(1)}}
.bq-conf{position:absolute;left:50%;top:40%;font-size:20px;pointer-events:none;z-index:3;animation:bqconf .9s ease-out forwards}
@keyframes bqconf{to{transform:translate(var(--dx),var(--dy)) rotate(var(--r));opacity:0}}
.bq-skip{background:none;border:0;color:var(--muted);font:inherit;font-size:12.5px;text-decoration:underline;cursor:pointer;margin-top:8px}
.bq-bonus{display:inline-block;margin:2px 0 4px;padding:4px 10px;border-radius:999px;background:#dcfce7;color:#15803d;font-weight:800;font-size:13px}
.gpanel .bq-q{color:#fff;font-size:16px;margin-bottom:8px}
.gpanel .bq-opt{background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.28);color:#fff;font-size:13.5px;padding:7px 10px}
.gpanel .bq-opt.ok{background:#16a34a;border-color:#4ade80}.gpanel .bq-opt.no{background:#dc2626;border-color:#f87171}
.gpanel .bq-why{color:#cbd5e1 !important;font-size:12.5px}.gpanel .bq-top{color:#4ade80}.gpanel .bq-top span:last-child{color:#94a3b8}
.gpanel .bq-wow{color:#4ade80;text-shadow:0 0 20px rgba(74,222,128,.8)}.gpanel .bq-skip{color:#94a3b8}
.gpanel .bq-bonus{background:rgba(74,222,128,.15);color:#86efac}
.gpanel #bgQuiz{padding:8px}.gpanel #bgQuiz .bg-card{padding:6px 8px}.gpanel .bq-top{margin-bottom:3px}.gpanel .bq-opts{gap:5px}.gpanel .bq-why{margin:5px 0 0 !important;min-height:0}.gpanel .bq-skip{margin-top:2px}
.gpanel #bgEnd{padding:8px}.gpanel #bgEnd .bg-card{padding:4px 8px}.gpanel #bgEnd h2{font-size:18px;margin:0}.gpanel #bgEnd .big{font-size:34px;margin:0;line-height:1.1}.gpanel #bgEnd .bg-res{margin:6px 0}.gpanel #bgEnd .bg-res div{padding:4px;font-size:15px}.gpanel #bgEnd p{margin:3px 0 !important;font-size:12.5px}.gpanel #bgEnd .bq-bonus{margin:0 4px 0 0;padding:2px 8px;font-size:12px}.gpanel #bgAgain{margin-top:4px !important;padding:9px}
</style>"""

GAME_JS = """<script>
(() => {
  const $ = id => document.getElementById(id);
  const stage = $("bgStage"), HI = document.documentElement.lang === "hi";
  const IDX = ["NIFTY 50", "BANKNIFTY", "FINNIFTY", "SENSEX", "MIDCPNIFTY", "BANKEX"];
  const STK = ["RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK", "SBIN", "ITC", "LT", "AXISBANK", "WIPRO", "MARUTI", "SUNPHARMA", "BHARTIARTL", "KOTAKBANK", "TITAN", "ASIANPAINT", "HCLTECH", "BAJFINANCE"];
  const OPT = { "NIFTY": [24000, 27000, 50], "BANKNIFTY": [52000, 60000, 100], "SENSEX": [80000, 88000, 100], "RELIANCE": [1300, 1600, 20], "TCS": [3000, 3600, 20], "INFY": [1400, 1800, 20], "SBIN": [800, 1000, 10], "HDFCBANK": [900, 1100, 10] };
  const CATS = [
    { k: "idx", name: "INDEX", hint: HI ? "जैसे NIFTY 50, SENSEX" : "like NIFTY 50, SENSEX", c: "#2563eb" },
    { k: "stk", name: "STOCKS", hint: HI ? "जैसे RELIANCE, TCS" : "like RELIANCE, TCS", c: "#7c3aed" },
    { k: "ce", name: "CALL (CE)", hint: HI ? "नाम के आख़िर में CE" : "names ending in CE", c: "#16a34a" },
    { k: "pe", name: "PUT (PE)", hint: HI ? "नाम के आख़िर में PE" : "names ending in PE", c: "#dc2626" }];
  const COLORS = ["#2563eb", "#7c3aed", "#0891b2", "#db2777", "#ea580c", "#16a34a", "#ca8a04", "#4f46e5"];
  const pick = a => a[Math.floor(Math.random() * a.length)];
  function label(k) {
    if (k === "idx") return pick(IDX);
    if (k === "stk") return pick(STK);
    const u = pick(Object.keys(OPT)), [lo, hi, st] = OPT[u];
    const strike = Math.round((lo + Math.random() * (hi - lo)) / st) * st;
    return u + " " + strike + " " + (k === "ce" ? "CE" : "PE");
  }
  const GAME = 60, SWITCH = 15;
  let bubbles = [], running = false, t0 = 0, last = 0, spawnAcc = 0, target = null, tIdx = -1, slot = 0;
  let ok = 0, bad = 0, miss = 0, streak = 0, bestStreak = 0, muted = localStorage.getItem("bg_mute") === "1", actx = null;
  function beep(good) {
    if (!good && navigator.vibrate) navigator.vibrate(60);
    if (muted) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      const o = actx.createOscillator(), g = actx.createGain(), n = actx.currentTime, up = Math.min(streak, 10) * 40;
      o.type = good ? "sine" : "square";
      o.frequency.setValueAtTime(good ? 520 + up : 160, n);
      if (good) o.frequency.exponentialRampToValueAtTime(1100 + up, n + .09);
      g.gain.setValueAtTime(good ? .16 : .07, n); g.gain.exponentialRampToValueAtTime(.001, n + (good ? .14 : .22));
      o.connect(g); g.connect(actx.destination); o.start(n); o.stop(n + .25);
    } catch (e) {}
  }
  function setTarget() {
    let i; do { i = Math.floor(Math.random() * CATS.length); } while (i === tIdx);
    tIdx = i; target = CATS[i];
    $("bgTarget").innerHTML = (HI ? 'सिर्फ़ ये फोड़ें: ' : 'Pop only: ') + '<b style="color:' + target.c + '">' + target.name + '</b> <small style="font-weight:600;color:var(--muted)">(' + target.hint + ')</small>';
    $("bgTarget").classList.add("flash"); setTimeout(() => $("bgTarget").classList.remove("flash"), 400);
  }
  function spawn(level) {
    const W = stage.clientWidth, H = stage.clientHeight;
    const k = Math.random() < .42 ? target.k : pick(CATS.filter(c => c.k !== target.k)).k;
    const txt = label(k), size = Math.round(Math.max(86, Math.min(120, W / 5)) + (txt.length > 12 ? 10 : 0));
    const el = document.createElement("div");
    el.className = "bub"; el.textContent = txt;
    el.style.width = el.style.height = size + "px";
    el.style.fontSize = (txt.length > 15 ? 12 : txt.indexOf(" ") < 0 && txt.length > 8 ? Math.max(11, Math.floor(size * 1.45 / txt.length)) : txt.length > 9 ? 13.5 : 15.5) + "px";
    el.style.setProperty("--c", pick(COLORS));
    let x = 12, tries = 0;
    do { x = Math.random() * Math.max(0, W - size - 24) + 12; tries++; }
    while (tries < 12 && bubbles.some(o => !o.dead && o.y > H - size * 1.2 && Math.abs(o.x - x) < (o.size + size) / 2 + 6));
    const b = { el, k, x, y: H + 10, size, vy: (55 + Math.random() * 45) * level, ph: Math.random() * 6.28, dead: false };
    el.style.transform = "translate(" + b.x + "px," + b.y + "px)";
    el.addEventListener("pointerdown", e => { e.preventDefault(); hit(b); });
    stage.appendChild(el); bubbles.push(b);
    let fs = parseFloat(el.style.fontSize);
    while (fs > 9 && (el.scrollWidth > el.clientWidth || el.scrollHeight > el.clientHeight)) { fs -= .5; el.style.fontSize = fs + "px"; }
  }
  function fx(b, txt, cls) {
    const f = document.createElement("div"); f.className = "fx " + cls; f.textContent = txt;
    f.style.left = (b.x + b.size / 2 - 14) + "px"; f.style.top = (b.y + b.size / 3) + "px";
    stage.appendChild(f); setTimeout(() => f.remove(), 700);
  }
  function hit(b) {
    if (!running || b.dead) return;
    b.dead = true;
    if (b.k === target.k) { ok++; streak++; bestStreak = Math.max(bestStreak, streak); b.el.classList.add("pop"); fx(b, streak >= 5 ? "+10 🔥" : "+10", "g"); beep(true); }
    else { bad++; streak = 0; b.el.classList.add("bad"); fx(b, "−5", "r"); beep(false); }
    setTimeout(() => b.el.remove(), 380); hud();
  }
  function hud() {
    $("bgOk").textContent = ok; $("bgBad").textContent = bad;
    $("bgAcc").textContent = ok + bad ? Math.round(ok * 100 / (ok + bad)) + "%" : "–";
    $("bgStreak").textContent = streak; $("bgPts").textContent = Math.max(0, ok * 10 - bad * 5);
  }
  function frame(ts) {
    if (!running) return;
    const dt = Math.min(.25, (ts - (last || ts)) / 1000); last = ts;
    const el = (ts - t0) / 1000, left = Math.max(0, GAME - el), level = 1 + el / 45;
    $("bgTime").textContent = Math.ceil(left) + "s"; $("bgBar").style.width = (left / GAME * 100) + "%";
    const sl = Math.floor(el / SWITCH); if (sl !== slot) { slot = sl; setTarget(); }
    spawnAcc += dt; const every = Math.max(.42, .85 - el / 120);
    while (spawnAcc > every) { spawnAcc -= every; spawn(level); }
    for (const b of bubbles) {
      if (b.dead) continue;
      b.y -= b.vy * dt; b.ph += dt * 2;
      b.el.style.transform = "translate(" + (b.x + Math.sin(b.ph) * 10) + "px," + b.y + "px)";
      if (b.y < -b.size) { b.dead = true; b.el.remove(); if (b.k === target.k) miss++; }
    }
    bubbles = bubbles.filter(b => !b.dead);
    if (left <= 0) return end();
    requestAnimationFrame(frame);
  }
  function start() {
    stage.querySelectorAll(".bub,.fx").forEach(e => e.remove()); bubbles = [];
    ok = bad = miss = streak = bestStreak = 0; tIdx = -1; slot = 0; setTarget(); hud();
    $("bgStart").hidden = true; $("bgEnd").hidden = true;
    running = true; t0 = performance.now(); last = 0; spawnAcc = .6;
    try { actx = actx || new (window.AudioContext || window.webkitAudioContext)(); actx.resume(); } catch (e) {}
    requestAnimationFrame(frame);
  }
  // ---- Bonus quiz after the game: 3 easy questions, +20 each ----
  const QUIZ = [
    ["How many companies are in the NIFTY 50?", ["50", "100", "30"], "As the name says: the 50 large companies on NSE."],
    ["SENSEX is the main index of which exchange?", ["BSE", "NSE", "MCX"], "SENSEX tracks 30 large companies on the BSE."],
    ["What does CE mean in an option name?", ["Call option", "Put option", "Cash entry"], "CE = Call (European). PE = Put."],
    ["What does PE mean in an option name?", ["Put option", "Profit earned", "Call option"], "PE = Put (European) option."],
    ["If the price goes up, which option usually gains?", ["Call (CE)", "Put (PE)", "Neither"], "A call gains when the price rises."],
    ["What is a stop loss for?", ["To limit your loss", "To double your profit", "To buy more shares"], "It closes the trade at a price you choose, so the loss stays small."],
    ["Normal NSE market hours are…", ["9:15 AM to 3:30 PM", "10 AM to 5 PM", "Open 24 hours"], "The equity market is open 9:15 AM to 3:30 PM, Monday to Friday."],
    ["A bull market means prices are mostly…", ["Rising", "Falling", "Not moving"], "Bull = up (a bull attacks upward). Bear = down."],
    ["A bear market means prices are mostly…", ["Falling", "Rising", "Fixed"], "Bear = down (a bear swipes downward)."],
    ["Who regulates the stock market in India?", ["SEBI", "RBI", "NSE"], "SEBI is the market regulator. RBI regulates banks."],
    ["To hold shares in India you need a…", ["Demat account", "Passport", "Credit card"], "Shares are kept in electronic form in a Demat account."],
    ["RELIANCE is a…", ["Stock", "Index", "Option"], "Reliance Industries is a single company: a stock."],
    ["BANKNIFTY is a…", ["Index", "Stock", "Bank account"], "Bank Nifty is an index of large bank stocks."],
    ["An IPO is when a company…", ["Sells shares to the public for the first time", "Closes its business", "Pays a dividend"], "IPO = Initial Public Offering."],
    ["A dividend is…", ["Part of profit paid to shareholders", "A trading fee", "A type of loan"], "Companies may share some profit with shareholders as dividend."],
    ["Diversification means…", ["Spreading money over many investments", "Putting all money in one stock", "Trading every day"], "Do not keep all your eggs in one basket."],
    ["SIP stands for…", ["Systematic Investment Plan", "Stock Index Price", "Share In Profit"], "A SIP invests a fixed amount at regular intervals."],
    ["A green candle means the price closed…", ["Higher than it opened", "Lower than it opened", "Market was shut"], "Green = close above open. Red = close below open."],
    ["Risk : reward of 1 : 2 means…", ["Risk ₹1 to aim for ₹2", "Risk ₹2 to aim for ₹1", "No risk at all"], "You aim to make twice what you risk."],
    ["Lot size is used when trading…", ["Futures and options", "Fixed deposits", "Gold coins"], "F&O contracts are traded in fixed lots set by the exchange."]
  ];
  const QUIZ_HI = [
    ["NIFTY 50 में कितनी कंपनियाँ होती हैं?", ["50", "100", "30"], "नाम से ही पता चलता है: NSE की 50 बड़ी कंपनियाँ।"],
    ["SENSEX किस एक्सचेंज का मुख्य इंडेक्स है?", ["BSE", "NSE", "MCX"], "SENSEX, BSE की 30 बड़ी कंपनियों को ट्रैक करता है।"],
    ["ऑप्शन के नाम में CE का मतलब क्या है?", ["Call ऑप्शन", "Put ऑप्शन", "Cash entry"], "CE = Call (European)। PE = Put।"],
    ["ऑप्शन के नाम में PE का मतलब क्या है?", ["Put ऑप्शन", "Profit earned", "Call ऑप्शन"], "PE = Put (European) ऑप्शन।"],
    ["भाव ऊपर जाए, तो आमतौर पर कौन-सा ऑप्शन बढ़ता है?", ["Call (CE)", "Put (PE)", "कोई नहीं"], "भाव बढ़ने पर Call ऑप्शन का भाव बढ़ता है।"],
    ["Stop loss किस लिए होता है?", ["नुकसान सीमित रखने के लिए", "मुनाफ़ा दोगुना करने के लिए", "और शेयर खरीदने के लिए"], "यह आपकी तय कीमत पर ट्रेड बंद कर देता है, ताकि नुकसान छोटा रहे।"],
    ["NSE में ट्रेडिंग का सामान्य समय क्या है?", ["सुबह 9:15 से दोपहर 3:30", "सुबह 10 से शाम 5", "24 घंटे"], "इक्विटी मार्केट सोमवार से शुक्रवार, 9:15 AM से 3:30 PM खुलता है।"],
    ["Bull market का मतलब है कि भाव ज़्यादातर…", ["बढ़ रहे हैं", "गिर रहे हैं", "एक जगह रुके हैं"], "Bull = ऊपर (बैल सींग ऊपर मारता है)। Bear = नीचे।"],
    ["Bear market का मतलब है कि भाव ज़्यादातर…", ["गिर रहे हैं", "बढ़ रहे हैं", "तय हैं"], "Bear = नीचे (भालू पंजा नीचे मारता है)।"],
    ["भारत में शेयर मार्केट को कौन रेगुलेट करता है?", ["SEBI", "RBI", "NSE"], "SEBI मार्केट का रेगुलेटर है। RBI बैंकों को रेगुलेट करता है।"],
    ["भारत में शेयर रखने के लिए आपको क्या चाहिए?", ["Demat अकाउंट", "पासपोर्ट", "क्रेडिट कार्ड"], "शेयर इलेक्ट्रॉनिक रूप में Demat अकाउंट में रहते हैं।"],
    ["RELIANCE क्या है?", ["एक स्टॉक", "एक इंडेक्स", "एक ऑप्शन"], "Reliance Industries एक कंपनी है, यानी एक स्टॉक।"],
    ["BANKNIFTY क्या है?", ["एक इंडेक्स", "एक स्टॉक", "एक बैंक अकाउंट"], "Bank Nifty बड़े बैंक शेयरों का इंडेक्स है।"],
    ["IPO का मतलब है कि कंपनी…", ["पहली बार जनता को शेयर बेच रही है", "अपना बिज़नेस बंद कर रही है", "डिविडेंड दे रही है"], "IPO = Initial Public Offering।"],
    ["Dividend क्या है?", ["मुनाफ़े का हिस्सा जो शेयरधारकों को मिलता है", "एक ट्रेडिंग फ़ीस", "एक तरह का लोन"], "कंपनियाँ मुनाफ़े का कुछ हिस्सा शेयरधारकों को डिविडेंड के रूप में दे सकती हैं।"],
    ["Diversification का मतलब है…", ["पैसा कई जगह बाँटकर लगाना", "सारा पैसा एक शेयर में लगाना", "रोज़ ट्रेड करना"], "सारे अंडे एक ही टोकरी में न रखें।"],
    ["SIP का पूरा नाम क्या है?", ["Systematic Investment Plan", "Stock Index Price", "Share In Profit"], "SIP में तय रकम हर महीने (या तय अंतराल पर) निवेश होती है।"],
    ["हरी (green) कैंडल का मतलब है कि भाव…", ["खुलने से ऊपर बंद हुआ", "खुलने से नीचे बंद हुआ", "मार्केट बंद था"], "Green = close, open से ऊपर। Red = close, open से नीचे।"],
    ["Risk : reward 1 : 2 का मतलब है…", ["₹1 का रिस्क, ₹2 का लक्ष्य", "₹2 का रिस्क, ₹1 का लक्ष्य", "कोई रिस्क नहीं"], "जितना रिस्क, उसका दोगुना कमाने का लक्ष्य।"],
    ["Lot size किसकी ट्रेडिंग में इस्तेमाल होता है?", ["Futures और options", "Fixed deposit", "सोने के सिक्के"], "F&O कॉन्ट्रैक्ट एक्सचेंज के तय लॉट में ट्रेड होते हैं।"]
  ];
  const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let quizBox = null;
  function wow(card) {
    const w = document.createElement("div"); w.className = "bq-wow"; w.textContent = pick(HI ? ["वाह! 🎉", "शाबाश! 🎯", "बिल्कुल सही! 🚀", "कमाल! 🔥", "सुपर! 🐂"] : ["WOW! 🎉", "Super! 🔥", "Correct! 🚀", "Shabaash! 🎯", "Bullseye! 🐂"]);
    card.appendChild(w); setTimeout(() => w.remove(), 1000);
    for (let i = 0; i < 14; i++) {
      const c = document.createElement("span"); c.className = "bq-conf"; c.textContent = pick(["🎉", "✨", "🟢", "📈", "⭐", "💚"]);
      const a = Math.random() * 6.28, d = 70 + Math.random() * 90;
      c.style.setProperty("--dx", Math.cos(a) * d + "px"); c.style.setProperty("--dy", Math.sin(a) * d - 30 + "px"); c.style.setProperty("--r", (Math.random() * 360 - 180) + "deg");
      card.appendChild(c); setTimeout(() => c.remove(), 950);
    }
    if (navigator.vibrate) navigator.vibrate([30, 40, 30]);
    if (!muted) try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      [660, 880, 1320].forEach((f, i) => { const o = actx.createOscillator(), g = actx.createGain(), n = actx.currentTime + i * .09;
        o.type = "triangle"; o.frequency.setValueAtTime(f, n); g.gain.setValueAtTime(.15, n); g.gain.exponentialRampToValueAtTime(.001, n + .18);
        o.connect(g); g.connect(actx.destination); o.start(n); o.stop(n + .2); });
    } catch (e) {}
  }
  function quiz(done) {
    if (!quizBox) {
      quizBox = document.createElement("div"); quizBox.className = "bg-over"; quizBox.id = "bgQuiz"; quizBox.hidden = true;
      quizBox.innerHTML = '<div class="bg-card bq"></div>'; stage.appendChild(quizBox);
    }
    const card = quizBox.firstChild, qs = shuf(HI ? QUIZ_HI : QUIZ).slice(0, 3);
    let i = 0, right = 0, gone = false;
    const finish = () => { if (gone) return; gone = true; quizBox.hidden = true; done(right); };
    const show = () => {
      if (i >= qs.length) return finish();
      const [q, opts, why] = qs[i];
      card.innerHTML = '<div class="bq-top"><span>' + (HI ? "🧠 बोनस क्विज़ · हर सही पर +20" : "🧠 Bonus quiz · +20 each") + '</span><span>' + (i + 1) + ' / ' + qs.length + '</span></div>' +
        '<div class="bq-q"></div><div class="bq-opts"></div><p class="bq-why"></p><button class="bq-skip" type="button">' + (HI ? "क्विज़ छोड़ें" : "Skip quiz") + '</button>';
      card.querySelector(".bq-q").textContent = q;
      card.querySelector(".bq-skip").onclick = finish;
      const box = card.querySelector(".bq-opts");
      shuf(opts).forEach(o => {
        const b = document.createElement("button"); b.type = "button"; b.className = "bq-opt"; b.textContent = o;
        b.onclick = () => {
          box.querySelectorAll("button").forEach(x => { x.disabled = true; if (x.textContent === opts[0]) x.classList.add("ok"); });
          const good = o === opts[0];
          if (good) { right++; wow(card); } else { b.classList.add("no"); beep(false); }
          card.querySelector(".bq-why").textContent = (good ? "✅ " : (HI ? "❌ सही जवाब: " : "❌ Answer: ") + opts[0] + ". ") + why;
          i++; setTimeout(show, good ? 1500 : 2600);
        };
        box.appendChild(b);
      });
    };
    quizBox.hidden = false; show();
  }
  function end() {
    running = false;
    stage.querySelectorAll(".bub,.fx").forEach(e => e.remove()); bubbles = [];
    quiz(right => result(right));
  }
  function result(qRight) {
    const acc = ok + bad ? Math.round(ok * 100 / (ok + bad)) : 0, bonus = qRight * 20, score = Math.max(0, ok * 10 - bad * 5) + bonus;
    const best = +localStorage.getItem("bg_best") || 0, nb = score > best;
    if (nb) localStorage.setItem("bg_best", score);
    $("bgScore").textContent = score;
    $("bgEndOk").textContent = ok; $("bgEndBad").textContent = bad; $("bgEndAcc").textContent = acc + "%";
    $("bgEndMsg").textContent = nb ? (HI ? "🏆 नया बेस्ट स्कोर!" : "🏆 New best score!") : (HI ? "बेस्ट स्कोर: " : "Best score: ") + best;
    $("bgEndTip").innerHTML = '<span class="bq-bonus">🧠 ' + (HI ? "क्विज़ " : "Quiz ") + qRight + ' / 3 · +' + bonus + '</span> ' + (HI ? "सबसे लंबी स्ट्रीक: " : "Longest streak: ") + bestStreak + (HI ? " · छूटे: " : " · Missed: ") + miss;
    $("bgEnd").hidden = false; $("bgBest").textContent = Math.max(best, score);
  }
  $("bgBest").textContent = +localStorage.getItem("bg_best") || 0;
  $("bgPlay").onclick = start; $("bgAgain").onclick = start;
  const mb = $("bgMute"), mu = () => { mb.textContent = muted ? "🔇" : "🔊"; }; mu();
  mb.onclick = () => { muted = !muted; localStorage.setItem("bg_mute", muted ? "1" : "0"); mu(); };
  document.addEventListener("visibilitychange", () => { if (document.hidden && running) end(); });
})();
</script>"""


SIPCALC = f'''<section class="wealth" id="sip-calculator">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Free SIP calculators</div><h2>See how small savings can grow</h2><p>Monthly SIP, one-time lump sum or a step-up SIP that grows every year. Move the sliders and watch it change.</p></div>
    <div class="cx" data-sipcalc>
      <div class="cx-tabs" role="tablist"><button data-m="sip" class="on" role="tab">SIP</button><button data-m="lump" role="tab">Lump sum</button><button data-m="step" role="tab">Step-up SIP</button></div>
      <div class="cx-grid">
        <div>
          <div class="cx-f" data-f="amt"><div class="cx-fl"><label for="cx-amt">Monthly investment</label><span class="cx-box">₹<input id="cx-amt" inputmode="decimal" value="5,000" aria-label="Monthly investment"><span></span></span></div><input type="range" min="500" max="100000" step="500" value="5000" aria-label="Monthly investment"></div>
          <div class="cx-f" data-f="step" hidden><div class="cx-fl"><label for="cx-step">Step-up every year</label><span class="cx-box"><input id="cx-step" inputmode="decimal" value="10" aria-label="Step-up every year"><span>%</span></span></div><input type="range" min="0" max="50" step="1" value="10" aria-label="Step-up every year"></div>
          <div class="cx-f" data-f="rate"><div class="cx-fl"><label for="cx-rate">Expected return a year</label><span class="cx-box"><input id="cx-rate" inputmode="decimal" value="12" aria-label="Expected return a year"><span>%</span></span></div><input type="range" min="1" max="30" step="0.5" value="12" aria-label="Expected return a year"></div>
          <div class="cx-f" data-f="yrs"><div class="cx-fl"><label for="cx-yrs">Time period</label><span class="cx-box"><input id="cx-yrs" inputmode="decimal" value="10" aria-label="Time period"><span> yrs</span></span></div><input type="range" min="1" max="40" step="1" value="10" aria-label="Time period"></div>
        </div>
        <div class="cx-res" aria-live="polite">
          <div class="cx-top">
            <svg class="cx-donut" viewBox="0 0 132 132" aria-hidden="true"><circle class="a" cx="66" cy="66" r="50"/><circle class="b" cx="66" cy="66" r="50" stroke-dasharray="0 400"/></svg>
            <div class="cx-total"><small>Estimated value</small><b>₹0</b><em></em></div>
          </div>
          <div class="cx-stats"><div><i style="background:#1d4ed8"></i>Invested<b data-o="inv"></b></div><div><i style="background:#22c55e"></i>Est. returns<b data-o="gain"></b></div><div>Total value<b data-o="tot"></b></div></div>
          <p class="cx-extra"></p>
          <svg class="cx-bars" viewBox="0 0 300 120" preserveAspectRatio="none" role="img" aria-label="Value at the end of each year"></svg>
          <div class="cx-cap"><span>Year 1</span><span>Year 10</span></div>
        </div>
      </div>
      <div class="cx-foot"><p class="cx-note">Illustration only. Returns are assumed, not promised; real market returns go up and down and can be negative. Not investment advice.</p><a class="btn primary cx-open" href="{J}#sip">Open full calculator with yearly table →</a></div>
    </div>
  </div>
</section>'''

# ---------------- HOME ----------------
home = f'''
{GAME_CSS}
<style>
.gpanel{{position:relative;padding:18px;border:0;border-radius:24px;color:#e2e8f0;
 background:linear-gradient(160deg,#13275c 0%,#0b1530 55%,#0a1a3a 100%);box-shadow:0 30px 70px -25px rgba(37,99,235,.65),0 0 0 1px rgba(255,255,255,.08) inset;isolation:isolate}}
.gpanel::before{{content:"";position:absolute;inset:-2px;border-radius:26px;z-index:-1;
 background:conic-gradient(from var(--ga,0deg),#22c55e,#3b82f6,#a855f7,#f59e0b,#22c55e);animation:gspin 6s linear infinite;filter:blur(1px);opacity:.9}}
.gpanel::after{{content:"";position:absolute;inset:0;border-radius:24px;z-index:-1;background:linear-gradient(160deg,#13275c 0%,#0b1530 55%,#0a1a3a 100%)}}
@property --ga{{syntax:"<angle>";inherits:false;initial-value:0deg}}
@keyframes gspin{{to{{--ga:360deg}}}}
.gpanel .ph{{margin-bottom:10px}}
.gpanel .ph b{{color:#fff;font-size:17px;letter-spacing:.02em;display:flex;align-items:center;gap:8px}}
.gpanel .ph b i{{font-style:normal;font-size:22px;display:inline-block;animation:gbob 1.6s ease-in-out infinite}}
@keyframes gbob{{50%{{transform:translateY(-4px) rotate(-8deg)}}}}
.gpanel .gfree{{background:linear-gradient(110deg,#fde68a 20%,#fff7d6 40%,#f59e0b 60%);background-size:250% 100%;animation:gshine 2.5s linear infinite;
 color:#3b2600;font-weight:900;font-size:11px;padding:4px 10px;border-radius:999px;letter-spacing:.06em;box-shadow:0 0 18px rgba(245,158,11,.55)}}
@keyframes gshine{{to{{background-position:-150% 0}}}}
.gpanel .bg-target{{display:block;font-size:15px;padding:8px 12px;margin:0 0 10px;color:#fff;background:rgba(34,197,94,.12);border:1.5px solid rgba(74,222,128,.7);box-shadow:0 0 18px rgba(34,197,94,.35)}}
.gpanel .bg-target small{{color:#a7f3d0 !important}}
.gpanel .bg-target b{{filter:brightness(1.7) saturate(1.2)}}
.gpanel .bg-card p,.gpanel .bg-card h2{{text-shadow:0 2px 10px rgba(11,21,48,.9)}}
.gpanel .bg-target.flash{{background:rgba(34,197,94,.35)}}
.gpanel .gtop{{margin-bottom:10px;gap:6px}}
.gpanel .bg-stat{{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12);color:#fff}}
.gpanel .bg-stat small{{color:#94a3b8}}
.gpanel .gtop .bg-stat{{padding:4px 10px;font-size:15px;min-width:58px}}
.gpanel .bg-mute{{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.15);color:#fff}}
.gpanel .bg-stage.mini{{height:310px;border-radius:18px;background:radial-gradient(circle at 50% 110%,#1d4ed8 0%,#0b1530 60%),#0b1530;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08),inset 0 -40px 60px -30px rgba(59,130,246,.5)}}
.gpanel .bg-over{{background:radial-gradient(circle at 50% 40%,rgba(11,21,48,.35),rgba(11,21,48,.85));backdrop-filter:none}}
.gpanel .bg-card{{background:transparent;padding:10px;color:#fff;position:relative;z-index:2}}
.gpanel .bg-card h2{{color:#fff;font-size:24px;line-height:1.15;margin-bottom:6px}}
.gpanel .bg-card h2 span{{background:linear-gradient(90deg,#4ade80,#60a5fa,#c084fc);-webkit-background-clip:text;background-clip:text;color:transparent}}
.gpanel .bg-card p{{color:#cbd5e1;font-size:14px}}
.gpanel .gplay{{display:inline-flex;align-items:center;justify-content:center;gap:8px;width:100%;margin-top:12px;padding:14px 18px;border:0;border-radius:14px;cursor:pointer;
 font:inherit;font-size:17px;font-weight:900;letter-spacing:.04em;color:#052e16;background:linear-gradient(135deg,#4ade80,#22c55e);box-shadow:0 0 0 0 rgba(74,222,128,.7);animation:gpulse 1.8s infinite}}
.gpanel .gplay:hover{{filter:brightness(1.08);transform:translateY(-1px)}}
@keyframes gpulse{{70%{{box-shadow:0 0 0 16px rgba(74,222,128,0)}}100%{{box-shadow:0 0 0 0 rgba(74,222,128,0)}}}}
.gpanel .gmeta{{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin-top:10px}}
.gpanel .gmeta span{{font-size:12px;font-weight:800;padding:4px 9px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);color:#e2e8f0}}
.gpanel .gmeta .p{{color:#4ade80}}.gpanel .gmeta .m{{color:#f87171}}
.gdemo{{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1}}
.gdemo b{{position:absolute;bottom:-90px;width:78px;height:78px;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-size:11.5px;font-weight:800;color:#fff;line-height:1.1;padding:6px;box-sizing:border-box;
 background:radial-gradient(circle at 30% 28%,rgba(255,255,255,.8),rgba(255,255,255,.15) 22%,var(--c) 62%);border:2px solid rgba(255,255,255,.5);opacity:.55;animation:gfloat 9s linear infinite;text-shadow:0 1px 3px rgba(0,0,0,.6)}}
@keyframes gfloat{{0%{{transform:translateY(0) translateX(0)}}50%{{transform:translateY(-220px) translateX(12px)}}100%{{transform:translateY(-440px) translateX(0)}}}}
.gpanel .bg-card .big{{color:#4ade80;font-size:44px;text-shadow:0 0 24px rgba(74,222,128,.6)}}
.gpanel .bg-res div{{background:rgba(255,255,255,.08);color:#fff}}.gpanel .bg-res small{{color:#94a3b8}}
.gpanel #bgEndMsg{{color:#fde68a !important}}.gpanel #bgEndTip{{color:#94a3b8}}
.gpanel .bg-bar.low{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:10px 0 0}}
.gpanel .bg-bar.low .bg-stat{{min-width:0;padding:5px 4px;font-size:15px}}.gpanel .bg-bar.low small{{font-size:9.5px}}
.gpanel .note{{color:#94a3b8;text-align:center;margin-top:10px}}
.gpanel .note a{{color:#60a5fa;font-weight:800}}
.gsticker{{position:absolute;top:-14px;left:-14px;z-index:6;background:#ef4444;color:#fff;font-weight:900;font-size:12px;padding:6px 10px;border-radius:12px;transform:rotate(-8deg);box-shadow:0 8px 20px rgba(239,68,68,.5);animation:gwig 2.4s ease-in-out infinite}}
@keyframes gwig{{0%,100%{{transform:rotate(-8deg)}}50%{{transform:rotate(-2deg) scale(1.06)}}}}
@media (max-width:860px){{.gsticker{{left:8px}}}}
@media (prefers-reduced-motion:reduce){{.gpanel::before,.gdemo b,.gplay,.gsticker,.gfree,.ph b i{{animation:none}}}}
</style>
<header class="hero dark" style="position:relative;overflow:hidden">
  <span class="bgblob" style="background:#2563eb;top:-260px;right:-160px;opacity:.25"></span><span class="bgblob" style="background:#22c55e;bottom:-300px;left:-200px;animation-delay:-6s;opacity:.18"></span>
  <div class="wrap" style="position:relative">
    <div class="intro">
      <span class="tag">STOCK MARKET GURU JI</span>
      <h1>Learn. Analyze.<br>Connect. <em>Grow.</em></h1>
      <p class="lead">Build your trading knowledge with practical courses, useful tools and a community of learners. Education first: no tips, no shortcuts.</p>
      <div class="ctas"><a class="btn go" href="learn.html">New here? Start free lessons</a><a class="btn line" href="tools.html">Explore tools</a></div>
      <div class="points"><span>{TICK}Beginner friendly</span><span>{TICK}Risk-first approach</span><span>{TICK}Hindi &amp; Punjabi</span></div>
    </div>
    <div class="panel gpanel">
      <span class="gsticker">🔥 Try it!</span>
      <div class="ph"><b><i>🎈</i> Market Bubble Pop</b><span class="gfree">NEW · FREE</span></div>
      <div class="bg-target" id="bgTarget">Pop only: <b>CALL (CE)</b></div>
      <div class="bg-stats gtop">
        <div class="bg-stat"><small>Score</small><span id="bgPts">0</span></div>
        <div class="bg-stat"><small>Time</small><span id="bgTime">60s</span></div>
        <div class="bg-stat"><small>Best</small><span id="bgBest">0</span></div>
        <button class="bg-mute" id="bgMute" type="button" aria-label="Sound on or off">🔊</button>
      </div>
      <div class="bg-stage mini" id="bgStage">
        <div class="bg-over" id="bgStart">
          <div class="gdemo" aria-hidden="true"><b style="left:4%;--c:#2563eb;animation-delay:0s">NIFTY 50</b><b style="left:26%;--c:#16a34a;animation-delay:-3s">NIFTY 25800 CE</b><b style="left:50%;--c:#7c3aed;animation-delay:-6s">RELIANCE</b><b style="left:72%;--c:#dc2626;animation-delay:-1.5s">BANKNIFTY 56000 PE</b><b style="left:38%;--c:#ea580c;animation-delay:-4.5s">SENSEX</b><b style="left:84%;--c:#0891b2;animation-delay:-7.5s">TCS</b></div>
          <div class="bg-card">
            <h2>Can you pop the <span>right bubbles?</span></h2>
            <p>Pop only <b>INDEX</b>, <b>STOCKS</b>, <b>CE</b> or <b>PE</b>, whichever the target says.</p>
            <button class="gplay" id="bgPlay" type="button">▶ PLAY NOW</button>
            <div class="gmeta"><span>⏱ 60 sec</span><span class="p">Right +10</span><span class="m">Wrong −5</span></div>
          </div>
        </div>
        <div class="bg-over" id="bgEnd" hidden><div class="bg-card">
          <h2>Time up!</h2><div class="big" id="bgScore">0</div>
          <div class="bg-res"><div><small>Right</small><span id="bgEndOk">0</span></div><div><small>Wrong</small><span id="bgEndBad">0</span></div><div><small>Accuracy</small><span id="bgEndAcc">0%</span></div></div>
          <p id="bgEndMsg" style="font-weight:800;color:var(--navy)"></p><p id="bgEndTip" style="font-size:13px"></p>
          <button class="btn primary" id="bgAgain" type="button" style="justify-content:center;cursor:pointer;width:100%;margin-top:6px">↻ Play again</button>
        </div></div>
        <div class="bg-hud"><i id="bgBar"></i></div>
      </div>
      <div class="bg-bar low">
        <div class="bg-stat"><small>✅ Right</small><span id="bgOk">0</span></div>
        <div class="bg-stat"><small>❌ Wrong</small><span id="bgBad">0</span></div>
        <div class="bg-stat"><small>🎯 Acc.</small><span id="bgAcc">–</span></div>
        <div class="bg-stat"><small>🔥 Streak</small><span id="bgStreak">0</span></div>
      </div>
      <div class="note"><a href="game.html">⛶ Play full screen</a> · Just for fun, not trade ideas</div>
    </div>
  </div>
</header>
{GAME_JS}

<section class="starthere">
  <div class="wrap">
    <div class="sh c"><div class="kicker">New to the market?</div><h2>Start here, one step at a time</h2><p>You do not need everything on this page. Follow these three steps in order.</p></div>
    <div class="grid3">
      <a class="card sh-step first" href="learn.html"><div class="ico">1</div><h3>Read the free lessons</h3><p>Short lessons on how the market works, candlesticks, options and risk. Free, no sign-up.</p><span class="go-l">Start lesson 1 →</span></a>
      <a class="card sh-step" href="tools.html"><div class="ico g">2</div><h3>Practise with free tools</h3><p>Use the position size and risk : reward calculators to plan a trade on paper before risking money.</p><span class="go-l">Open the tools →</span></a>
      <a class="card sh-step" href="courses.html"><div class="ico a">3</div><h3>Go deeper later</h3><p>When the basics feel easy, join the waitlist for a structured course.</p><span class="go-l">See courses →</span></a>
    </div>
  </div>
</section>

{SIPCALC}

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">Our learning ecosystem</div><h2>Everything you need to learn the market</h2><p>Start free, learn step by step and grow with a community of learners.</p></div>
    <div class="eco">
      <a href="courses.html"><div class="card"><div class="ico">{I["cap"]}</div><h3>Courses</h3><p>Structured lessons from the basics to options and risk management.</p><span class="go-l">Learn skills →</span></div></a>
      <a href="tools.html"><div class="card"><div class="ico g">{I["tool"]}</div><h3>Trading Tools</h3><p>Free journal and calculators to plan every trade before you take it.</p><span class="go-l">Analyze trades →</span></div></a>
      <a href="learn.html"><div class="card"><div class="ico a">{I["book"]}</div><h3>Free Learning</h3><p>Short, simple lessons on the concepts every trader must know.</p><span class="go-l">Start reading →</span></div></a>
      <a href="community.html"><div class="card"><div class="ico">{I["users"]}</div><h3>Community</h3><p>Daily learning videos and posts in Hindi and Punjabi.</p><span class="go-l">Connect →</span></div></a>
    </div>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">Featured courses</div><h2>Learn in a structured way</h2><p>No course is on sale yet. The first one opens soon: join the free waitlist and we will tell you the date and price first.</p></div>
    <div class="courses" data-courses="short"></div>
    <p style="margin:26px 0 0"><a class="btn ghost" href="courses.html">See all courses →</a></p>
  </div>
</section>

<section id="tools">
  <div class="wrap">
    <div class="sh"><div class="kicker">Popular trading tools</div><h2>Plan every trade before you take it</h2><p>Free calculators, a stock screener and analysis tools with no sign-up, and a Premium journal.</p></div>
    <div class="grid3">
      {card("grow","g","Paper Trading Terminal","Practise shares and options with virtual money on past NSE prices: charts, option chain, stop loss, target and margin.","paper-trading.html","Start practising",'<span class="badge">FREE · NEW</span>')}
      {card("journal","g","Trading Journal","Log every trade and see your P&amp;L, win rate, equity curve and the mistakes that cost you the most.","journal.html","See plans",'<span class="badge prem">PREMIUM · ₹49/mo</span>')}
      {card("target","","Position Size Calculator","Enter your capital and stop loss to find the right quantity, so no single trade risks more than you planned.",J+"#pos","Open the calculator",'<span class="badge">FREE</span>')}
      {card("scale","a","Risk : Reward &amp; Option P&amp;L","See exactly what you stand to gain or lose at your target and stop before you enter a trade.",J+"#rr","Open the calculator",'<span class="badge">FREE</span>')}
      {card("search","g","Stock Screener","Find NSE stocks near their 52-week high, 20-day breakouts, volume spikes, RSI extremes and more. End-of-day data.",J+"#scr","Open the screener",'<span class="badge">FREE · NEW</span>')}
      {card("target","a","Pivot Points &amp; CPR","Today's support, resistance and Central Pivot Range from yesterday's prices, in one tap.",J+"#piv","Open the tool",'<span class="badge">FREE · NEW</span>')}
      {card("chart","","Fibonacci, Expected Move &amp; ATR","Retracement levels, the likely range by expiry from IV, and a volatility-based stop loss.","tools.html","See all tools",'<span class="badge">FREE · NEW</span>')}
      {card("chart","g","Put Call Ratio (PCR)","NIFTY and BANKNIFTY PCR with a trend chart, open interest by strike and max pain, plus a PCR calculator. End-of-day data.",J+"#pcr","Open the PCR tool",'<span class="badge">FREE · NEW</span>')}
      {card("scale","g","IV &amp; Greeks Calculator","Find an option's implied volatility from its premium, plus delta, theta, vega and what happens if IV rises or falls.","iv-calculator.html","Open the calculator",'<span class="badge">FREE · NEW</span>')}
      {card("rupee","","Brokerage &amp; Charges","Brokerage, STT, exchange fee, GST and stamp duty on any trade, and your real net profit after costs.","brokerage.html","Open the calculator",'<span class="badge">FREE · NEW</span>')}
      {card("chart","","Daily Market Recap","How NIFTY and BANKNIFTY closed today, top gainers and losers, market breadth and PCR. Updated every weekday evening.","market-recap.html","See today's recap",'<span class="badge">FREE · NEW</span>')}
      {card("book","g","Glossary A–Z","OI, IV, theta, circuit, STT and more than 100 other market words, explained simply.","glossary.html","Open the glossary",'<span class="badge">FREE · NEW</span>')}
      {card("cal","a","Holidays &amp; Expiry Calendar","Is the market open today? NSE holidays and the next NIFTY, SENSEX and monthly expiry dates.","holidays.html","See the calendar",'<span class="badge">FREE · NEW</span>')}
      {card("target","g","Market Bubble Pop","A quick 60-second game: pop the INDEX, STOCK, CE or PE bubbles and beat your best score.","game.html","Play now",'<span class="badge">FREE GAME</span>')}
    </div>
    <p style="margin:26px 0 0"><a class="btn ghost" href="tools.html">Open the Tools Center →</a></p>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">Free learning</div><h2>Latest market education</h2><p>Short lessons you can read in a few minutes.</p></div>
    <div class="grid3">
      {card("cap","","Call and put options, simply explained","What an option really is, who pays the premium and where the risk sits.","learn.html#l-options","Read the lesson")}
      {card("target","g","Position sizing: the 1% rule","How to work out your quantity so one bad trade never hurts your account.","learn.html#l-sizing","Read the lesson")}
      {card("chart","a","How to read a candlestick","Open, high, low and close, and what the body and wicks tell you.","learn.html#l-candles","Read the lesson")}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">How to start</div><h2>A simple path for new traders</h2></div>
    <div class="steps">
      <div><h3>Learn the basics</h3><p>Start with our free lessons and daily videos on YouTube and Instagram.</p></div>
      <div><h3>Build your foundation</h3><p>Work through a course one module at a time.</p></div>
      <div><h3>Practise on paper</h3><p>Paper-trade first and record every trade in the journal.</p></div>
      <div><h3>Start small</h3><p>Go live with small capital, fixed risk and your own written rules.</p></div>
    </div>
  </div>
</section>

<section id="community" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Join our trading community</div><h2>Learn with us every day</h2><p>Free concepts, chart studies and market education in Hindi and Punjabi.</p></div>
    <div class="vids" data-videos></div>
    <div class="soc" data-social></div>
  </div>
</section>

<section id="about">
  <div class="wrap about">
    <div class="badge-wrap"><img class="badge-img" src="img/guruji-badge.jpg" width="1536" height="1024" alt="Stock Market Guru Ji: Learn, Trade, Grow. Stock market education for a better tomorrow." loading="lazy" decoding="async"></div>
    <div>
      <div class="kicker">About us</div>
      <h2>Trading is a skill. Learn it with clarity, discipline and confidence.</h2>
      <p>Stock Market Guru Ji is a stock market education platform dedicated to helping beginners and traders understand the financial markets.</p>
      <p>We simplify complex concepts like options trading, technical analysis, chart reading and risk management into practical, easy-to-understand lessons.</p>
      <p>Our goal is not to make you dependent on trading calls. It's to help you develop the knowledge, discipline and confidence to make your own informed trading decisions.</p>
      <h3 class="ab-h">What we believe</h3>
      <div class="vals">
        <div><b>Clarity</b><span>Complex market concepts explained in simple language.</span></div>
        <div><b>Discipline</b><span>Smart trading habits, proper rules and risk management come first.</span></div>
        <div><b>Transparency</b><span>Honest education, realistic expectations and no guaranteed-profit claims.</span></div>
      </div>
      <div class="mission"><span>Our mission</span>To make stock market education simple, practical and accessible so that every learner can develop a better understanding of the market.</div>
      <p class="motto">Learn the market. Respect the risk. Trade with discipline.</p>
    </div>
  </div>
</section>

<section id="faq" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">FAQ</div><h2>Frequently asked questions</h2></div>
    <div class="faq">
      <details><summary>Do you provide stock tips or trading calls?</summary><p>No. Our courses, lessons and tools are for education only. We do not recommend buying or selling any security.</p></details>
      <details><summary>I am a complete beginner. Is this for me?</summary><p>Yes. Start with the free lessons and tools, then move to a course when you are ready.</p></details>
      <details><summary>Are the tools really free?</summary><p>Yes. There is no fee, and the calculators and screener need no sign-up. Paper trading is free too, but you need to log in with Google. What you enter in the tools is saved only on your own device. Your paper trading is also saved in your account, and our team can see it to help you learn.</p></details>
      <details><summary>When will the courses launch?</summary><p>Options Trading Foundations opens first. The date is not fixed yet. Join the free waitlist on the courses page and we will tell you the date and the final price before enrollment opens.</p></details>
      <details><summary>What language are the lessons in?</summary><p>Simple Hindi with English trading terms. We also share learning content in Punjabi.</p></details>
      <details><summary>Can I get a refund?</summary><p>Trading Journal Premium (₹49 by UPI) is non-refundable. For courses, once they open, refunds are possible within 7 days under the conditions in our <a href="policies.html#refund" style="color:var(--blue)">Refund Policy</a>.</p></details>
    </div>
  </div>
</section>

<section style="padding-bottom:40px">
  <div class="wrap"><div class="cta">
    <h2>Start learning the right way</h2>
    <p>Build your foundation, protect your capital and trade with a plan.</p>
    <div class="ctas" style="justify-content:center"><a class="btn primary" href="learn.html">Start free lessons</a><a class="btn ghost" href="courses.html">Explore courses</a></div>
  </div></div>
</section>'''
page("index.html", "Stock Market Guru Ji | Learn. Analyze. Connect. Grow.",
     "Stock Market Guru Ji: stock market and options education, free trading tools, free lessons and a learning community. Education only, no investment advice.", home, "Home")

# ---------------- COURSES ----------------
courses = phead("Courses", "Courses that build real skill", "Step-by-step courses in simple Hindi, from your first trade to options and risk management. Education only.", "Courses") + f'''
<section style="padding-bottom:0">
  <div class="wrap">
    <div class="card launchbox">
      <div class="kicker">Launch status</div>
      <h2>No course is on sale yet</h2>
      <p><b>Options Trading Foundations</b> opens first. Its launch date is <b>not fixed yet</b>; the waitlist hears it first. The other three courses come after it.</p>
      <ol class="lsteps">
        <li><b>Join the waitlist.</b> Tap <b>Join waitlist</b> on a course below and fill in the short form. It is free.</li>
        <li><b>We contact you</b> with the launch date, the final price and what the course includes, before enrollment opens.</li>
        <li><b>You decide then.</b> We take no payment now, and joining the waitlist does not commit you to buy.</li>
      </ol>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="courses" data-courses="full"></div>
  </div>
</section>
<section class="soft" id="waitlist" style="scroll-margin-top:80px">
  <div class="wrap" style="max-width:620px">
    <form class="form card" id="wlForm" data-inbox data-topic="Course waitlist" data-ok="✓ You are on the waitlist. We will tell you the launch date and price before enrollment opens.">
      <div class="kicker">Free waitlist</div><h3 style="margin:0;color:var(--navy)">Join the course waitlist</h3>
      <p style="margin:0;color:var(--muted);font-size:14px">Tell us which course you want. We will contact you with the launch date and price before enrollment opens. No payment now.</p>
      <label>Course<select name="course"></select></label>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>WhatsApp number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" pattern="[+0-9 ()-]{10,16}" placeholder="optional if you give an email"></label>
      <label>Email<input name="email" type="email" autocomplete="email" placeholder="optional if you give a WhatsApp number"></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn go" type="submit" style="justify-content:center;cursor:pointer">Join the waitlist</button>
      <p class="cf-status" role="status"></p>
      <small>We use these details only to tell you about this course launch (<a href="policies.html#privacy">Privacy Policy</a>). Joining is free and does not commit you to buy.</small>
    </form>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">Every course includes</div><h2>Built for learning, not for tips</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">{I["cap"]}</div><h3>Video lessons</h3><p>Recorded, lesson-wise chapters you can watch at your own pace.</p></div>
      <div class="card"><div class="ico g">{I["book"]}</div><h3>Notes &amp; resources</h3><p>PDF notes and cheat sheets to revise the key ideas.</p></div>
      <div class="card"><div class="ico a">{I["target"]}</div><h3>Practice &amp; quizzes</h3><p>Short quizzes and paper-trading exercises after each module.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap faq">
    <div class="sh c"><div class="kicker">Questions</div><h2>About our courses</h2></div>
    <details><summary>When will the courses open?</summary><p>Options Trading Foundations opens first. Its date is not fixed yet, so we do not show one. Join the waitlist and we will tell you the date and the final price before enrollment opens. The other courses follow after it.</p></details>
    <details><summary>Do I pay anything now?</summary><p>No. Joining the waitlist is free and we take no payment until a course opens.</p></details>
    <details><summary>Do I need any experience?</summary><p>No. Stock Market for Beginners starts from zero. The options course explains the basics before moving on.</p></details>
    <details><summary>Will you tell me which stocks to buy?</summary><p>No. We teach concepts, risk management and how to build your own plan. We do not give buy or sell recommendations.</p></details>
  </div>
</section>'''
page("courses.html", "Courses | Stock Market Guru Ji", "Stock market, options, technical analysis and risk management courses in simple Hindi. Education only.", courses, "Courses")

# ---------------- SIP CALCULATOR ----------------
def faq(q, a): return f'<details><summary>{q}</summary><p>{a}</p></details>'
sip = phead("SIP Calculator", "SIP, Lump Sum &amp; Step-up SIP calculator", "See how a monthly SIP, a one-time investment or a SIP that grows every year could add up over time. Free, no sign-up.", "SIP Calculator") + SIPCALC + f"""
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">Three calculators</div><h2>Which one should I use?</h2></div>
    <div class="grid3">
      {card("grow","","SIP","You invest the same amount every month, for example ₹5,000. Good for building a habit from your monthly income.",J+"#sip","Full SIP calculator")}
      {card("grow","a","Lump sum","You invest one amount once, for example ₹1,00,000, and leave it to grow. Also shows how long it takes to double.",J+"#lump","Full lump sum calculator")}
      {card("grow","g","Step-up SIP","Your SIP goes up every year, for example by 10% as your salary rises. Usually builds much more than a fixed SIP.",J+"#step","Full step-up calculator")}
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">Good to know</div><h2>Questions about these calculators</h2></div>
    <div class="faq">
      {faq("How is the value worked out?", "Each monthly SIP is added at the start of the month and grows at the monthly rate that equals your yearly return. For example, 12% a year is about 0.95% a month. Some other calculators simply divide by 12 (1% a month), so they show slightly higher numbers.")}
      {faq("Is the return guaranteed?", "No. The return you enter is only an assumption. Real market returns change every year and can be negative. Use the result to understand the idea of compounding, not as a promise. This is not investment advice.")}
      {faq("What return should I enter?", "That depends on where you invest. It is safer to try a lower number too, and to compare. The full calculator in our app also shows what you get at half the return.")}
      {faq("Are taxes and charges included?", "No. Fund expenses, brokerage and taxes are not included, so the real amount you receive will be lower.")}
    </div>
  </div>
</section>"""
page("sip.html", "SIP, Lump Sum & Step-up SIP Calculator | Stock Market Guru Ji", "Free SIP, lump sum and step-up SIP calculator with sliders, chart and year-by-year growth. Illustration only, not investment advice.", sip, "SIP Calculator")

# ---------------- TRADING JOURNAL (PREMIUM) ----------------
journal = phead("Trading Journal · Premium", "Your trading journal, on your phone", "Log every trade and learn from your own numbers: P&amp;L, win rate, equity curve, calendar and the mistakes that cost you the most.", "Trading Journal") + f"""
<section>
  <div class="wrap">
    <div class="two" style="align-items:center">
      <div>
        <div class="kicker">What you get</div><h2>Know what is really working</h2>
        <ul class="ticks">
          <li>{TICK}<span>Add a trade in seconds: symbol, quantity, entry, exit, stop loss and charges</span></li>
          <li>{TICK}<span>Tag your setup and your mindset, and add notes</span></li>
          <li>{TICK}<span>Reports: net P&amp;L, win rate, profit factor, average R and an equity curve</span></li>
          <li>{TICK}<span>Monthly P&amp;L calendar, and P&amp;L by setup and by mindset</span></li>
          <li>{TICK}<span>Works offline and installs like an app</span></li>
          <li>{TICK}<span>Your trades are saved in your own account, linked to your Google email. Log in with the same email on your phone or computer and they open there</span></li>
          <li>{TICK}<span>Optional PIN lock, so nobody else can open your journal</span></li>
          <li>{TICK}<span>Download your trades as an Excel file with P&amp;L and totals, or as a CSV backup</span></li>
        </ul>
      </div>
      <div class="card price-card">
        <div class="kicker">Premium</div>
        <div class="price"><b>₹49</b> <span>/ month</span></div>
        <p>Full Trading Journal with all reports. The calculators stay free for everyone.</p>
        <a class="btn go" href="#pay">Get access · ₹49/month</a>
        <p class="member-link">Already a member? <a href="{J}#add">Open the journal →</a></p>
      </div>
    </div>
  </div>
</section>
<section class="soft" id="your-data">
  <div class="wrap">
    <div class="sh"><div class="kicker">Your data</div><h2>Your trades, on all your devices</h2>
      <p>Your trades are saved in your own account, linked to your Google email. Log in with the same email on your phone or computer (up to 2 devices) and the same journal opens there. No other member's login can open it. You can turn this off at any time and keep them on one device only.</p></div>
    <div class="grid3">
      <div class="card"><div class="ico">🔒</div><h3>Private</h3><p>We keep your trades only so that they open on your devices. We do not sell or share them, and we do not go through them unless you ask us for help.</p></div>
      <div class="card"><div class="ico g">📶</div><h3>Works offline</h3><p>Add and check trades without internet, even in a weak network.</p></div>
      <div class="card"><div class="ico a">⚡</div><h3>Fast and simple</h3><p>No password to remember. Add an optional PIN lock if you like.</p></div>
    </div>
    <div class="backup-box">
      <h3>⚠️ Keep a backup of your trades</h3>
      <p>With an access code only, or with saving in your account turned off, your trades live only on your phone. They can be lost if you:</p>
      <ul>
        <li>clear your browser's data or "site data"</li>
        <li>uninstall the app or the browser</li>
        <li>change your phone</li>
        <li>open the journal in a different browser (it will look empty there)</li>
      </ul>
      <p><b>Easy fix:</b> in the journal, tap <b>Download backup (CSV)</b> once a week. The file is saved on your phone; you can also keep a copy on Google Drive or WhatsApp yourself.</p>
      <p><b>New phone?</b> Download a backup on the old phone, ask us to move your code, then tap <b>Restore backup</b> on the new phone. All your trades come back. If you log in with Google and your trades are saved in your account, just log in on the new phone.</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">How it works</div><h2>Three simple steps</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">1</div><h3>Pay ₹49</h3><p>Scan our UPI QR below with GPay, PhonePe, Paytm or any UPI app.</p></div>
      <div class="card"><div class="ico g">2</div><h3>Send the form</h3><p>Fill in your name, WhatsApp number and the 12-digit UTR (transaction) number from your UPI app.</p></div>
      <div class="card"><div class="ico a">3</div><h3>Unlock</h3><p>We check the payment and send your access code on WhatsApp, usually within 24 hours. Enter it in the journal and start.</p></div>
    </div>
  </div>

  <div class="wrap" data-smg-login hidden><div class="smgpay"><p><b>New: no code needed.</b> Log in with Google, pay, and enter your UTR in your account. Premium opens by itself after we check the payment.</p><a class="btn primary" href="account.html">Log in and get Premium</a></div></div>
  <div class="wrap paygrid" id="pay">
    <div class="card qrcard">
      <div class="kicker">Step 1 · Pay ₹49</div>
      <img src="img/upi-qr.jpg" width="537" height="546" alt="UPI QR code for paying Stock Market Guru Ji">
      <div class="apps" aria-label="Pay with any UPI app"><img src="img/pay/gpay.svg" alt="Google Pay"><img src="img/pay/phonepe.svg" alt="PhonePe"><img src="img/pay/paytm.svg" alt="Paytm"><img src="img/pay/upi.svg" alt="UPI"></div><div class="apps-sub">and any other UPI app</div>
      <a class="btn ghost" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">Download QR</a>
    </div>
    <div class="payhow">
      <h3>How to pay</h3>
      <ol>
        <li><b>On a computer:</b> scan this QR with your phone's UPI app.</li>
        <li><b>On your phone:</b> tap <b>Download QR</b>, open your UPI app, tap <b>Scan</b> and choose the QR from your gallery.</li>
        <li>Enter the amount for your plan (₹49 for one month) and pay.</li>
        <li>Check that the name shown in your UPI app is ours before you pay.</li>
        <li>Copy the <b>12-digit UTR / transaction number</b> from the payment details, then fill in the form below.</li>
      </ol>
      <p class="paynote">Pay only through this QR. We will never ask for your UPI PIN, OTP or card details.</p>
    </div>
  </div>
  <div class="wrap" style="max-width:820px;margin-top:40px">
    <div class="card beforepay" id="before-you-pay">
      <div class="kicker">Read before you pay</div>
      <h3>What you get, and what we need</h3>
      <dl>
        <div><dt>Price</dt><dd>₹49 for 1 month (₹147 / ₹294 / ₹588 for 3 / 6 / 12 months), paid by UPI to our QR above. There is no card payment or payment gateway.</dd></div>
        <div><dt>Access delivery</dt><dd>We match your UTR with our bank statement and send an access code on WhatsApp, usually within 24 hours (Monday to Saturday, 10 AM to 6 PM IST).</dd></div>
        <div><dt>One phone</dt><dd>Each code works on one phone. Changing your phone? Contact us and we will move it.</dd></div>
        <div><dt>Refund</dt><dd><b>Non-refundable.</b> Nothing renews automatically, so there is nothing to cancel. If the code fails because of a problem on our side, we fix it.</dd></div>
        <div><dt>Details we ask for</dt><dd>Your name, WhatsApp number and UTR (email is optional). We use them only to check your payment, send your code and help you. We never ask for your UPI PIN, OTP or bank details.</dd></div>
        <div><dt>Support</dt><dd>Email <a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a> or use the <a href="contact.html">contact form</a>. We reply within 48 hours.</dd></div>
      </dl>
      <p class="bp-links"><a href="policies.html#refund">Refund Policy</a> · <a href="policies.html#privacy">Privacy Policy</a></p>
    </div>
  </div>
  <div class="wrap" id="get" style="max-width:620px;margin-top:28px;scroll-margin-top:90px">
    <form class="form card" id="accessForm" data-inbox data-wa data-topic="Trading Journal access (₹49/month)">
      <div class="kicker">Step 2 · Send the form</div><h3 style="margin:0;color:var(--navy)">Request your access code</h3>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>WhatsApp number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="[+0-9 ()-]{10,16}" placeholder="we send your code here on WhatsApp"></label>
      <label>Your email (optional)<input name="email" type="email" autocomplete="email"></label>
      <label>UTR / transaction number<input name="utr" inputmode="numeric" maxlength="22" placeholder="12-digit number from your UPI app"></label>
      <label>Plan<select name="plan"><option>1 month · ₹49</option><option>3 months · ₹147</option><option>6 months · ₹294</option><option>12 months · ₹588</option></select></label>
      <label>Anything else? (optional)<textarea name="message" rows="3" placeholder="For example: renewing my code"></textarea></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn go" type="submit" style="justify-content:center;cursor:pointer">Send request</button>
      <p class="cf-status" role="status"></p>
      <small>By sending this form you agree that the payment is non-refundable (<a href="policies.html#refund">Refund Policy</a>) and that we use these details only to send your code (<a href="policies.html#privacy">Privacy Policy</a>). Not paid yet? You can still send the form and we will help.</small>
    </form>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">Questions</div><h2>Before you subscribe</h2></div>
    <div class="faq">
      {faq("Where are my trades stored?", "On your own device and, when you log in with Google, also in your account on our server, so that they open on your other devices. You can turn saving in your account off in Backup &amp; settings; the copy on our server is then deleted. With an access code only, trades stay on that one phone, so download a backup (CSV) before you change it.")}
      {faq("What happens after one month?", "The journal locks again until you renew. Your trades are not deleted: they stay on your phone, and you can still download them as a backup. Renew and your code works again.")}
      {faq("Can I use one code on two devices?", "No. Each code works on one phone only, and keeps its trades on that phone. To use the journal on two devices with the same trades, log in with Google and add your code to your account.")}
      {faq("Are the calculators free?", "Yes. The position size, risk : reward, option P&amp;L and SIP calculators are free for everyone.")}
      {faq("Can I lock the journal with a PIN?", "Yes. In the journal, open Backup &amp; settings and set a 4 to 6 digit PIN. The journal then asks for it every time you open it. Forgot your PIN? Tap Forgot PIN and enter your access code to remove it; your trades stay safe. The free calculators never need a PIN.")}
      {faq("Can I get a refund?", "No. Payments for Trading Journal Premium are non-refundable, so please read the features above before you pay. Your access simply ends on its last date unless you renew; nothing renews automatically. If your code does not work because of a problem on our side, contact us and we will fix it. See our <a href=\"policies.html#refund\">Refund Policy</a>.")}
    {faq("Does the journal tell me what to trade?", "No. It is a record-keeping and review tool only. It does not give tips or recommend any trade.")}
    </div>
  </div>
</section>"""
page("journal.html", "Trading Journal (Premium) | Stock Market Guru Ji", "A trading journal on your phone: log trades, see P&L, win rate, equity curve and a mistakes report. Premium at ₹49 a month.", journal, "Trading Journal")

# ---------------- ACCOUNT ----------------
for _hi in (False, True):
    page("account.html", ("मेरा अकाउंट" if _hi else "My account") + " | Stock Market Guru Ji", "Log in to your Stock Market Guru Ji account.",
         phead("अकाउंट" if _hi else "Account", "मेरा अकाउंट" if _hi else "My account", "एक लॉगिन से पेपर ट्रेडिंग और ट्रेडिंग जर्नल Premium।" if _hi else "One login for paper trading and Trading Journal Premium.", "मेरा अकाउंट" if _hi else "My account", hi=_hi)
         + '<section class="acp"><div class="wrap" id="acct"></div></section>', "", "hi" if _hi else "en", private=True)

# ---------------- TOOLS ----------------
def tool(icon, cls, name, desc, link, steps, chip='<span class="chip free">Free</span>', hi=False):
    ol = "".join(f"<li>{s}</li>" for s in steps)
    btn = f'<a class="btn primary sm" href="{link}">{"टूल खोलें" if hi else "Open tool"}</a>' if link else ""
    return f'''<div class="card tool"><div class="ico {cls}">{I[icon]}</div><h3>{name}</h3><p>{desc}</p>
<div class="acts">{chip}{btn}</div><details class="how"><summary>{"कैसे इस्तेमाल करें" if hi else "How to use"}</summary><ol>{ol}</ol></details></div>'''

tools = phead("Trading Tools Center", "Free tools to plan every trade", "Calculators, a free stock screener, pivot points, Fibonacci, expected move and ATR stop loss. They work on your phone, with no sign-up.", "Trading Tools") + f'''
<section>
  <div class="wrap">
    <div class="tgroup"><h2>Practice</h2><p>Learn from mistakes without losing real money.</p>
      <div class="grid3">
        {tool("grow","g","Paper Trading Terminal","Practise NIFTY 50 shares and index options with virtual money. The market replays day by day on past NSE prices, at least 30 days old.","paper-trading.html",["Pick a share, or open F&amp;O for the option chain.","Enter the quantity, add a stop loss and target, and place the order.","Press Next day or Play and watch your P&amp;L."])}
      </div></div>
    <div class="tgroup"><h2>Calculators</h2><p>Know your risk before you enter.</p>
      <div class="grid3">
        {tool("target","","Position Size Calculator","Find the right quantity so a single trade never risks more than you planned.",J+"#pos",["Enter your capital and the % you are willing to risk (for example 1%).","Enter your entry price and stop loss.","Choose the index (NIFTY, BANKNIFTY, SENSEX...) and the lot size fills in. For stocks choose Stock / other. The tool shows your quantity, lots and the loss if the stop is hit."])}
        {tool("scale","a","Risk : Reward Calculator","See your potential loss and gain, and your risk : reward ratio, before you trade.",J+"#rr",["Choose the index and number of lots (Stock / other for shares).","Enter entry, stop loss and target.","See the ratio and the rupee risk and reward. Many traders avoid trades below 1 : 1.5."])}
        {tool("chart","g","Option P&amp;L Calculator","Estimate profit or loss on an option position at a given exit premium.",J+"#opt",["Choose the index or enter the lot size.","Enter the number of lots, buy premium and exit premium.","See the P&amp;L for the whole position."])}
        {tool("scale","g","IV &amp; Greeks Calculator","Find the implied volatility (IV) of any option from its premium, with delta, gamma, theta, vega and an IV change table.","iv-calculator.html",["Pick CALL or PUT and the index (the lot size fills in).","Enter spot, strike, premium and days to expiry.","See the IV, the Greeks per lot and the premium if IV moves ±2 or ±5."],'<span class="chip free">Free · New</span>')}
        {tool("rupee","","Brokerage &amp; Charges Calculator","See every charge on a trade (brokerage, STT, exchange fee, GST, stamp duty) and your real net profit.","brokerage.html",["Pick intraday, delivery, futures or options.","Enter buy price, sell price and quantity (or lots).","See each charge, the total, your net P&amp;L and the points needed to break even."],'<span class="chip free">Free · New</span>')}
      </div>
    </div>
    <div class="tgroup"><h2>More tools</h2><p>Planning your investments, or reviewing your own trades?</p>
      <div class="grid3">
        {tool("chart","","Daily Market Recap","How the market closed today: NIFTY and BANKNIFTY, top NIFTY 50 gainers and losers, market breadth, 52-week highs and lows, and PCR.","market-recap.html",["Open the page after 7:30 PM IST on a weekday.","See the index closes and the top movers.","Check breadth and PCR to understand the day."],'<span class="chip free">Free · New</span>')}
        {tool("book","g","Glossary A–Z","More than 100 stock market and option words explained in simple English, with Hindi meanings.","glossary.html",["Type a word in the search box, or tap a letter.","Read the meaning in English and Hindi.","Share the link to a single word with a friend."],'<span class="chip free">Free · New</span>')}
        {tool("cal","a","Market Holidays &amp; Expiry Calendar","Is the market open today? Upcoming NSE holidays and every NIFTY, SENSEX and monthly F&amp;O expiry date.","holidays.html",["See if the market is open today and the next trading day.","Check the next weekly and monthly expiry.","Scroll the month-by-month expiry table."],'<span class="chip free">Free · New</span>')}
        {tool("grow","g","SIP, Lump Sum &amp; Step-up SIP","Three investment calculators with sliders, charts and a year-by-year table.","sip.html",["Open the SIP Calculator page.","Pick SIP, Lump sum or Step-up SIP.","Move the sliders to see how the money could grow."])}
        {tool("journal","a","Trading Journal","Log every trade and see your P&amp;L, win rate, equity curve, calendar and mistakes report.","journal.html",["See the plan on the Trading Journal page.","Get your access code.","Unlock the journal on your phone."],'<span class="chip prem">Premium · ₹49/month</span>')}
        {tool("target","g","Market Bubble Pop (game)","A fun 60-second game. Pop only the INDEX, STOCK, CALL (CE) or PUT (PE) bubbles and beat your best score.","game.html",["Tap Start game.","Look at the target at the top, for example CALL (CE).","Pop only the matching bubbles. Right +10, wrong −5."],'<span class="chip free">Free game</span>')}
      </div>
    </div>
    <div class="tgroup"><h2>Screener &amp; analysis</h2><p>Study the market with end-of-day data and classic levels.</p>
      <div class="grid3">
        {tool("search","g","Stock Screener","Filter NSE stocks: near 52-week high, 20-day breakouts, volume spikes, RSI, 200 DMA and more. End-of-day data, updated every weekday evening.",J+"#scr",["Pick NIFTY 50, NIFTY 500 or all NSE stocks.","Tap ready-made scans such as 'Near 52-week high' or 'Volume 2x average'.","Tap a stock to see its 52-week range, DMAs, ATR and delivery %."])}
        {tool("target","a","Pivot Points &amp; CPR","Today's support, resistance and Central Pivot Range from yesterday's high, low and close. Classic, Fibonacci and Camarilla.",J+"#piv",["Type a stock name to fill yesterday's prices, or enter them yourself.","Pick the method.","See R1–R3, S1–S3 and the CPR, with a note on CPR width."])}
        {tool("chart","","Fibonacci Levels","Retracement (23.6% to 78.6%) and extension levels for any swing.",J+"#fib",["Enter the swing high and swing low.","Pick an up move or a down move.","See the levels; 50% and 61.8% are the most watched."])}
        {tool("grow","g","Expected Move","The likely range of a stock or index by expiry, from implied volatility (IV).",J+"#em",["Enter the price, IV % and days to expiry.","Add the strike step to round the levels (50 for NIFTY).","See the 1 SD (about 68%) and 2 SD (about 95%) range."])}
        {tool("scale","a","ATR Stop Loss","A volatility-based stop loss and quantity using the Average True Range.",J+"#atr",["Type a stock name to fill the price and ATR, or enter them yourself.","Choose the ATR multiple (1.5 is common) and your risk %.","See the stop loss, a 1 : 2 target and the quantity."])}
        {tool("chart","g","Put Call Ratio (PCR)","NIFTY, BANKNIFTY, FINNIFTY and MIDCPNIFTY PCR with a trend chart, open interest by strike and max pain. Plus a PCR calculator for any option chain.",J+"#pcr",["Pick the index to see its end-of-day PCR and what it usually means.","Check the PCR trend and the strikes with the highest put and call OI.","Or open the calculator and enter total put OI and call OI yourself."])}
      </div>
    </div>
    <p style="color:var(--muted);font-size:14px;margin:0">These tools are for learning and planning only. They do not recommend any trade. Calculator results depend on the numbers you enter. Screener and PCR data is end of day from NSE's public daily files, not live, and can be delayed or contain errors.</p>
  </div>
</section>'''
page("tools.html", "Trading Tools Center | Stock Market Guru Ji", "Free position size, risk : reward and option P&L calculators for traders. No sign-up.", tools, "Trading Tools")

# ---------------- FREE LEARNING ----------------
def lesson(lid, n, title, sub, body):
    return f'<details class="lesson" id="l-{lid}"><summary><span class="n">{n}</span><span><b>{title}</b><small>{sub}</small></span></summary><div class="lb">{body}</div></details>'

L = []
L.append(('<div class="cat">Market basics</div>', [
 lesson("market", 1, "What is the stock market?", "3 min read",
  "<p>A stock market is where shares of listed companies are bought and sold. In India the two main exchanges are the <b>NSE</b> and the <b>BSE</b>, and the market is regulated by <b>SEBI</b>.</p><p>To trade you need a trading account with a broker and a demat account, where your shares are held electronically. When you buy a share, you own a small part of that company.</p><p>Prices move because of supply and demand: news, results, the wider economy and the mood of traders all play a part.</p>"),
 lesson("orders", 2, "Order types: market, limit and stop loss", "4 min read",
  "<ul><li><b>Market order:</b> buys or sells immediately at the best available price. Fast, but the price is not guaranteed.</li><li><b>Limit order:</b> buys or sells only at your price or better. The price is controlled, but the order may not fill.</li><li><b>Stop-loss order:</b> becomes active when the price reaches your trigger level and is used to limit a loss.</li></ul><div class=\"ex\">Example: you buy at ₹200 and place a stop loss at ₹190. If the price falls to ₹190, your order is triggered to exit and cap the loss.</div><p>Always know where your stop loss is <i>before</i> you enter a trade.</p>"),
 lesson("candles", 3, "How to read a candlestick", "3 min read",
  "<p>Each candle shows four prices for a time period: <b>open, high, low and close</b>.</p><ul><li>A <b>green</b> (bullish) candle closes above where it opened.</li><li>A <b>red</b> (bearish) candle closes below where it opened.</li><li>The thick part is the <b>body</b> (open to close). The thin lines are the <b>wicks</b> (the high and low).</li></ul><p>Long wicks show that price went there but was pushed back. One candle alone means little: read candles together with the trend and key levels.</p>"),
 lesson("sr", 4, "Support and resistance", "3 min read",
  "<p><b>Support</b> is a price area where buying has stopped the price from falling before. <b>Resistance</b> is an area where selling has stopped the price from rising.</p><p>These are zones, not exact lines. When a level breaks clearly, old resistance often acts as new support, and the other way round.</p><div class=\"ex\">Tip: mark only the most obvious levels on a daily chart. Too many lines lead to confusion.</div>"),
]))
L.append(('<div class="cat">Options</div>', [
 lesson("options", 5, "Call and put options, simply explained", "4 min read",
  "<p>An option is a contract that gives the buyer the <b>right, but not the obligation</b>, to buy or sell something at a fixed price (the <b>strike</b>) on or before expiry.</p><ul><li>A <b>call</b> gains value when the price of the underlying goes up.</li><li>A <b>put</b> gains value when the price goes down.</li></ul><p>The buyer pays a <b>premium</b>. The most an option buyer can lose is that premium. The seller receives the premium but can face much larger losses, which is why option selling needs more capital and strict risk control.</p><p>Options lose time value as expiry gets closer. This is called <b>time decay</b>, and it works against the buyer.</p>"),
 lesson("lots", 6, "Lot size, premium and your real risk", "3 min read",
  "<p>Index and stock options trade in fixed <b>lots</b> set by the exchange, and lot sizes can change over time. Always check the current lot size before you trade.</p><div class=\"ex\">Example: if the lot size is 65 (NIFTY at the time of writing) and you buy one lot at a premium of ₹120, you pay 65 × 120 = ₹7,800. If the premium falls to ₹90, the loss is 65 × 30 = ₹1,950, plus charges.</div><p>Think in rupees, not in points. A small move in premium can be a big move in your account.</p>"),
]))
L.append(('<div class="cat">Risk &amp; psychology</div>', [
 lesson("sizing", 7, "Position sizing: the 1% rule", "3 min read",
  "<p>Many traders risk no more than <b>1% of their capital</b> on a single trade. That way a losing streak hurts, but it does not end your trading.</p><div class=\"ex\">Capital ₹1,00,000 → 1% risk = ₹1,000.<br>Entry ₹500, stop loss ₹480 → risk per share ₹20.<br>Quantity = ₹1,000 ÷ ₹20 = <b>50 shares</b>.</div><p>Our free <a href=\"tools.html\" style=\"color:var(--blue)\">Position Size Calculator</a> does this for you.</p>"),
 lesson("rr", 8, "Risk : reward and win rate", "3 min read",
  "<p>Risk : reward compares what you can lose with what you aim to make. Risking ₹10 to make ₹20 is <b>1 : 2</b>.</p><p>With 1 : 2, you only need to be right a little more than <b>1 in 3 trades</b> to break even, before charges. With 1 : 1, you need to be right more than half the time.</p><p>Good trades come from a good setup, a clear stop and a realistic target, not from hoping.</p>"),
 lesson("psych", 9, "Trading psychology: fear, greed and revenge", "4 min read",
  "<ul><li><b>FOMO:</b> jumping in late because the move has already started.</li><li><b>Greed:</b> moving your target or adding size without a plan.</li><li><b>Revenge trading:</b> trading again quickly to win back a loss.</li><li><b>Fear:</b> exiting good trades too early or skipping your setup.</li></ul><p>The fix is boring but it works: written rules, a fixed risk per trade, a daily loss limit and a journal. Our <a href=\"https://journal.stockmarketguruji.co.in/\" style=\"color:var(--blue)\">Trading Journal</a> shows how much each mindset has cost you.</p>"),
]))
lessons_html = "".join(cat + '<div class="lessons">' + "".join(ls) + "</div>" for cat, ls in L)
learn = phead("Free Learning", "Learn the basics, free", "Short, simple lessons on the concepts every trader should know. Tap a lesson to read it.", "Free Learning") + f'''
<section style="padding-top:40px">
  <div class="wrap">
    <p style="margin:0 0 18px"><a class="btn ghost" href="glossary.html">📖 Stock market glossary A–Z (100+ words) →</a></p>
    {lessons_html}
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Watch and learn</div><h2>Free videos every week</h2><p>Concepts, chart studies and market education on our channels.</p></div>
    <div class="soc" data-social></div>
  </div>
</section>'''
page("learn.html", "Free Learning | Stock Market Guru Ji", "Free lessons on the stock market, candlesticks, options, position sizing, risk : reward and trading psychology.", learn, "Free Learning")

# ---------------- COMMUNITY ----------------
community = phead("Guru Ji Community", "Learn together. Discuss openly. Grow responsibly.", "Join thousands of learners on our free YouTube and Instagram channels in Hindi and Punjabi.".replace("Join thousands of learners on", "Follow"), "Community") + f'''
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">Free community</div><h2>Follow us for daily learning</h2><p>New videos and posts on market concepts, chart studies and risk management.</p></div>
    <div class="vids" data-videos></div>
    <div class="soc" data-social></div>
  </div>
</section>
<section class="soft">
  <div class="wrap two">
    <div>
      <div class="kicker">Community guidelines</div><h2>Keep it helpful and safe</h2>
      <p style="color:var(--body)">Our community is a place to learn. To keep it that way, we ask everyone to follow a few simple rules.</p>
    </div>
    <div class="rules">
      <div><b>Education only</b><span>No buy or sell tips, calls or stock recommendations.</span></div>
      <div><b>No profit claims</b><span>No screenshots promising returns or "sure-shot" trades.</span></div>
      <div><b>Be respectful</b><span>No personal attacks, abuse or spam.</span></div>
      <div><b>Stay safe</b><span>Never share passwords, OTPs or money with anyone claiming to be from us.</span></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap two">
    <div>
      <div class="kicker">Coming later</div><h2>A members area on this website</h2>
      <p style="color:var(--body)">We are planning a members area where students can ask questions and discuss what they learn. We will announce it on our channels when it is ready.</p>
    </div>
    <ul class="plan-list">
      <li>{I["dot"]}Topic-wise discussions on options, charts and risk</li>
      <li>{I["dot"]}Questions and answers on course lessons</li>
      <li>{I["dot"]}Announcements for new lessons and courses</li>
      <li>{I["dot"]}Moderation to keep out spam and tips</li>
    </ul>
  </div>
</section>'''
page("community.html", "Community | Stock Market Guru Ji", "Join the Stock Market Guru Ji learning community on YouTube and Instagram in Hindi and Punjabi.", community, "Community")

# ---------------- CONTACT ----------------
contact = phead("Contact", "We'd love to hear from you", "Questions about a course, the tools or anything else? Send us a message.", "Contact") + f'''
<section>
  <div class="wrap two">
    <div>
      <h2 style="margin-top:0">Get in touch</h2>
      <div class="info">
        <div><span class="ico g">{I["mail"]}</span><span><b>Email</b><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a></span></div>
        <div><span class="ico">{I["users"]}</span><span><b>Business</b>Sachin Grover, CMS Tech Services</span></div>
        <div><span class="ico a">{I["pin"]}</span><span><b>Address</b>Mohali, Punjab 160059, India</span></div>
        <div><span class="ico g">{I["clock"]}</span><span><b>Support hours</b>Monday to Saturday, 10 AM to 6 PM IST. We reply within 48 hours.</span></div>
      </div>
      <p style="color:var(--muted);font-size:14px;margin-top:24px">{I["shield"].replace('class="i"','class="i" style="width:16px;height:16px;vertical-align:-3px;stroke:var(--green)"')} We will never ask for your password, OTP or trading account access.</p>
    </div>
    <form class="form card" id="contactForm" data-inbox>
      <h3 style="margin:0;color:var(--navy)">Send a message</h3>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>Your email<input name="email" type="email" autocomplete="email" placeholder="so we can reply"></label>
      <label>Phone (optional)<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <label>Topic<select name="topic"><option>Course question</option><option>Course waitlist</option><option>Trading tools</option><option>Business enquiry</option><option>Other</option></select></label>
      <label>Message<textarea name="message" rows="5" required></textarea></label>
      <button class="btn primary" type="submit" style="justify-content:center;cursor:pointer">Send message</button>
      <p class="cf-status" role="status"></p>
      <small id="cfNote">This opens your email app with your message ready to send.</small>
    </form>
  </div>
</section>'''
page("contact.html", "Contact | Stock Market Guru Ji", "Contact Stock Market Guru Ji (CMS Tech Services, Mohali) by email.", contact, "Contact")
# ---------------- BUBBLE GAME ----------------
game = phead("Market Bubble Pop", "Pop the right bubbles", "A quick 60-second game to learn market words. Pop only the bubbles that match the target: INDEX, STOCKS, CALL (CE) or PUT (PE).", "Bubble Game") + f"""
{GAME_CSS}
<section style="padding-top:28px">
  <div class="wrap bg-wrap">
    <div class="bg-bar">
      <div class="bg-target" id="bgTarget">Pop only: <b>…</b></div>
      <div class="bg-stats">
        <div class="bg-stat"><small>Score</small><span id="bgPts">0</span></div>
        <div class="bg-stat"><small>Time</small><span id="bgTime">60s</span></div>
        <div class="bg-stat"><small>Best</small><span id="bgBest">0</span></div>
        <button class="bg-mute" id="bgMute" type="button" aria-label="Sound on or off">🔊</button>
      </div>
    </div>
    <div class="bg-stage" id="bgStage">
      <div class="bg-over" id="bgStart"><div class="bg-card">
        <h2>🎈 Market Bubble Pop</h2>
        <ol class="bg-rules">
          <li>Bubbles float up with names like <b>NIFTY 50</b>, <b>RELIANCE</b>, <b>NIFTY 25800 CE</b> or <b>BANKNIFTY 56000 PE</b>.</li>
          <li>Tap only the bubbles that match the <b>target</b> shown above. The target changes every 15 seconds.</li>
          <li>Right pop +10, wrong pop −5. Bubbles get faster over time.</li>
        </ol>
        <button class="btn primary" id="bgPlay" type="button" style="justify-content:center;cursor:pointer;width:100%">▶ Start game</button>
      </div></div>
      <div class="bg-over" id="bgEnd" hidden><div class="bg-card">
        <h2>Time up!</h2><p>Your score</p><div class="big" id="bgScore">0</div>
        <div class="bg-res"><div><small>Correct</small><span id="bgEndOk">0</span></div><div><small>Wrong</small><span id="bgEndBad">0</span></div><div><small>Accuracy</small><span id="bgEndAcc">0%</span></div></div>
        <p id="bgEndMsg" style="font-weight:800;color:var(--navy)"></p><p id="bgEndTip"></p>
        <button class="btn primary" id="bgAgain" type="button" style="justify-content:center;cursor:pointer;width:100%;margin-top:10px">↻ Play again</button>
      </div></div>
      <div class="bg-hud"><i id="bgBar"></i></div>
    </div>
    <div class="bg-bar low" style="margin-top:12px;justify-content:center">
      <div class="bg-stat"><small>✅ Right</small><span id="bgOk">0</span></div>
      <div class="bg-stat"><small>❌ Wrong</small><span id="bgBad">0</span></div>
      <div class="bg-stat"><small>🎯 Acc.</small><span id="bgAcc">–</span></div>
      <div class="bg-stat"><small>🔥 Streak</small><span id="bgStreak">0</span></div>
    </div>
    <p style="color:var(--muted);font-size:14px;text-align:center;margin:18px 0 0">Just for fun and for learning market words. Names and strikes are random and are not trade ideas. <a href="learn.html">Free Learning →</a></p>
  </div>
</section>
{GAME_JS}"""
page("game.html", "Market Bubble Pop Game | Stock Market Guru Ji", "A free 60-second bubble game: pop INDEX, STOCK, CALL (CE) or PUT (PE) bubbles and learn market words.", game, "Bubble Game")

# ---------------- HOLIDAYS & EXPIRY CALENDAR ----------------
HOL_CSS = """<style>
.mk-now{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.mk-dot{width:16px;height:16px;border-radius:50%;flex:none;box-shadow:0 0 0 6px rgba(0,0,0,.05)}
.mk-dot.open{background:#22c55e;box-shadow:0 0 0 6px rgba(34,197,94,.18)}.mk-dot.shut{background:#ef4444;box-shadow:0 0 0 6px rgba(239,68,68,.15)}.mk-dot.pre{background:#f59e0b;box-shadow:0 0 0 6px rgba(245,158,11,.18)}
.mk-now h2{margin:0;font-size:clamp(20px,2.6vw,28px);color:var(--navy)}.mk-now p{margin:4px 0 0;color:var(--muted)}
.ex-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:18px}
.ex-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:14px 16px}
.ex-card small{display:block;font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.ex-card b{display:block;font-size:20px;color:var(--navy);margin:4px 0 2px}.ex-card span{font-size:13px;color:#16a34a;font-weight:700}
.ex-card span.far{color:var(--muted)}
.cal-tbl{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;font-size:14.5px}
.cal-tbl th,.cal-tbl td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.cal-tbl th{background:#0b1b33;color:#fff;font-size:13px;font-weight:700}
.cal-tbl td.m{font-weight:800;color:var(--navy);white-space:nowrap}
.cal-tbl .sh{color:#b45309;font-weight:700}.cal-tbl .past{color:#94a3b8;text-decoration:line-through}
.tblwrap{overflow-x:auto;border:1px solid var(--line);border-radius:14px}
.hol-note{border:1.5px solid #fcd34d;background:#fffbeb;border-radius:14px;padding:14px 16px;margin-top:14px;font-size:14.5px}
</style>"""
holidays_body = phead("Market Calendar", "Stock market holidays &amp; F&amp;O expiry calendar", "Is the market open today? Upcoming NSE and BSE holidays, and every NIFTY, SENSEX and monthly F&amp;O expiry date, in one place.", "Holidays &amp; Expiry") + HOL_CSS + """
<section>
  <div class="wrap">
    <div class="card"><div class="mk-now"><i class="mk-dot" id="mkDot"></i><div><h2 id="mkHead">Checking…</h2><p id="mkSub"></p></div></div></div>
    <div class="ex-cards" id="exCards"></div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">Expiry calendar</div><h2>F&amp;O expiry dates, month by month</h2>
      <p>NSE contracts expire on <b>Tuesday</b> and BSE contracts on <b>Thursday</b>. If that day is a holiday, the expiry moves to the trading day before it (shown in <span style="color:#b45309;font-weight:700">orange</span>).</p></div>
    <div class="tblwrap"><table class="cal-tbl"><thead><tr><th>Month</th><th>NIFTY weekly (Tue)</th><th>NSE monthly (last Tue)<br><small style="font-weight:500">BANKNIFTY, FINNIFTY, MIDCPNIFTY, stocks</small></th><th>SENSEX weekly (Thu)</th><th>BSE monthly (last Thu)<br><small style="font-weight:500">BANKEX</small></th></tr></thead><tbody id="exTbl"></tbody></table></div>
    <div class="hol-note" id="calNote"></div>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">Trading holidays</div><h2>Upcoming market holidays</h2><p>Weekday holidays when NSE and BSE are closed for equity and F&amp;O. Saturdays and Sundays are always closed.</p></div>
    <div class="tblwrap"><table class="cal-tbl"><thead><tr><th>Date</th><th>Day</th><th>Holiday</th></tr></thead><tbody id="holTbl"></tbody></table></div>
    <div class="faq" style="margin-top:26px">
      <details><summary>What are the stock market timings?</summary><p>Equity and F&amp;O trade from 9:15 AM to 3:30 PM IST, Monday to Friday. The pre-open session runs from 9:00 AM to 9:15 AM.</p></details>
      <details><summary>What happens to expiry if it falls on a holiday?</summary><p>The contract expires on the previous trading day. For example, if a Tuesday is a holiday, NIFTY expires on the Monday before it.</p></details>
      <details><summary>Which indices have weekly expiry?</summary><p>Only NIFTY 50 on NSE (every Tuesday) and SENSEX on BSE (every Thursday). BANKNIFTY, FINNIFTY, MIDCPNIFTY, BANKEX and stock F&amp;O expire once a month.</p></details>
      <details><summary>What is Muhurat trading?</summary><p>A special one-hour session on Diwali (Laxmi Pujan). The exchange announces its exact time a few days before.</p></details>
    </div>
    <p style="color:var(--muted);font-size:13.5px;margin-top:18px">For information only. Dates follow the current exchange rules and holiday lists; exchanges can change them. Always confirm with the official NSE and BSE circulars before you trade.</p>
  </div>
</section>
<script>
(() => {
  // NSE/BSE weekday trading holidays (equity & F&O). Add the official list for a new year as soon as it is out.
  const HOL = {
    "2026-12-25": "Christmas",
    "2027-01-26": "Republic Day"
  };
  const HOL_HI = { "Christmas": "क्रिसमस", "Republic Day": "गणतंत्र दिवस" };
  const FINAL_UNTIL = "2026-12-31";   // holidays after this date are not final yet (2027 list not published)
  const HI = document.documentElement.lang === "hi", LOC = HI ? "hi-IN" : "en-IN", hname = k => HI ? (HOL_HI[HOL[k]] || HOL[k]) : HOL[k];
  const pad = n => String(n).padStart(2, "0"), key = d => d.getUTCFullYear() + "-" + pad(d.getUTCMonth() + 1) + "-" + pad(d.getUTCDate());
  const D = (y, m, d) => new Date(Date.UTC(y, m, d));
  const add = (d, n) => D(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate() + n);
  const nice = (d, o) => d.toLocaleDateString(LOC, Object.assign({ timeZone: "UTC", day: "numeric", month: "short" }, o || {}));
  const wd = d => d.toLocaleDateString(LOC, { timeZone: "UTC", weekday: "long" });
  const wds = d => d.toLocaleDateString(LOC, { timeZone: "UTC", weekday: "short" });
  const trading = d => d.getUTCDay() > 0 && d.getUTCDay() < 6 && !HOL[key(d)];
  const back = d => { while (!trading(d)) d = add(d, -1); return d; };
  const nextTrading = d => { d = add(d, 1); while (!trading(d)) d = add(d, 1); return d; };
  // "now" in IST
  const ist = new Date(Date.now() + 5.5 * 3600e3), today = D(ist.getUTCFullYear(), ist.getUTCMonth(), ist.getUTCDate()), mins = ist.getUTCHours() * 60 + ist.getUTCMinutes();
  const T = key(today), $ = id => document.getElementById(id);
  const nxt = () => wd(nextTrading(today)) + ", " + nice(nextTrading(today), { year: "numeric" });
  let head, sub, cls;
  if (!trading(today)) { head = HI ? "आज मार्केट बंद है" : "Market closed today";
    sub = HI ? (HOL[T] ? hname(T) + " की छुट्टी" : "वीकेंड") + "। अगला ट्रेडिंग दिन: " + nxt() + "।" : (HOL[T] ? HOL[T] + " holiday" : "Weekend") + ". Next trading day: " + nxt() + "."; cls = "shut"; }
  else if (mins < 540) { head = HI ? "आज मार्केट 9:15 AM पर खुलेगा" : "Market opens today at 9:15 AM"; sub = HI ? "प्री-ओपन 9:00 से 9:15 AM IST। ट्रेडिंग 9:15 AM से 3:30 PM।" : "Pre-open session 9:00 to 9:15 AM IST. Trading 9:15 AM to 3:30 PM."; cls = "pre"; }
  else if (mins < 555) { head = HI ? "प्री-ओपन सेशन चल रहा है" : "Pre-open session is on"; sub = HI ? "सामान्य ट्रेडिंग 9:15 AM IST से शुरू होगी।" : "Normal trading starts at 9:15 AM IST."; cls = "pre"; }
  else if (mins < 930) { head = HI ? "मार्केट अभी खुला है" : "Market is open now"; sub = HI ? "आज ट्रेडिंग का समय: 9:15 AM से 3:30 PM IST।" : "Trading hours today: 9:15 AM to 3:30 PM IST."; cls = "open"; }
  else { head = HI ? "आज का मार्केट बंद हो गया" : "Market closed for the day"; sub = HI ? "3:30 PM IST पर बंद हुआ। अगला ट्रेडिंग दिन: " + nxt() + "।" : "It closed at 3:30 PM IST. Next trading day: " + nxt() + "."; cls = "shut"; }
  $("mkDot").className = "mk-dot " + cls; $("mkHead").textContent = head; $("mkSub").textContent = sub;
  // expiries for 13 months from this month
  const days = (y, m, dow) => { const out = []; for (let d = D(y, m, 1); d.getUTCMonth() === m; d = add(d, 1)) if (d.getUTCDay() === dow) out.push(d); return out; };
  const done = d => key(d) < T || (key(d) === T && mins >= 930);
  const cell = list => list.map(([d, o]) => { const sh = key(d) !== key(o), c = done(d) ? "past" : sh ? "sh" : "";
    return '<span class="' + c + '"' + (sh ? ' title="' + (HI ? wd(o) + " " + nice(o) + " से खिसकी (छुट्टी)" : "Moved from " + wd(o) + " " + nice(o) + " (holiday)") + '"' : "") + ">" + nice(d) + (sh ? "*" : "") + "</span>"; }).join(", ");
  const rows = [], upcoming = { nw: null, nm: null, sw: null, bm: null };
  const first = (k, d) => { if (!upcoming[k] && !done(d)) upcoming[k] = d; };
  for (let i = 0; i < 13; i++) {
    const y = today.getUTCFullYear() + Math.floor((today.getUTCMonth() + i) / 12), m = (today.getUTCMonth() + i) % 12;
    const tue = days(y, m, 2).map(o => [back(o), o]), thu = days(y, m, 4).map(o => [back(o), o]);
    const lt = tue[tue.length - 1], lh = thu[thu.length - 1];
    tue.forEach(([d]) => first("nw", d)); thu.forEach(([d]) => first("sw", d)); first("nm", lt[0]); first("bm", lh[0]);
    rows.push("<tr><td class='m'>" + D(y, m, 1).toLocaleDateString(LOC, { timeZone: "UTC", month: "short", year: "numeric" }) + "</td><td>" + cell(tue) + "</td><td>" + cell([lt]) + "</td><td>" + cell(thu) + "</td><td>" + cell([lh]) + "</td></tr>");
  }
  $("exTbl").innerHTML = rows.join("");
  const left = d => { const n = Math.round((d - today) / 864e5); return n === 0 ? (HI ? "आज" : "Today") : n === 1 ? (HI ? "कल" : "Tomorrow") : (HI ? n + " दिन में" : "in " + n + " days"); };
  const L = HI ? [["अगली NIFTY वीकली एक्सपायरी", upcoming.nw], ["अगली NSE मंथली एक्सपायरी", upcoming.nm], ["अगली SENSEX वीकली एक्सपायरी", upcoming.sw], ["अगली BSE मंथली एक्सपायरी", upcoming.bm]]
               : [["Next NIFTY weekly expiry", upcoming.nw], ["Next NSE monthly expiry", upcoming.nm], ["Next SENSEX weekly expiry", upcoming.sw], ["Next BSE monthly expiry", upcoming.bm]];
  $("exCards").innerHTML = L.map(([t, d]) => '<div class="ex-card"><small>' + t + '</small><b>' + wds(d) + ", " + nice(d, { year: "numeric" }) + '</b><span class="' + (Math.round((d - today) / 864e5) > 2 ? "far" : "") + '">' + left(d) + "</span></div>").join("");
  // holiday table
  const hs = Object.keys(HOL).sort().filter(k => k >= T);
  $("holTbl").innerHTML = hs.length ? hs.map(k => { const d = D(+k.slice(0, 4), +k.slice(5, 7) - 1, +k.slice(8, 10));
    return "<tr><td class='m'>" + nice(d, { year: "numeric" }) + "</td><td>" + wd(d) + "</td><td>" + hname(k) + "</td></tr>"; }).join("")
    : "<tr><td colspan='3'>" + (HI ? "अभी हमारी लिस्ट में कोई आने वाली छुट्टी नहीं है।" : "No upcoming holidays in our list yet.") + "</td></tr>";
  const nextYear = +FINAL_UNTIL.slice(0, 4) + 1;
  $("calNote").innerHTML = T <= FINAL_UNTIL || Object.keys(HOL).some(k => k > FINAL_UNTIL)
    ? (HI ? "<b>" + nextYear + " के बारे में:</b> NSE और BSE ने अभी " + nextYear + " की आधिकारिक छुट्टियों की लिस्ट जारी नहीं की है (यह आमतौर पर दिसंबर के बीच या आख़िर में आती है)। " + nextYear + " की एक्सपायरी तारीख़ें हफ़्ते के दिन के नियम से दिखाई गई हैं; लिस्ट आने पर कुछ तारीख़ें पहले के दिन पर खिसक सकती हैं। 26 जनवरी (गणतंत्र दिवस) दिखाया गया है क्योंकि उस दिन मार्केट हर साल बंद रहता है। आधिकारिक लिस्ट आते ही हम यह पेज अपडेट करेंगे।"
          : "<b>Note on " + nextYear + ":</b> NSE and BSE have not published the official " + nextYear + " holiday list yet (it usually comes out in mid to late December). Expiry dates for " + nextYear + " follow the weekday rules and may move to an earlier day once the list is out. Republic Day (26 Jan) is shown because the market is closed on it every year. We will update this page as soon as the official list is published.")
    : (HI ? "छुट्टी के हिसाब से बदली तारीख़ें एक्सचेंज की आधिकारिक लिस्ट पर आधारित हैं।" : "Holiday-adjusted dates follow the official exchange holiday list.");
})();
</script>"""
page("holidays.html", "Stock Market Holidays & F&O Expiry Calendar (NSE, BSE) | Stock Market Guru Ji",
     "Is the stock market open today? Upcoming NSE and BSE trading holidays and every NIFTY weekly, SENSEX weekly and monthly F&O expiry date. Free and updated.", holidays_body, "Trading Tools")

# ---------------- BROKERAGE & CHARGES CALCULATOR ----------------
BRK_CSS = """<style>
.bk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start}
@media (max-width:860px){.bk{grid-template-columns:1fr}}
.bk .card{padding:20px}
.bk-seg{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;background:#eef2f7;padding:5px;border-radius:14px;margin-bottom:16px}
.bk-seg button{font:inherit;font-weight:700;font-size:14px;border:0;border-radius:10px;padding:9px 4px;background:transparent;color:var(--navy);cursor:pointer}
.bk-seg button.on{background:#fff;box-shadow:0 2px 8px rgba(15,23,42,.12);color:#16a34a}
.bk-row{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}
.bk label{display:block;font-size:13px;font-weight:700;color:var(--navy);margin-bottom:5px}
.bk input,.bk select{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:10px 12px;border:1.5px solid var(--line);border-radius:12px;background:#fff;color:var(--navy)}
.bk input:focus,.bk select:focus{outline:none;border-color:#22c55e}
.bk-hint{font-size:12.5px;color:var(--muted);margin:-6px 0 12px}
.bk-net{border-radius:16px;padding:16px;text-align:center;margin-bottom:14px;background:#f0fdf4;border:1.5px solid #86efac}
.bk-net.neg{background:#fef2f2;border-color:#fca5a5}
.bk-net small{display:block;font-size:12px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--muted)}
.bk-net b{display:block;font-size:34px;color:#15803d;margin:2px 0}.bk-net.neg b{color:#b91c1c}
.bk-net span{font-size:13.5px;color:var(--muted)}
.bk-tbl{width:100%;border-collapse:collapse;font-size:14.5px}
.bk-tbl td{padding:8px 4px;border-bottom:1px dashed var(--line)}.bk-tbl td:last-child{text-align:right;font-weight:700;color:var(--navy);white-space:nowrap}
.bk-tbl tr.tot td{border-bottom:0;border-top:2px solid var(--navy);font-weight:800;font-size:15.5px}
.bk-tbl small{color:var(--muted)}
.bk [hidden]{display:none !important}
.bk-be{margin-top:12px;font-size:14px;background:#eff6ff;border-radius:12px;padding:10px 12px;color:#1e3a8a}
</style>"""
brokerage_body = phead("Brokerage Calculator", "Brokerage &amp; charges calculator", "See every charge on a trade, from brokerage and STT to exchange fees, GST and stamp duty, and what you really keep after costs.", "Brokerage Calculator") + BRK_CSS + """
<section>
  <div class="wrap bk">
    <div class="card">
      <div class="bk-seg" id="bkSeg" role="tablist"><button data-s="intra" class="on">Intraday</button><button data-s="deliv">Delivery</button><button data-s="fut">Futures</button><button data-s="opt">Options</button></div>
      <div class="bk-row" id="bkLotRow" hidden>
        <div><label for="bkIdx">Index / lot size</label><select id="bkIdx"><option value="65">NIFTY · 65</option><option value="30">BANKNIFTY · 30</option><option value="60">FINNIFTY · 60</option><option value="120">MIDCPNIFTY · 120</option><option value="20">SENSEX · 20</option><option value="30">BANKEX · 30</option><option value="0">Stock / other</option></select></div>
        <div><label for="bkLots">Lots</label><input id="bkLots" inputmode="numeric" value="1"></div>
      </div>
      <div class="bk-row">
        <div><label for="bkBuy" id="bkBuyL">Buy price ₹</label><input id="bkBuy" inputmode="decimal" value="1000"></div>
        <div><label for="bkSell" id="bkSellL">Sell price ₹</label><input id="bkSell" inputmode="decimal" value="1010"></div>
      </div>
      <div class="bk-row">
        <div><label for="bkQty">Quantity</label><input id="bkQty" inputmode="numeric" value="100"></div>
        <div><label for="bkBm">Your brokerage</label><select id="bkBm"><option value="flat">Flat ₹ per order</option><option value="pct">% of value (with a max)</option><option value="zero">Zero brokerage</option></select></div>
      </div>
      <div class="bk-row" id="bkBrow">
        <div id="bkFlatBox"><label for="bkFlat">₹ per order</label><input id="bkFlat" inputmode="decimal" value="20"></div>
        <div id="bkPctBox" hidden><label for="bkPct">% of order value</label><input id="bkPct" inputmode="decimal" value="0.03"></div>
        <div id="bkCapBox" hidden><label for="bkCap">Max ₹ per order</label><input id="bkCap" inputmode="decimal" value="20"></div>
      </div>
      <div id="bkDpBox" hidden><label for="bkDp">DP charge on sell ₹ (per stock, per day)</label><input id="bkDp" inputmode="decimal" value="0">
        <p class="bk-hint" style="margin-top:6px">Charged by your broker and depository when you sell shares from your demat. Often ₹13 to ₹20 + GST. Check your broker's charge list.</p></div>
      <p class="bk-hint" id="bkSegHint"></p>
    </div>
    <div class="card" aria-live="polite">
      <div class="bk-net" id="bkNet"><small>Net profit after all charges</small><b>₹0</b><span></span></div>
      <table class="bk-tbl"><tbody id="bkTbl"></tbody></table>
      <div class="bk-be" id="bkBe"></div>
    </div>
  </div>
  <div class="wrap" style="max-width:860px;margin-top:30px">
    <div class="faq">
      <details><summary>Which charges are included?</summary><p>Brokerage (your broker's rate), Securities Transaction Tax (STT), exchange transaction charges (NSE rates, including the investor protection fund charge), SEBI turnover fee (₹10 per crore), stamp duty on the buy side, 18% GST on brokerage, exchange and SEBI charges, and the DP charge on delivery sells if you enter it.</p></details>
      <details><summary>What rates does this calculator use?</summary><p>STT: intraday 0.025% on sell; delivery 0.1% on buy and sell; futures 0.05% on sell; options 0.15% of premium on sell (futures and options rates from 1 April 2026). NSE exchange charges: equity 0.00307%, futures 0.00183%, options 0.03553% of premium. Stamp duty on buy: delivery 0.015%, intraday 0.003%, futures 0.002%, options 0.003%. Rates as of December 2026.</p></details>
      <details><summary>Why is my contract note slightly different?</summary><p>Brokers round some charges, some add small fees of their own, and BSE (SENSEX, BANKEX) exchange charges differ a little from NSE. Your broker's contract note is always the final word.</p></details>
      <details><summary>What does "points to break even" mean?</summary><p>How much the price has to move in your favour just to cover all the charges. Below that, a winning trade can still lose money.</p></details>
    </div>
    <p style="color:var(--muted);font-size:13.5px;margin-top:18px">For learning and planning only. Charges are estimates based on published rates, which can change. Not investment advice.</p>
  </div>
</section>
<script>
(() => {
  const $ = id => document.getElementById(id), HI = document.documentElement.lang === "hi";
  // rates in % (as of Dec 2026). stt: [buy, sell]; ex: exchange charge on turnover; stamp: on buy value.
  const R = {
    intra: { stt: [0, 0.025], ex: 0.00307, stamp: 0.003 },
    deliv: { stt: [0.1, 0.1], ex: 0.00307, stamp: 0.015 },
    fut:   { stt: [0, 0.05], ex: 0.00183, stamp: 0.002 },
    opt:   { stt: [0, 0.15], ex: 0.03553, stamp: 0.003 }
  };
  const HINT = HI ? {
    intra: "एक ही दिन में खरीदा और बेचा। STT बेचने पर 0.025%।",
    deliv: "शेयर रात भर या ज़्यादा दिन Demat में रखे। STT खरीद और बिक्री दोनों पर 0.1%।",
    fut: "Futures का भाव डालें। STT बेचने पर 0.05% (1 अप्रैल 2026 से)।",
    opt: "ऑप्शन का प्रीमियम डालें (strike नहीं)। STT बेचने वाले प्रीमियम पर 0.15% (1 अप्रैल 2026 से)।"
  } : {
    intra: "Bought and sold on the same day. STT 0.025% on the sell side.",
    deliv: "Shares held in your demat overnight or longer. STT 0.1% on both buy and sell.",
    fut: "Enter the futures prices. STT 0.05% on the sell side (from 1 April 2026).",
    opt: "Enter the option premium (not the strike). STT 0.15% of the sell premium (from 1 April 2026)."
  };
  const W = HI ? { loss: "सारे चार्ज के बाद शुद्ध नुकसान", gain: "सारे चार्ज के बाद शुद्ध मुनाफ़ा", gross: "कुल ", minus: " − चार्ज ", turn: "टर्नओवर", brk: "ब्रोकरेज", exch: "एक्सचेंज ट्रांज़ैक्शन चार्ज",
      sebi: "SEBI फ़ीस", stamp: "स्टांप ड्यूटी", buyside: "खरीद पर", dp: "DP चार्ज", gstin: "GST सहित", total: "कुल चार्ज",
      be: q => "ब्रेक-ईवन के लिए ज़रूरी पॉइंट: <b>" + q + "</b> प्रति शेयर/यूनिट।", share: p => " चार्ज आपके कुल मुनाफ़े का <b>" + p + "</b> ले लेते हैं।", noq: "Quantity डालें।",
      buy: "खरीद भाव ₹", sell: "बिक्री भाव ₹", buyP: "खरीद प्रीमियम ₹", sellP: "बिक्री प्रीमियम ₹" }
    : { loss: "Net loss after all charges", gain: "Net profit after all charges", gross: "Gross ", minus: " − charges ", turn: "Turnover", brk: "Brokerage", exch: "Exchange transaction charges",
      sebi: "SEBI fee", stamp: "Stamp duty", buyside: "buy side", dp: "DP charge", gstin: "incl. GST", total: "Total charges",
      be: q => "Points to break even: <b>" + q + "</b> per share/unit.", share: p => " Charges take <b>" + p + "</b> of your gross profit.", noq: "Enter a quantity.",
      buy: "Buy price ₹", sell: "Sell price ₹", buyP: "Buy premium ₹", sellP: "Sell premium ₹" };
  let seg = "intra";
  const num = id => { const v = parseFloat(String($(id).value).replace(/,/g, "")); return isNaN(v) ? 0 : v; };
  const rs = n => (n < 0 ? "−₹" : "₹") + Math.abs(n).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  function lotsToQty() { const lot = +$("bkIdx").value; if (lot > 0) $("bkQty").value = lot * Math.max(0, Math.round(num("bkLots"))); }
  function calc() {
    const r = R[seg], buy = num("bkBuy"), sell = num("bkSell"), qty = num("bkQty");
    const bv = buy * qty, sv = sell * qty, turn = bv + sv, bm = $("bkBm").value;
    const brk1 = v => bm === "zero" || v <= 0 ? 0 : bm === "flat" ? num("bkFlat") : Math.min(v * num("bkPct") / 100, num("bkCap") || Infinity);
    const brokerage = brk1(bv) + brk1(sv);
    const stt = bv * r.stt[0] / 100 + sv * r.stt[1] / 100;
    const exch = turn * r.ex / 100, sebi = turn * 10 / 1e7, stamp = bv * r.stamp / 100;
    const gst = 0.18 * (brokerage + exch + sebi);
    const dp = seg === "deliv" && sv > 0 ? num("bkDp") * 1.18 : 0;
    const total = brokerage + stt + exch + sebi + stamp + gst + dp, gross = sv - bv, net = gross - total;
    $("bkNet").className = "bk-net" + (net < 0 ? " neg" : "");
    $("bkNet").querySelector("small").textContent = net < 0 ? W.loss : W.gain;
    $("bkNet").querySelector("b").textContent = rs(net);
    $("bkNet").querySelector("span").textContent = W.gross + rs(gross) + W.minus + rs(total);
    const row = (t, v, n) => "<tr><td>" + t + (n ? " <small>" + n + "</small>" : "") + "</td><td>" + rs(v) + "</td></tr>";
    $("bkTbl").innerHTML = row(W.turn, turn) + row(W.brk, brokerage) + row("STT", stt) + row(W.exch, exch, "NSE") +
      row(W.sebi, sebi) + row(W.stamp, stamp, W.buyside) + row("GST", gst, "18%") + (seg === "deliv" ? row(W.dp, dp, W.gstin) : "") +
      '<tr class="tot"><td>' + W.total + "</td><td>" + rs(total) + "</td></tr>";
    $("bkBe").innerHTML = qty > 0 ? W.be((total / qty).toFixed(2)) + W.share(gross > 0 ? Math.round(total * 100 / gross) + "%" : "—") : W.noq;
  }
  function setSeg(s) {
    seg = s; document.querySelectorAll("#bkSeg button").forEach(b => b.classList.toggle("on", b.dataset.s === s));
    const fo = s === "fut" || s === "opt";
    $("bkLotRow").hidden = !fo; $("bkDpBox").hidden = s !== "deliv"; $("bkSegHint").textContent = HINT[s];
    $("bkBuyL").textContent = s === "opt" ? W.buyP : W.buy; $("bkSellL").textContent = s === "opt" ? W.sellP : W.sell;
    if (s === "opt") { $("bkBuy").value = 100; $("bkSell").value = 120; }
    else if (s === "fut") { $("bkBuy").value = 26000; $("bkSell").value = 26050; }
    else { $("bkBuy").value = 1000; $("bkSell").value = 1010; $("bkQty").value = 100; }
    if (fo) lotsToQty();
    calc();
  }
  function setBm() { const m = $("bkBm").value; $("bkFlatBox").hidden = m !== "flat"; $("bkPctBox").hidden = m !== "pct"; $("bkCapBox").hidden = m !== "pct"; $("bkBrow").hidden = m === "zero"; calc(); }
  $("bkSeg").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setSeg(b.dataset.s); });
  $("bkIdx").addEventListener("change", () => { lotsToQty(); calc(); }); $("bkLots").addEventListener("input", () => { lotsToQty(); calc(); });
  $("bkQty").addEventListener("input", () => { $("bkIdx").value = "0"; calc(); });
  $("bkBm").addEventListener("change", setBm);
  ["bkBuy", "bkSell", "bkFlat", "bkPct", "bkCap", "bkDp"].forEach(id => $(id).addEventListener("input", calc));
  setSeg("intra");
})();
</script>"""
page("brokerage.html", "Brokerage Calculator: STT, GST & All Charges (Intraday, Delivery, F&O) | Stock Market Guru Ji",
     "Free brokerage and charges calculator for intraday, delivery, futures and options: brokerage, STT, exchange charges, GST, stamp duty, net profit and breakeven. Updated for 2026 STT rates.", brokerage_body, "Trading Tools")

# ---------------- HINDI PAGES ----------------
for _f in ("hi.py", "hi2.py", "extra.py", "iv.py", "paper.py"):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), _f), encoding="utf-8").read())

# ---------------- SITEMAP + ROBOTS (for Google) ----------------
import datetime as _dt
_today = _dt.date.today().isoformat()
_pages = [("", "1.0", "weekly"), ("tools.html", "0.9", "weekly"), ("sip.html", "0.9", "monthly"), ("journal.html", "0.8", "monthly"),
          ("courses.html", "0.7", "monthly"), ("learn.html", "0.7", "weekly"), ("community.html", "0.5", "monthly"),
          ("contact.html", "0.5", "yearly"), ("game.html", "0.5", "monthly"), ("holidays.html", "0.8", "weekly"), ("brokerage.html", "0.8", "monthly"),
          ("policies.html", "0.3", "yearly"),
          ("hi/", "0.9", "weekly"), ("hi/tools.html", "0.8", "weekly"), ("hi/holidays.html", "0.8", "weekly"), ("hi/brokerage.html", "0.8", "monthly"),
          ("hi/courses.html", "0.6", "monthly"), ("hi/sip.html", "0.8", "monthly"), ("hi/journal.html", "0.7", "monthly"), ("hi/learn.html", "0.8", "weekly"),
          ("hi/community.html", "0.4", "monthly"), ("hi/contact.html", "0.4", "yearly"), ("hi/game.html", "0.5", "monthly"), ("hi/policies.html", "0.3", "yearly"),
          ("market-recap.html", "0.9", "daily"), ("hi/market-recap.html", "0.8", "daily"), ("glossary.html", "0.8", "monthly"), ("hi/glossary.html", "0.8", "monthly"),
          ("paper-trading.html", "0.9", "weekly"), ("hi/paper-trading.html", "0.9", "weekly"),
          ("iv-calculator.html", "0.8", "monthly"), ("hi/iv-calculator.html", "0.8", "monthly")]
_urls = "".join(f"  <url><loc>https://stockmarketguruji.co.in/{u}</loc><lastmod>{_today}</lastmod><changefreq>{f}</changefreq><priority>{pr}</priority></url>\n" for u, pr, f in _pages)
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + _urls + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\nSitemap: https://stockmarketguruji.co.in/sitemap.xml\n")
print("built")
