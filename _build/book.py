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
<main class="bk" id="book"><span id="1"></span>
  <div class="btop"><div><button id="bHome" class="bic" type="button">Home</button><button id="bToc" type="button" aria-expanded="false" aria-controls="bSide">Chapters</button><h1>{_T}</h1><span id="bWhere"></span><button class="bic" id="bSnd" type="button" aria-pressed="true">Sound</button><button class="bic" id="bFull" type="button" hidden>Full screen</button></div></div><div class="bbar"><i id="bBar"></i></div>
  <div class="blay"><nav class="bside" id="bSide" aria-label="Chapters"><h2>Chapters<button id="bClose" type="button" aria-label="Close">×</button></h2><div id="bList"></div></nav>
  <div class="bbook" id="bBook"><span class="bstk"></span><div id="bPage" lang="hi-Latn"><section class="bpage"><h2>{_T}</h2><ol>{_list}</ol></section></div><button class="bedge pv" type="button" tabindex="-1" aria-hidden="true"></button><button class="bedge nx" type="button" tabindex="-1" aria-hidden="true"></button></div></div>
  <div class="bnav"><button id="bPv" type="button">Back</button><span id="bNo" aria-live="polite"></span><button id="bOne" type="button">Chapter 1</button><button id="bNx" type="button">Next</button></div>
</main>
<template id="bFree">{"".join(f"<div>{p}</div>" for p in _bk["free"])}</template>
<script>window.SMGBOOK = {_data};</script>'''
    page(_b["file"], f"{_T}, {_N} chapters in Hinglish, ₹{_b['price']} | Stock Market Guru Ji",
         ("Share market, candlesticks, support and resistance, FVG, options and risk: 12 chapters in simple Hinglish with charts, pictures and quizzes. Chapter 1 is free, full book ₹99 one time." if _k == 1 else
          f"{_b['topic']}: {_b['line']} {_N} chapters in simple Hinglish. Chapter 1 is free, full book ₹{_b['price']} one time."),
         _book, "Courses", quiet=True, tail='<script src="assets/book.js?v=10"></script>\n')

# ---------- all the books ----------
_lo, _hi = min(b["price"] for b in BOOKS), max(b["price"] for b in BOOKS)
_cards = "".join(f'''<li class="bs-b" data-b="{b["n"]}"><a class="bs-c" href="{b["file"]}" tabindex="-1" aria-hidden="true"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""{' loading="lazy"' if b["n"] > 4 else ""}></a>
<div class="bs-i"><small>Book {b["n"]} · {b["topic"]}</small><h2><a href="{b["file"]}">{b["t"]}</a></h2><p>{b["line"]}</p><p class="bs-m">{len(b["toc"])} chapters · {b["pages"]} pages</p>
<div class="bs-f"><b class="bs-p">₹{b["price"]}</b><a class="btn primary bs-buy" href="{b["file"]}#2" aria-label="Buy: {b["t"]}">Buy</a></div><a class="bs-free" href="{b["file"]}#1">Read Chapter 1 free</a></div></li>
''' for b in BOOKS)
_strip = f'''<div class="cbs" id="combo" data-c='{_js.dumps(_combo)}'><div class="cbs-c" aria-hidden="true">{"".join(f'<img src="img/books/s{b["n"]}.webp" width="464" height="656" alt="">' for b in BOOKS)}</div>
<div class="cbs-t"><h2>Combo: all 8 books together</h2><p>One by one they cost {_in(_sum)}. You save {_in(_save)}.</p></div><b class="bs-p">{_in(COMBO)}</b><a class="btn primary" href="combo.html">Buy the combo</a></div>'''
page("books.html", f"8 trading books in Hinglish, from ₹{_lo} | Stock Market Guru Ji",
     f"Basics, technical analysis, smart money, options, intraday, swing, psychology and practice with 100 charts: 8 online books in simple Hinglish. Chapter 1 of every book is free, then ₹{_lo} to ₹{_hi} one time.",
     f'''<link rel="stylesheet" href="assets/books.css?v=2">
<main>{phead("Books", "8 trading books, written in simple Hinglish", "Chapter 1 of every book is free, without login. Buy a book only if you like it. You pay once for each book.", "Books")}
<section class="bs"><div class="wrap">{_strip}<ul class="bs-g">{_cards}</ul></div></section>
<section class="bs-w"><div class="wrap"><div><h2>Which book first?</h2>
<dl><dt>You are completely new</dt><dd>Book 1, then Book 7</dd><dt>You know the basics and want to read charts</dt><dd>Book 2, then Book 3</dd><dt>You trade options</dt><dd>Book 4</dd><dt>You trade within the day</dt><dd>Book 5</dd><dt>You have a job and cannot watch the screen</dt><dd>Book 6</dd><dt>You have read enough and want practice</dt><dd>Book 8</dd></dl></div>
<div><h2>Before you buy</h2>
<ul><li>The books are written in Hinglish.</li><li>They open on this website. There is no PDF.</li><li>Each book works on 2 of your devices, like a phone and a computer.</li><li>Pay by UPI and send us the UTR number. We check it and open the book, usually within 24 hours, Monday to Saturday.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read the free chapter first.</li><li>This is education only. No book promises any profit.</li></ul></div></div></section></main>''',
     "Courses", quiet=True, tail='<script src="assets/books.js?v=3"></script>\n')

# ---------- all 8 books in one payment ----------
_rows = "".join(f'<li data-b="{b["n"]}"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""><a href="{b["file"]}">{b["t"]}<small>Book {b["n"]} · {b["topic"]}</small></a><b>₹{b["price"]}</b></li>' for b in BOOKS)
page("combo.html", f"Combo: all 8 trading books for ₹{COMBO} | Stock Market Guru Ji",
     f"All 8 trading books in Hinglish with one payment of {_in(COMBO)}. One by one they cost {_in(_sum)}. Chapter 1 of every book is free.",
     f'''<link rel="stylesheet" href="assets/books.css?v=2">
<main>{phead("Combo", "All 8 books, one payment", f"Get all 8 books for {_in(COMBO)}. One by one they cost {_in(_sum)}.", "Combo")}
<section class="cb"><div class="wrap"><div><h2>What you get</h2><ul class="cb-l">{_rows}</ul>
<dl class="cb-t"><dt>Bought one by one</dt><dd>{_in(_sum)}</dd><dt>Combo</dt><dd><b>{_in(COMBO)}</b></dd><dt>You save</dt><dd class="g">{_in(_save)}</dd></dl></div>
<div class="cb-p"><div class="card" id="cbPay"><div class="cb-pr">{_in(COMBO)}</div><p>One payment for 8 books.</p><noscript>Please turn on JavaScript in your browser to buy.</noscript></div>
<ul class="cb-n"><li>The books are written in Hinglish.</li><li>They open on this website. There is no PDF.</li><li>Each book works on 2 of your devices, like a phone and a computer.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read a free chapter first.</li><li>This is education only. No book promises any profit.</li></ul></div></div></section></main>
<script>window.SMGCOMBO = {_js.dumps(_combo)};</script>''',
     "Courses", quiet=True, tail='<script src="assets/combo.js?v=2"></script>\n')

