"""The 8 online books, in Hinglish. One page for both languages: books.html (all books), book.html (book 1) and book-2.html to book-8.html.

books.json has the price, topic and one line of each book. Only the free chapter 1 and the chapter list of each book are here
(book_free.json, book_free2.json …). NEVER put the paid chapters in this repo: it is public.
They are in the Worker's KV under "book", "book2" …; the owner sends book.json, book2.json … to the Telegram bot to change them.
The prices are also in the Worker (BOOKS and COMBO): keep both the same.
"""
import json as _js
_dir = os.path.dirname(os.path.abspath(__file__))
_rd = lambda f: _js.load(open(os.path.join(_dir, f), encoding="utf-8"))
BOOKS = _rd("books.json")
COMBO = 799  # all books in one payment, on combo.html
_combo = {"p": COMBO, "all": [b["price"] for b in BOOKS]}
_in = lambda x: f"₹{x:,}"  # up to 99,999
_sum = sum(_combo["all"]); _save = _sum - COMBO
for _b in BOOKS:
    _k = _b["n"]; _x = str(_k) if _k > 1 else ""
    _bk = _rd(f"book_free{_x}.json"); _b.setdefault("t", _bk.get("t")); _b["toc"] = _bk["toc"]
    _b["file"] = f"book-{_k}.html" if _k > 1 else "book.html"; _b["pages"] = sum(c["p"] for c in _bk["toc"])
    _T, _N = _b["t"], len(_bk["toc"])
    _info = {"id": _k, "t": _T, "price": _b["price"], "combo": _combo, "ch": _bk["toc"]}
    if _k > 1: _info["cover"] = f"img/books/cover{_k}.webp"; _info["alt"] = _b["topic"]
    _data = _js.dumps(_info, ensure_ascii=False).replace("</", "<\\/")
    _list = "".join(f"<li>{c['t']}: {c['s']}</li>" for c in _bk["toc"])
    _book = f'''<link rel="stylesheet" href="assets/book.css?v=9">
<main class="bk" id="book" lang="hi-Latn"><span id="1"></span>
  <div class="btop"><div><button id="bHome" class="bic" type="button">Home</button><button id="bToc" type="button" aria-expanded="false" aria-controls="bSide">Chapters</button><h1>{_T}</h1><span id="bWhere"></span><button class="bic" id="bSnd" type="button" aria-pressed="true">Awaaz</button><button class="bic" id="bFull" type="button" hidden>Poori screen</button></div></div><div class="bbar"><i id="bBar"></i></div>
  <div class="blay"><nav class="bside" id="bSide" aria-label="Chapters"><h2>Chapters<button id="bClose" type="button" aria-label="Band karo">×</button></h2><div id="bList"></div></nav>
  <div class="bbook" id="bBook"><span class="bstk"></span><div id="bPage"><section class="bpage"><h2>{_T}</h2><ol>{_list}</ol></section></div><button class="bedge pv" type="button" tabindex="-1" aria-hidden="true"></button><button class="bedge nx" type="button" tabindex="-1" aria-hidden="true"></button></div></div>
  <div class="bnav"><button id="bPv" type="button">Back</button><span id="bNo" aria-live="polite"></span><button id="bOne" type="button">Chapter 1</button><button id="bNx" type="button">Next</button></div>
</main>
<template id="bFree">{"".join(f"<div>{p}</div>" for p in _bk["free"])}</template>
<script>window.SMGBOOK = {_data};</script>'''
    page(_b["file"], f"{_T}, {_N} chapter Hinglish mein, ₹{_b['price']} | Stock Market Guru Ji",
         ("Share market, candlestick, support resistance, FVG, options aur risk: 12 chapter seedhi Hinglish mein, chart, picture aur quiz ke saath. Chapter 1 free, poori book ₹99 ek baar." if _k == 1 else
          f"{_b['topic']}: {_b['line']} {_N} chapter seedhi Hinglish mein. Chapter 1 free, poori book ₹{_b['price']} ek baar."),
         _book, "Courses", quiet=True, tail='<script src="assets/book.js?v=9"></script>\n')

# ---------- all the books ----------
_lo, _hi = min(b["price"] for b in BOOKS), max(b["price"] for b in BOOKS)
_cards = "".join(f'''<li class="bs-b" data-b="{b["n"]}"><a class="bs-c" href="{b["file"]}" tabindex="-1" aria-hidden="true"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""{' loading="lazy"' if b["n"] > 4 else ""}></a>
<div class="bs-i"><small>Book {b["n"]} · {b["topic"]}</small><h2><a href="{b["file"]}">{b["t"]}</a></h2><p>{b["line"]}</p><p class="bs-m">{len(b["toc"])} chapter · {b["pages"]} page</p>
<div class="bs-f"><b class="bs-p">₹{b["price"]}</b><a class="btn primary bs-buy" href="{b["file"]}#2" aria-label="Kharido: {b["t"]}">Kharido</a></div><a class="bs-free" href="{b["file"]}#1">Chapter 1 free padho</a></div></li>
''' for b in BOOKS)
_strip = f'''<div class="cbs" id="combo" data-c='{_js.dumps(_combo)}'><div class="cbs-c" aria-hidden="true">{"".join(f'<img src="img/books/s{b["n"]}.webp" width="464" height="656" alt="">' for b in BOOKS)}</div>
<div class="cbs-t"><h2>Combo: aathon books ek saath</h2><p>Alag-alag {_in(_sum)}. Combo mein {_in(_save)} ki bachat.</p></div><b class="bs-p">{_in(COMBO)}</b><a class="btn primary" href="combo.html">Combo lo</a></div>'''
page("books.html", f"Trading ki 8 books Hinglish mein, ₹{_lo} se | Stock Market Guru Ji",
     f"Basics, technical analysis, smart money, options, intraday, swing, psychology aur 100 chart ki practice: 8 online books seedhi Hinglish mein. Har book ka chapter 1 free, ₹{_lo} se ₹{_hi} ek baar.",
     f'''<link rel="stylesheet" href="assets/books.css?v=2">
<main lang="hi-Latn">{phead("Books", "Trading ki 8 books, seedhi Hinglish mein", "Har book ka chapter 1 free hai, login ke bina. Pasand aaye tabhi kharido: ek baar ka payment, har book alag.", "Books")}
<section class="bs"><div class="wrap">{_strip}<ul class="bs-g">{_cards}</ul></div></section>
<section class="bs-w"><div class="wrap"><div><h2>Pehle kaunsi book?</h2>
<dl><dt>Bilkul naye ho</dt><dd>Book 1, phir Book 7</dd><dt>Basics aate hain, chart samajhna hai</dt><dd>Book 2, phir Book 3</dd><dt>Options karte ho</dt><dd>Book 4</dd><dt>Din mein hi trade karte ho</dt><dd>Book 5</dd><dt>Job hai, roz screen nahi dekh sakte</dt><dd>Book 6</dd><dt>Padh liya, ab haath saaf karna hai</dt><dd>Book 8</dd></dl></div>
<div><h2>Kharidne se pehle jaan lo</h2>
<ul><li>Book isi website par khulti hai. PDF nahi milti.</li><li>Har book aapke 2 device par chalti hai, jaise phone aur computer.</li><li>UPI se payment karo aur UTR number bhejo. Hum check karke book khol dete hain, aam taur par 24 ghante mein, Somvaar se Shanivaar.</li><li>Payment wapas nahi hota (<a href="policies.html#refund">Refund Policy</a>), isliye pehle free chapter padh lo.</li><li>Yeh sirf education hai. Kisi book mein profit ka vaada nahi hai.</li></ul></div></div></section></main>''',
     "Courses", quiet=True, tail='<script src="assets/books.js?v=2"></script>\n')

# ---------- all 8 books in one payment ----------
_rows = "".join(f'<li data-b="{b["n"]}"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""><a href="{b["file"]}">{b["t"]}<small>Book {b["n"]} · {b["topic"]}</small></a><b>₹{b["price"]}</b></li>' for b in BOOKS)
page("combo.html", f"Combo: trading ki 8 books ek saath, ₹{COMBO} | Stock Market Guru Ji",
     f"Aathon trading books Hinglish mein, ek hi payment: {_in(COMBO)}. Alag-alag lene par {_in(_sum)}. Har book ka chapter 1 free hai.",
     f'''<link rel="stylesheet" href="assets/books.css?v=2">
<main lang="hi-Latn">{phead("Combo", "Aathon books, ek hi payment", f"Saari 8 books {_in(COMBO)} mein. Alag-alag lene par {_in(_sum)} lagte hain.", "Combo")}
<section class="cb"><div class="wrap"><div><h2>Combo mein kya milega</h2><ul class="cb-l">{_rows}</ul>
<dl class="cb-t"><dt>Alag-alag lene par</dt><dd>{_in(_sum)}</dd><dt>Combo</dt><dd><b>{_in(COMBO)}</b></dd><dt>Aapki bachat</dt><dd class="g">{_in(_save)}</dd></dl></div>
<div class="cb-p"><div class="card" id="cbPay"><div class="cb-pr">{_in(COMBO)}</div><p>Ek baar ka payment, 8 books.</p><noscript>Kharidne ke liye browser mein JavaScript on karo.</noscript></div>
<ul class="cb-n"><li>Har book aapke 2 device par chalti hai, jaise phone aur computer.</li><li>Books isi website par khulti hain. PDF nahi milti.</li><li>Payment wapas nahi hota (<a href="policies.html#refund">Refund Policy</a>), isliye pehle free chapter padh lo.</li><li>Yeh sirf education hai. Kisi book mein profit ka vaada nahi hai.</li></ul></div></div></section></main>
<script>window.SMGCOMBO = {_js.dumps(_combo)};</script>''',
     "Courses", quiet=True, tail='<script src="assets/combo.js?v=1"></script>\n')

