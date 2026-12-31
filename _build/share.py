"""Makes the picture that WhatsApp, Telegram, Facebook and Google show for a link: img/share/<page>.jpg (Hindi: hi-<page>.jpg, Punjabi: pa-<page>.jpg), 1200 x 630.

Run by hand after a new page or a changed heading:  python _build/share.py  [page ... or pa for the Punjabi ones]   (needs Google Chrome and Pillow), then build_site.py.
page() in build_site.py uses the picture of a page when the file is there, and the one of the home page when not.
No price in a picture: apps keep an old picture for weeks. Charts here are drawings: no real symbols, no signals.
"""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
G, R, Y, N = "#22c55e", "#ef4444", "#f5c451", "#0b2545"
IMG = lambda p: (ROOT / "img" / p).as_uri()
svg = lambda body, w=480, h=480: f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'
tx = lambda x, y, t, s=26, c="#fff", a="middle", w=800: f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}" font-weight="{w}">{t}</text>'
rc = lambda x, y, w, h, c, r=6, e="": f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
ln = lambda x1, y1, x2, y2, c, w=4, e="": f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none" {e}/>'
panel = rc(4, 4, 472, 472, "#0f2f57", 28, 'stroke="#2b4f7d" stroke-width="2"')
DASH = 'stroke-dasharray="10 10"'


def candles(ys, x0=50, step=42, w=24):
    out = ""
    for i, (o, c) in enumerate(zip(ys, ys[1:])):
        x, col = x0 + i * step, G if c < o else R
        out += ln(x + w / 2, min(o, c) - 16, x + w / 2, max(o, c) + 16, col, 4) + rc(x, min(o, c), w, max(8, abs(c - o)), col, 4)
    return out


def v_book(hi, n):
    return f'<img class="cov" src="{IMG("book-cover.webp" if n == 1 else f"books/cover{n}.webp")}">'
def v_fan(hi):
    return '<div class="fan">' + "".join(f'<img src="{IMG(f"books/s{k}.webp")}" style="left:{(k - 1) % 4 * 122}px;top:{(k - 1) // 4 * 176}px">' for k in range(1, 9)) + "</div>"
def v_home(hi): return f'<img class="me" src="{IMG("about-photo.webp")}">'
def v_paper(hi): return f'<div class="scr"><img src="{IMG("paper-trading.webp")}"></div>'
def v_market(hi): return svg(panel + candles([380, 330, 350, 280, 300, 230, 255, 180, 200, 110]) + ln(50, 425, 430, 425, "#2b4f7d", 3))
def v_candle(hi):
    lab = "".join(ln(262, y, 318, y, Y, 3, DASH) + tx(330, y + 9, t, 28, "#fff", "start") for y, t in ((70, "High"), (135, "Close"), (335, "Open"), (410, "Low")))
    return svg(panel + ln(200, 70, 200, 410, G, 8) + rc(145, 135, 110, 200, G, 10) + lab)
def v_sr(hi):
    return svg(panel + rc(40, 92, 400, 34, "#ef444455", 6) + rc(40, 352, 400, 34, "#22c55e55", 6) + tx(50, 78, "Resistance", 26, "#fca5a5", "start") + tx(50, 424, "Support", 26, "#86efac", "start")
               + '<path d="M50 230L105 345L175 135L245 345L325 135L385 290L430 210" stroke="#fff" stroke-width="7" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
def v_callput(hi):
    p = lambda y, t, d, c: rc(40, y, 400, 185, "#0b2545", 16) + (tx(64, y + 42, t, 30, c, "start") if c == G else tx(416, y + 42, t, 30, c, "end")) + ln(64, y + 118, 416, y + 118, "#46658f", 3, DASH) + f'<path d="{d}" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(panel + p(42, "CALL (CE)", "M70 195L250 195L400 75", G) + p(252, "PUT (PE)", "M80 285L235 405L410 405", R))
def v_orders(hi):
    row = lambda y, t, c: ln(40, y, 440, y, c, 4, DASH) + rc(300, y - 25, 140, 50, c, 10) + tx(370, y + 9, t, 25, "#0b1b33")
    return svg(panel + candles([300, 260, 280, 225, 250, 215], 50, 46, 26) + row(110, "Limit", Y) + row(235, "Market", "#93c5fd") + row(375, "Stop loss", "#f87171"))
def v_lot(hi):
    T = "ਅਸਲੀ risk" if hi == "pa" else "असली रिस्क" if hi else "Your real risk"
    b = lambda x, t, s: rc(x, 110, 160, 130, "#0b2545", 18) + tx(x + 80, 185, t, 40) + tx(x + 80, 220, s, 20, "#9fb6d6", w=600)
    return svg(panel + b(40, "Lot", "Quantity") + tx(240, 190, "×", 48, Y) + b(280, "₹", "Premium") + tx(240, 292, "=", 48, Y) + rc(60, 315, 360, 100, R, 18) + tx(240, 378, T, 38))
def v_one(hi):
    T = "ਇੱਕ trade ਦਾ risk" if hi == "pa" else "एक ट्रेड का रिस्क" if hi else "Risk in one trade"
    return svg(panel + f'<circle cx="240" cy="210" r="135" stroke="#1d4570" stroke-width="40" fill="none"/><circle cx="240" cy="210" r="135" stroke="{Y}" stroke-width="40" fill="none" stroke-dasharray="26 900" transform="rotate(-92 240 210)"/>' + tx(240, 242, "1%", 92) + tx(240, 430, T, 30, "#cbd9ec"))
def v_rr(hi):
    return svg(panel + rc(95, 60, 290, 230, "#22c55e44", 10) + rc(95, 296, 290, 115, "#ef444455", 10) + ln(70, 293, 410, 293, "#fff", 5) + tx(240, 170, "Reward 2", 40, "#86efac") + tx(240, 367, "Risk 1", 40, "#fca5a5") + tx(240, 446, "1 : 2", 26, Y))
def v_mind(hi):
    a, b = ("ਡਰ", "ਲਾਲਚ") if hi == "pa" else ("डर", "लालच") if hi else ("Fear", "Greed")
    arc = lambda d, c: f'<path d="{d}" stroke="{c}" stroke-width="44" fill="none"/>'
    return svg(panel + arc("M80 290A160 160 0 0 1 160 151", R) + arc("M166 148A160 160 0 0 1 314 148", G) + arc("M320 151A160 160 0 0 1 400 290", R) + ln(240, 290, 240, 175, "#fff", 10) + '<circle cx="240" cy="290" r="20" fill="#fff"/>'
               + tx(95, 350, a, 34, "#fca5a5") + tx(385, 350, b, 34, "#fca5a5") + tx(240, 415, "ਅਨੁਸ਼ਾਸਨ" if hi == "pa" else "अनुशासन" if hi else "Discipline", 38, "#86efac"))
def v_bill(hi):
    r = "".join(tx(75, 118 + i * 58, t, 29, "#0b2545", "start", 700) + ln(290, 109 + i * 58, 405, 109 + i * 58, "#c5d0de", 10) for i, t in enumerate(("Brokerage", "STT", "GST", "Stamp duty")))
    return svg(f'<path d="M45 30H435V430L402 455L370 430L337 455L305 430L272 455L240 430L207 455L175 430L142 455L110 430L77 455L45 430Z" fill="#fff"/>' + r + ln(75, 325, 405, 325, "#94a3b8", 3, DASH) + tx(240, 385, "असली मुनाफ़ा" if hi else "Your real profit", 36, "#15803d"))
def v_sip(hi):
    hs = [40, 62, 92, 130, 178, 236, 306]
    return svg(panel + "".join(rc(52 + i * 55, 420 - h, 40, h, G if i > 3 else "#16a34a", 8) + rc(52 + i * 55, 420 - 28 - i * 11, 40, 28 + i * 11, "#93c5fd", 8) for i, h in enumerate(hs)) + f'<path d="M60 345C190 320 300 240 405 75" stroke="{Y}" stroke-width="7" fill="none" stroke-linecap="round"/>')
def v_iv(hi):
    ch = "".join(f'<circle cx="{95 + i * 97}" cy="395" r="38" fill="{N}" stroke="{Y}" stroke-width="3"/>' + tx(95 + i * 97, 409, t, 38, Y) for i, t in enumerate("ΔΘΓν"))
    return svg(panel + f'<path d="M50 300C150 300 170 90 240 90S330 300 430 300Z" fill="#22c55e33" stroke="{G}" stroke-width="7"/>' + ln(240, 100, 240, 300, "#fff", 3, DASH) + tx(240, 65, "IV", 34) + ch)
def v_tools(hi):
    d = {"%": Y, "1:2": G, "₹": "#93c5fd", "P&amp;L": G, "IV": Y, "PCR": "#93c5fd", "SIP": G, "STT": "#93c5fd", "CPR": Y}
    return svg("".join(rc(8 + i % 3 * 160, 8 + i // 3 * 160, 144, 144, "#0f2f57", 24, 'stroke="#2b4f7d" stroke-width="2"') + tx(80 + i % 3 * 160, 96 + i // 3 * 160, t, 44, c) for i, (t, c) in enumerate(d.items())))
def v_cal(hi):
    c = "".join(rc(52 + i % 7 * 55, 170 + i // 7 * 66, 44, 50, R if i in (9, 24) else Y if i in (8, 22) else "#d8e1ec" if i % 7 < 5 else "#eef2f7", 8) for i in range(28))
    lg = rc(70, 438, 18, 18, R, 4) + tx(98, 455, "छुट्टी" if hi else "Holiday", 22, N, "start") + rc(260, 438, 18, 18, Y, 4) + tx(288, 455, "एक्सपायरी" if hi else "Expiry", 22, N, "start")
    return svg(rc(20, 30, 440, 445, "#fff", 26) + f'<path d="M20 140V56a26 26 0 0 1 26-26H434a26 26 0 0 1 26 26V140Z" fill="#16a34a"/>' + tx(240, 100, "NSE · BSE", 42) + c + lg)
def v_recap(hi):
    b = lambda y, w, c: rc(48, y, w, 32, c, 8)
    return svg(panel + tx(48, 80, "टॉप गेनर" if hi else "Top gainers", 30, "#86efac", "start") + "".join(b(100 + i * 46, w, G) for i, w in enumerate((380, 300, 225))) + tx(48, 292, "टॉप लूज़र" if hi else "Top losers", 30, "#fca5a5", "start") + "".join(b(312 + i * 46, w, R) for i, w in enumerate((340, 250, 180))))
def v_words(hi):
    w = [("A", G), ("OI", Y), ("IV", "#93c5fd"), ("CE", G), ("PE", R), ("LTP", Y), ("VIX", "#93c5fd"), ("SL", R), ("Z", G)]
    return svg("".join(rc(8 + i % 3 * 160, 8 + i // 3 * 160, 144, 144, "#fff", 24) + rc(8 + i % 3 * 160, 134 + i // 3 * 160, 144, 18, c, 8) + tx(80 + i % 3 * 160, 94 + i // 3 * 160, t, 50, N) for i, (t, c) in enumerate(w)))
def v_game(hi):
    b = [(150, 140, 112, G, "CALL"), (355, 110, 82, "#3b82f6", "INDEX"), (350, 300, 108, R, "PUT"), (140, 360, 92, "#d97706", "STOCK")]
    return svg("".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".85" stroke="#fff" stroke-opacity=".6" stroke-width="4"/><ellipse cx="{x - r * .38}" cy="{y - r * .5}" rx="{r * .24}" ry="{r * .13}" fill="#fff" opacity=".75" transform="rotate(-35 {x - r * .38} {y - r * .5})"/>' + tx(x, y + 13, t, 36) for x, y, r, c, t in b))
def v_journal(hi):
    rows = "".join(rc(135, 262 + i * 50, 210, 38, "#0f2f57", 8) + rc(147, 275 + i * 50, 80, 12, "#9fb6d6", 6) + rc(275, 275 + i * 50, 56, 12, c, 6) for i, c in enumerate((G, R, G)))
    return svg(rc(110, 5, 260, 470, "#050d1c", 38, 'stroke="#5b7aa5" stroke-width="5"') + rc(205, 20, 70, 12, "#24405f", 6) + tx(240, 78, "जर्नल" if hi else "My Journal", 30) + rc(135, 98, 210, 145, "#0f2f57", 12) + f'<path d="M150 215L185 190L212 203L245 160L272 175L328 118" stroke="{G}" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' + rows)
def v_learn(hi):
    t = ["मार्केट", "कैंडल", "ऑप्शन", "रिस्क", "साइकोलॉजी"] if hi and hi != "pa" else ["Market", "Candles", "Options", "Risk", "Psychology"]
    return svg(panel + "".join(rc(40, 40 + i * 82, 400, 68, "#0b2545", 14) + f'<circle cx="82" cy="{74 + i * 82}" r="21" fill="{G}"/><path d="M72 {74 + i * 82}l8 8 14-16" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + tx(122, 84 + i * 82, x, 30, "#fff", "start", 700) for i, x in enumerate(t)))
def v_days(hi):
    sq = lambda i: rc(40 + i % 5 * 82, 40 + i // 5 * 82, 72, 72, G if i < 8 else "#0b2545", 14) + (f'<path d="M{58 + i % 5 * 82} {77 + i // 5 * 82}l12 12 24-26" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if i < 8 else tx(76 + i % 5 * 82, 87 + i // 5 * 82, str(i + 1), 30, Y if i == 20 else "#9fb6d6"))
    return svg(panel + "".join(sq(i) for i in range(21)))
def v_quiz(hi):
    q = "?" 
    return svg(panel + candles([360, 300, 325, 250, 280, 205, 232], 40, 44, 26) + rc(316, 70, 126, 300, "#0b2545", 16, 'stroke="#f5c451" stroke-width="4" stroke-dasharray="12 10"') + tx(379, 262, q, 120, Y) + "".join(rc(40 + i * 138, 400, 124, 46, c, 12) + tx(102 + i * 138, 433, "ABC"[i], 28, "#0b1b33") for i, c in enumerate((Y, "#93c5fd", G))))
def v_course(hi):
    return svg(panel + "".join(rc(45 + i * 100, 370 - i * 85, 90, 65 + i * 85, c, 10) for i, c in enumerate(("#1d4ed8", "#2563eb", "#16a34a", G))) + f'<path d="M100 135L190 95L280 135L190 175Z" fill="{Y}"/><path d="M145 160V195C165 215 215 215 235 195V160" fill="none" stroke="{Y}" stroke-width="10"/>')
def v_chat(hi):
    a, b, c = ("Breakout क्या है?", "चार्ट पर देखते हैं", "समझ आ गया!") if hi else ("What is a breakout?", "Let us see on a chart", "Got it, thank you!")
    return svg(rc(10, 40, 390, 105, "#fff", 28) + tx(205, 104, a, 32, N) + rc(80, 185, 390, 105, G, 28) + tx(275, 249, b, 32, "#052e16") + rc(10, 330, 390, 105, "#fff", 28) + tx(205, 394, c, 32, N))
def v_mail(hi): return svg(rc(20, 90, 440, 300, "#fff", 28) + f'<path d="M34 112L240 265L446 112" stroke="{G}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def v_shield(hi): return svg(f'<path d="M240 20L430 95V230C430 350 350 430 240 465C130 430 50 350 50 230V95Z" fill="#0f2f57" stroke="{G}" stroke-width="12"/><path d="M155 240L215 300L330 180" stroke="{G}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

# page: (picture, [English small line, heading, line below], [the same in Hindi])
C = {
 "index": (v_home, ["Stock Market Guru Ji", "Learn Trading the Right Way", "Free lessons and free trading tools"], ["Stock Market Guru Ji", "ट्रेडिंग सीखें, सही तरीके से", "फ्री लेसन और फ्री ट्रेडिंग टूल्स"]),
 "books": (v_fan, ["Online books", "8 Trading Books in Simple Words", "English, Hindi and Hinglish. Chapter 1 of every book is free"], None),
 "combo": (v_fan, ["Combo", "All 8 Books, One Payment", "Lifetime access in English, Hindi and Hinglish"], None),
 "paper-trading": (v_paper, ["Free", "Paper Trading Terminal", "Practise shares and options with ₹1 lakh of virtual money"], ["फ्री", "पेपर ट्रेडिंग टर्मिनल", "₹1 लाख वर्चुअल पैसे से शेयर और ऑप्शन की प्रैक्टिस"]),
 "tools": (v_tools, ["Free, no sign-up", "Trading Tools and Calculators", "Position size, risk : reward, PCR and more"], ["फ्री, बिना साइन-अप", "ट्रेडिंग टूल्स और कैलकुलेटर", "Position size, risk : reward, PCR और भी"]),
 "sip": (v_sip, ["Free calculator", "SIP, Lump Sum and Step-up SIP", "See how a monthly amount can add up, year by year"], ["फ्री कैलकुलेटर", "SIP, Lump Sum और Step-up SIP", "हर महीने की रकम साल दर साल कैसे जुड़ती है"]),
 "brokerage": (v_bill, ["Free calculator", "Brokerage and Charges", "Intraday, delivery, futures and options: all costs in one place"], ["फ्री कैलकुलेटर", "ब्रोकरेज और सारे चार्ज", "इंट्राडे, डिलीवरी, फ्यूचर और ऑप्शन: सारा खर्च एक जगह"]),
 "iv-calculator": (v_iv, ["Free calculator", "Implied Volatility and Option Greeks", "Delta, theta, gamma and vega from the premium"], ["फ्री कैलकुलेटर", "IV और Option Greeks", "प्रीमियम से delta, theta, gamma और vega निकालें"]),
 "holidays": (v_cal, ["Calendar", "Market Holidays and F&amp;O Expiry", "Is the market open today? Check NSE and BSE"], ["कैलेंडर", "मार्केट की छुट्टियाँ और एक्सपायरी", "आज मार्केट खुला है? NSE और BSE देखें"]),
 "market-recap": (v_recap, ["Every trading day", "Daily Market Recap", "Index close, top gainers and losers, breadth and PCR"], ["हर ट्रेडिंग दिन", "आज का मार्केट रिकैप", "इंडेक्स का close, टॉप गेनर, लूज़र और PCR"]),
 "glossary": (v_words, ["Free", "Stock Market Glossary, A to Z", "Trading words explained in simple language"], ["फ्री", "शेयर मार्केट शब्दकोश, A से Z", "ट्रेडिंग के शब्द आसान भाषा में"]),
 "game": (v_game, ["Free game", "Pop the Right Bubbles", "Learn market words in 60 seconds"], ["फ्री गेम", "सही बबल फोड़ें", "60 सेकंड में मार्केट के शब्द सीखें"]),
 "journal": (v_journal, ["Premium", "Trading Journal on Your Phone", "Log trades, see your win rate and your costly mistakes"], ["Premium", "ट्रेडिंग जर्नल, आपके फ़ोन पर", "ट्रेड लिखें, win rate और अपनी गलतियाँ देखें"]),
 "learn": (v_learn, ["Free", "9 Short Lessons with Quizzes", "Start here if you are new to the stock market"], ["फ्री", "9 छोटे लेसन, क्विज़ के साथ", "शेयर मार्केट में नए हैं? यहाँ से शुरू करें"]),
 "chart-game": (v_quiz, ["Free game", "Chart Practice Game", "Read 10 charts, then see what happened next"], ["फ्री गेम", "चार्ट प्रैक्टिस गेम", "10 चार्ट पढ़ें, फिर देखें आगे क्या हुआ"]),
 "discipline-challenge": (v_days, ["Free", "21-Day Discipline Challenge", "One small task a day. No trade needed"], ["फ्री", "21 दिन का डिसिप्लिन चैलेंज", "रोज़ एक छोटा काम। ट्रेड करना ज़रूरी नहीं"]),
 "courses": (v_course, ["Opening later", "Courses That Build Real Skill", "Join the free waitlist. No payment now"], ["जल्द आएगा", "कोर्स जो असली स्किल बनाएँ", "फ्री वेटलिस्ट से जुड़ें। अभी कोई पेमेंट नहीं"]),
 "community": (v_chat, ["Community", "Learn Together, Every Day", "Free videos and chart studies in Hindi and Punjabi"], ["कम्युनिटी", "साथ सीखें, हर दिन", "हिंदी और पंजाबी में फ्री वीडियो और चार्ट स्टडी"]),
 "contact": (v_mail, ["Contact", "We'd Love to Hear from You", "Send us your question by form or email"], ["संपर्क", "अपना सवाल हमें भेजें", "फ़ॉर्म या ईमेल से लिखें"]),
 "policies": (v_shield, ["Policies", "Disclaimer, Privacy and Refunds", "Clear rules for using this website"], ["नीतियाँ", "डिस्क्लेमर, प्राइवेसी और रिफंड", "इस वेबसाइट के साफ़ नियम"]),
 "what-is-stock-market": (v_market, ["Free lesson", "What Is the Stock Market?", "NSE, BSE, SEBI and Demat, explained for beginners"], ["फ्री लेसन", "शेयर मार्केट क्या है?", "NSE, BSE, SEBI और Demat आसान हिंदी में"]),
 "order-types": (v_orders, ["Free lesson", "Market, Limit and Stop Loss Orders", "Which order does what, with examples"], ["फ्री लेसन", "Market, Limit और Stop Loss ऑर्डर", "कौन सा ऑर्डर क्या करता है, उदाहरण के साथ"]),
 "candlestick": (v_candle, ["Free lesson", "How to Read a Candlestick", "Open, high, low and close in one picture"], ["फ्री लेसन", "कैंडलस्टिक कैसे पढ़ें", "Open, high, low और close एक ही तस्वीर में"]),
 "support-resistance": (v_sr, ["Free lesson", "Support and Resistance", "How to mark levels on a chart"], ["फ्री लेसन", "Support और Resistance", "चार्ट पर लेवल कैसे मार्क करें"]),
 "call-put-options": (v_callput, ["Free lesson", "Call and Put Options", "Strike, premium, expiry and the real risk"], ["फ्री लेसन", "Call और Put ऑप्शन", "Strike, प्रीमियम, एक्सपायरी और असली रिस्क"]),
 "lot-size-premium": (v_lot, ["Free lesson", "Lot Size and Premium", "Work out your real risk in rupees"], ["फ्री लेसन", "Lot Size और प्रीमियम", "असली रिस्क रुपये में निकालें"]),
 "position-sizing": (v_one, ["Free lesson", "Position Sizing: The 1% Rule", "So that one bad trade never hurts much"], ["फ्री लेसन", "Position Sizing: 1% नियम", "ताकि एक खराब ट्रेड ज़्यादा नुकसान न करे"]),
 "risk-reward": (v_rr, ["Free lesson", "Risk : Reward and Win Rate", "Why both numbers matter together"], ["फ्री लेसन", "Risk : Reward और Win Rate", "दोनों को साथ में देखना क्यों ज़रूरी है"]),
 "trading-psychology": (v_mind, ["Free lesson", "Fear, Greed and Revenge Trading", "Simple rules for a calm mind"], ["फ्री लेसन", "डर, लालच और Revenge Trading", "शांत दिमाग के आसान नियम"]),
}
# The pages that are also in Punjabi. The picture is the one in C; hi is "pa" there.
PA = {
 "index": ["Stock Market Guru Ji", "Trading ਸਿੱਖੋ, ਸਹੀ ਤਰੀਕੇ ਨਾਲ", "ਫ੍ਰੀ lessons ਤੇ ਫ੍ਰੀ tools"],
 "learn": ["ਫ੍ਰੀ", "9 ਛੋਟੇ lessons, quiz ਦੇ ਨਾਲ", "Share market ਵਿੱਚ ਨਵੇਂ ਹੋ? ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ"],
 "chart-game": ["ਫ੍ਰੀ game", "Chart Practice Game", "10 chart ਪੜ੍ਹੋ, ਫਿਰ ਦੇਖੋ ਅੱਗੇ ਕੀ ਹੋਇਆ"],
 "discipline-challenge": ["ਫ੍ਰੀ", "21 ਦਿਨਾਂ ਦਾ Discipline Challenge", "ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ। Trade ਕਰਨਾ ਜ਼ਰੂਰੀ ਨਹੀਂ"],
 "what-is-stock-market": ["ਫ੍ਰੀ lesson", "Share market ਕੀ ਹੈ?", "NSE, BSE, SEBI ਤੇ Demat ਸੌਖੀ ਪੰਜਾਬੀ ਵਿੱਚ"],
 "order-types": ["ਫ੍ਰੀ lesson", "Market, Limit ਤੇ Stop Loss Order", "ਕਿਹੜਾ order ਕੀ ਕਰਦਾ ਹੈ, ਉਦਾਹਰਣ ਦੇ ਨਾਲ"],
 "candlestick": ["ਫ੍ਰੀ lesson", "Candlestick ਕਿਵੇਂ ਪੜ੍ਹੀਏ", "Open, high, low ਤੇ close ਇੱਕੋ ਤਸਵੀਰ ਵਿੱਚ"],
 "support-resistance": ["ਫ੍ਰੀ lesson", "Support ਤੇ Resistance", "Chart 'ਤੇ level ਕਿਵੇਂ mark ਕਰੀਏ"],
 "call-put-options": ["ਫ੍ਰੀ lesson", "Call ਤੇ Put Option", "Strike, premium, expiry ਤੇ ਅਸਲੀ risk"],
 "lot-size-premium": ["ਫ੍ਰੀ lesson", "Lot Size ਤੇ Premium", "ਅਸਲੀ risk ਰੁਪਏ ਵਿੱਚ ਕੱਢੋ"],
 "position-sizing": ["ਫ੍ਰੀ lesson", "Position Sizing: 1% ਦਾ ਨਿਯਮ", "ਤਾਂ ਜੋ ਇੱਕ ਮਾੜਾ trade ਜ਼ਿਆਦਾ ਨੁਕਸਾਨ ਨਾ ਕਰੇ"],
 "risk-reward": ["ਫ੍ਰੀ lesson", "Risk : Reward ਤੇ Win Rate", "ਦੋਵਾਂ ਨੂੰ ਇਕੱਠੇ ਦੇਖਣਾ ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ"],
 "trading-psychology": ["ਫ੍ਰੀ lesson", "ਡਰ, ਲਾਲਚ ਤੇ Revenge Trading", "ਸ਼ਾਂਤ ਮਨ ਦੇ ਸੌਖੇ ਨਿਯਮ"],
}
for b in json.loads((HERE / "books.json").read_text(encoding="utf-8")):
    n = b["n"]
    t = b.get("t") or json.loads((HERE / f"book_free{n}.json").read_text(encoding="utf-8"))["t"]
    C["book" if n == 1 else f"book-{n}"] = (lambda hi, n=n: v_book(hi, n), [f"Book {n} · {b['topic']}", t.replace("Trading: ", '<em>Trading:</em><br>'), "12 chapters in English, Hindi and Hinglish. Chapter 1 is free"], None)

CSS = """*{box-sizing:border-box;margin:0}body{width:1200px;background:#0b1b33}
.c{position:relative;width:1200px;height:630px;overflow:hidden;color:#fff;background:radial-gradient(700px 520px at 88% 45%,#15467a,transparent),linear-gradient(120deg,#0b1b33,#0b2545);font-family:"Segoe UI","Nirmala UI",sans-serif}
.c:before{content:"";position:absolute;left:0;top:0;bottom:0;width:14px;background:#22c55e}
.t{position:absolute;left:66px;top:52px;width:600px;height:526px;display:flex;flex-direction:column}
.b{display:flex;align-items:center;gap:14px;font-weight:800;font-size:25px;letter-spacing:1px}.b img{width:50px}.b i{font-style:normal;color:#22c55e}
.m{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.k{background:#22c55e;color:#052e16;font-weight:800;font-size:25px;padding:5px 18px 7px;border-radius:99px;margin-bottom:20px}
h1{max-width:590px;font:900 62px/1.08 "Segoe UI Black","Segoe UI","Nirmala UI",sans-serif;letter-spacing:-1px;text-wrap:balance}h1 em{font-style:normal;color:#f5c451}
.hi h1{font-family:"Nirmala UI";font-weight:700;font-size:62px;line-height:1.24;letter-spacing:0}
p{text-wrap:balance;max-width:570px;font-size:30px;line-height:1.35;color:#d3dfef;margin-top:20px;font-weight:600}
.f{width:560px;display:flex;justify-content:space-between;font-size:24px;font-weight:700}.f b{color:#f5c451}.f span{color:#9fb6d6;font-weight:600}
.v{position:absolute;right:46px;top:75px;width:480px;height:480px;display:grid;place-items:center}.v svg{font-family:"Segoe UI","Nirmala UI",sans-serif}
.cov{height:540px;border-radius:12px;box-shadow:0 20px 60px #000a;transform:rotate(3deg)}
.fan{position:relative;width:480px;height:340px}.fan img{position:absolute;width:114px;border-radius:7px;box-shadow:0 8px 24px #000a}
.me{height:500px;border-radius:26px;border:5px solid #22c55e}
.scr{width:480px;height:400px;overflow:hidden;border-radius:18px;border:4px solid #5b7aa5;box-shadow:0 20px 60px #000a}.scr img{height:392px;margin-left:-205px}"""


def card(v, text, hi):
    k, h, s = text
    return (f'<div class="c{" hi" if hi else ""}" lang="{"pa" if hi == "pa" else "hi" if hi else "en"}"><div class="t"><div class="b"><img src="{(ROOT / "logo-icon.svg").as_uri()}"><span>STOCK MARKET <i>GURU JI</i></span></div>'
            f'<div class="m"><span class="k">{k}</span><h1>{h}</h1><p>{s}</p></div><div class="f"><b>stockmarketguruji.co.in</b><span>{"ਸਿਰਫ਼ ਸਿੱਖਿਆ ਲਈ" if hi == "pa" else "सिर्फ़ शिक्षा के लिए" if hi else "Education only"}</span></div></div><div class="v">{v(hi)}</div></div>')


def main():
    from PIL import Image
    chrome = next(p for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if os.path.exists(p))
    want = set(sys.argv[1:])
    jobs = [((("pa-" if hi == "pa" else "hi-" if hi else "") + k), card(v, t, hi)) for k, (v, en, hn) in C.items() for hi, t in ((False, en), (True, hn), ("pa", PA.get(k))) if t and (not want or k in want or hi == "pa" and "pa" in want)]
    out = ROOT / "img" / "share"; out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        def sheet(a):
            part = jobs[a:a + 8]; base = Path(tmp) / str(a)
            base.with_suffix(".html").write_text(f"<!DOCTYPE html><meta charset=utf-8><style>{CSS}</style>" + "".join(h for _, h in part), encoding="utf-8")
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--allow-file-access-from-files", f"--user-data-dir={base}-p", f"--window-size=1200,{630 * len(part)}",
                            "--virtual-time-budget=4000", f"--screenshot={base}.png", base.with_suffix(".html").as_uri()], check=True, capture_output=True, timeout=90)
            im = Image.open(f"{base}.png").convert("RGB")
            assert im.size == (1200, 630 * len(part)), im.size
            for i, (name, _) in enumerate(part):
                im.crop((0, 630 * i, 1200, 630 * i + 630)).save(out / f"{name}.jpg", quality=82, optimize=True, progressive=True)
        with ThreadPoolExecutor(3) as ex: list(ex.map(sheet, range(0, len(jobs), 8)))
    print(len(jobs), "pictures")


if __name__ == "__main__": main()
