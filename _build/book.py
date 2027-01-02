"""The 8 online books, in Hinglish. One page for both languages: books.html (all books), book.html (book 1) and book-2.html to book-8.html.

books.json has the price, topic and one line of each book. Only the free chapter 1 and the chapter list of each book are here
(book_free.json, book_free2.json …). NEVER put the paid chapters in this repo: it is public.
They are in the Worker's KV under "book", "book2" …; the owner sends book.json, book2.json … to the Telegram bot to change them.
The prices are also in the Worker (BOOKS, COMBO and SALE; see sale.py): keep both the same.
"""
import json as _js, re as _re
_dir = os.path.dirname(os.path.abspath(__file__))
_rd = lambda f: _js.load(open(os.path.join(_dir, f), encoding="utf-8"))
BOOKS = _rd("books.json")
_LG = _rd("book_lang.json")  # Hinglish text → [English, Hindi]: chapter names, one-liners and the free chapters
def _tr(h, i):
    """The free chapter in English (i=0) or Hindi (i=1). A text without an entry stays as it is (numbers, MARKET, BOS …)."""
    h = _re.sub(r'((?:alt|data-w|placeholder|aria-label)=")([^"]+)(")', lambda m: m[1] + _LG.get(m[2], [m[2]] * 2)[i].replace('"', "&quot;") + m[3], h)
    return "".join(_LG[c][i] if c in _LG else c for c in _re.split(r"(<(?!/?(?:b|span|em|br|strong|i|u)\b)[^>]+>)", h))
import sale as _sale  # the prices of the combo and the pack, and the sale on the pack
COMBO, _combo = _sale.COMBO, _sale.DATA
YEAR, PACK, _APART = _sale.YEAR, _sale.PACK, _sale.PACK_APART
_in = lambda x: f"₹{x:,}"  # up to 99,999
_sum = sum(_combo["all"]); _save = _in(_sum - COMBO); _SP = _sale.SALE; _nyk = f'<b class="nyk ny1">{_sale.NAME[0]}, {_sale.TILL[0]}</b>'
# What Google reads about a book (schema.org). The prices come from books.json and sale.py; nothing here may differ from what the page shows.
_S = "https://stockmarketguruji.co.in/"; _ORG = {"@type": "Organization", "name": "Stock Market Guru Ji", "url": _S}
def _offer(price, url): return {"@type": "Offer", "price": price, "priceCurrency": "INR", "availability": "https://schema.org/InStock", "url": url, "seller": _ORG}
def _ldj(*things): return "".join('<script type="application/ld+json">' + _js.dumps({"@context": "https://schema.org", **t}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n" for t in things)
def _crumb(*steps): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": _S + u} for i, (n, u) in enumerate((("Home", ""), *steps), 1)]}
def _cover(k): return _S + ("img/book-cover.webp" if k == 1 else f"img/books/cover{k}.webp")
_lang = lambda b: [{"hl": "hi-Latn"}.get(x, x) for x in b.get("full", ["hl"])]
_cart_js = "<script>window.SMGSHOP = " + _js.dumps({"b": [[b.get("t") or _rd(f"book_free{b['n'] if b['n'] > 1 else ''}.json")["t"], b["price"], f"book-{b['n']}.html" if b["n"] > 1 else "book.html"] for b in BOOKS], "p": COMBO, "s": _SP}, ensure_ascii=False) + '</script><script src="assets/cart.js?v=2"></script>\n'  # the cart
for _b in BOOKS:
    _k = _b["n"]; _x = str(_k) if _k > 1 else ""
    _bk = _rd(f"book_free{_x}.json"); _b.setdefault("t", _bk.get("t")); _b["toc"] = _bk["toc"]
    _b["file"] = f"book-{_k}.html" if _k > 1 else "book.html"; _b["pages"] = sum(c["p"] for c in _bk["toc"])
    _T, _N = _b["t"], len(_bk["toc"])
    _info = {"id": _k, "t": _T, "price": _b["price"], "combo": _combo, "ch": _bk["toc"], "full": _full(_b).split(","), "ben": _ben.BOOK[_k],
             "lc": {l: [[_LG[c["t"]][i], _LG[c["s"]][i]] for c in _bk["toc"]] for i, l in enumerate(("en", "hi"))}}
    if _k > 1: _info["cover"] = f"img/books/cover{_k}.webp"; _info["alt"] = _b["topic"]
    _data = _js.dumps(_info, ensure_ascii=False).replace("</", "<\\/")
    _list = "".join(f"<li>{c['t']}: {c['s']}</li>" for c in _bk["toc"])
    _book = f'''<link rel="stylesheet" href="assets/book.css?v=12"><link rel="stylesheet" href="assets/booklang.css?v=3">
<main class="bk" id="book"><span id="1"></span>
  <div class="btop"><div><button id="bHome" class="bic" type="button">Home</button><button id="bToc" type="button" aria-expanded="false" aria-controls="bSide">Chapters</button><h1>{_T}</h1><span id="bWhere"></span><button class="bic" id="bSnd" type="button" aria-pressed="true">Sound</button><button class="bic" id="bFull" type="button" hidden>Full screen</button></div></div><div class="blt" role="group" aria-label="Language of the book" id="bLang"><span>Read in</span><button type="button" data-lg="en">English</button><button type="button" data-lg="hi" lang="hi">हिंदी</button><button type="button" data-lg="hl">Hinglish</button></div><div class="bbar"><i id="bBar"></i></div>
  <div class="blay"><nav class="bside" id="bSide" aria-label="Chapters"><h2>Chapters<button id="bClose" type="button" aria-label="Close">×</button></h2><div id="bList"></div></nav>
  <div class="bbook" id="bBook"><span class="bstk"></span><div id="bPage" lang="hi-Latn"><section class="bpage"><h2>{_T}</h2><ol>{_list}</ol></section></div><button class="bedge pv" type="button" tabindex="-1" aria-hidden="true"></button><button class="bedge nx" type="button" tabindex="-1" aria-hidden="true"></button></div></div>
  <div class="bnav"><button id="bPv" type="button">Back</button><span id="bNo" aria-live="polite"></span><button id="bOne" type="button">Chapter 1</button><button id="bNx" type="button">Next</button></div>
</main>
<template id="bFree">{"".join(f"<div>{p}</div>" for p in _bk["free"])}</template>
{"".join(f'<template id="bFree-{l}">' + "".join(f"<div>{_tr(p, i)}</div>" for p in _bk["free"]) + "</template>" for i, l in enumerate(("en", "hi")))}
<script>window.SMGBOOK = {_data};</script>'''
    _in3 = "English, Hindi and Hinglish" if len(_full(_b).split(",")) == 3 else ""  # languages of the whole book, for the title and description
    page(_b["file"], f"{_T}, {_N} chapters in {_in3 or 'Hinglish'}, ₹{_b['price']} | Stock Market Guru Ji",
         ("Share market, candlesticks, support and resistance, FVG, options and risk: 12 chapters in simple Hinglish with charts, pictures and quizzes. Chapter 1 is free, full book ₹99 one time." if _k == 1 else
          f"{_b['topic']}: {_b['line']} {_N} chapters in {_in3 or 'simple Hinglish'}. Chapter 1 is free, full book ₹{_b['price']} one time."),
         _book, "Books", quiet=True, tail=_cart_js + '<script src="assets/book.js?v=18"></script>\n',
         ld=_ldj({"@type": ["Product", "Book"], "name": _T, "description": f"{_b['topic']}: {_b['line']}", "image": [_cover(_k), _S + f"img/share/{_b['file'][:-5]}.jpg"], "url": _S + _b["file"], "sku": f"smg-book-{_k}",
                  "brand": {"@type": "Brand", "name": "Stock Market Guru Ji"}, "publisher": _ORG, "bookFormat": "https://schema.org/EBook", "inLanguage": _lang(_b), "numberOfPages": _b["pages"], "about": _b["topic"],
                  "offers": _offer(_b["price"], _S + _b["file"])}, _crumb(("Books", "books.html"), (_T, _b["file"]))))

# ---------- all the books ----------
_ltext = ("The full books are in Hinglish. Chapter 1 is also in English and Hindi." if not any(len(b.get("full", [])) > 1 for b in BOOKS)
          else "Every book is in English, Hindi and Hinglish. One payment opens all three." if all(len(b.get("full", [])) == 3 for b in BOOKS)
          else "Every book is in Hinglish, and Chapter 1 also in English and Hindi. Some full books are in English and Hindi too: tap a book to see its languages.")
_lo, _hi = min(b["price"] for b in BOOKS), max(b["price"] for b in BOOKS)
_dk = lambda b: f'data-book="{b["n"]}" data-full="{_full(b)}" data-t="{b["t"]}"'
_cards = "".join(f'''<li class="bs-b" data-b="{b["n"]}"><a class="bs-c" href="{b["file"]}" {_dk(b)} tabindex="-1" aria-hidden="true"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""{' loading="lazy"' if b["n"] > 4 else ""}></a>
<div class="bs-i"><small>Book {b["n"]} · {b["topic"]}</small><h2><a href="{b["file"]}" {_dk(b)}>{b["t"]}</a></h2><ul class="bs-l">{"".join(f"<li>{x}</li>" for x in _ben.BOOK[b["n"]])}</ul><p class="bs-m">{len(b["toc"])} chapters · {b["pages"]} pages</p>
<div class="bs-f"><b class="bs-p">₹{b["price"]}<small>Lifetime access</small></b><a class="btn primary bs-buy" href="{b["file"]}#2" aria-label="Buy: {b["t"]}">Buy</a></div><button class="bs-add" type="button" data-add="{b["n"]}">Add to cart</button><a class="bs-free" href="{b["file"]}#1" {_dk(b)}>Read Chapter 1 free</a></div></li>
''' for b in BOOKS)
_strip = f'''<div class="cbs ny0" id="combo" data-c='{_js.dumps(_combo)}'><div class="cbs-c" aria-hidden="true">{"".join(f'<img src="img/books/s{b["n"]}.webp" width="464" height="656" alt="">' for b in BOOKS)}</div>
<div class="cbs-t"><h2>Combo: all 8 books together</h2><p>One by one they cost {_in(_sum)}. You save {_save}. Pay once, lifetime access.</p></div><span class="bs-p">{_sale.tag}</span><a class="btn primary" href="combo.html">Buy the combo</a></div>
<div class="cbs ny1" id="sale"><div class="cbs-c" aria-hidden="true">{"".join(f'<img src="img/books/s{b["n"]}.webp" width="464" height="656" alt="">' for b in BOOKS)}</div>
<div class="cbs-t">{_nyk}<h2>All 8 books + Trading Journal for 1 year</h2><p>The normal price is {_in(PACK)}. You save {_in(PACK - _SP)}. Lifetime access to the books, and 12 months of the journal.</p></div><span class="bs-p">{_sale.sale_tag}</span><a class="btn primary" href="pack.html">Get the pack</a></div>
<p class="bs-k ny0" id="pack">Want the Trading Journal too? <a href="pack.html">All 8 books and 1 year of Premium for {_in(PACK)}</a></p>
<p class="bs-k">Want only some books? Tap <b>Add to cart</b> on each one, then pay once for all of them.</p>'''
page("books.html", f"8 trading books in English, Hindi and Hinglish, from ₹{_lo} | Stock Market Guru Ji",
     f"Basics, technical analysis, smart money, options, intraday, swing, psychology and practice with 100 charts: 8 online books in English, Hindi and Hinglish. Chapter 1 of every book is free, then ₹{_lo} to ₹{_hi} one time.",
     f'''<link rel="stylesheet" href="assets/books.css?v=10">
<link rel="stylesheet" href="assets/booklang.css?v=3">
<main>{_sale.lights()}{phead("Books", "8 trading books, in simple words", "Chapter 1 of every book is free, without login, in English, Hindi or Hinglish. Buy a book only if you like it. Pay once, lifetime access.", "Books")}
<section class="bs"><div class="wrap">{_strip}<ul class="bs-g">{_cards}</ul></div></section>
<section class="bnw"><div class="wrap">{_ben.section(False, _NCH, _NPG)}</div></section>
<section class="bs-w"><div class="wrap"><div><h2>Which book first?</h2>
<dl><dt>You are completely new</dt><dd>Book 1, then Book 7</dd><dt>You know the basics and want to read charts</dt><dd>Book 2, then Book 3</dd><dt>You trade options</dt><dd>Book 4</dd><dt>You trade within the day</dt><dd>Book 5</dd><dt>You have a job and cannot watch the screen</dt><dd>Book 6</dd><dt>You have read enough and want practice</dt><dd>Book 8</dd></dl></div>
<div><h2>Before you buy</h2>
<ul><li><b>Lifetime access:</b> you pay once, and the book does not expire. There is no monthly fee.</li><li>{_ltext}</li><li>They open on this website. There is no PDF.</li><li>Each book works on 2 of your devices, like a phone and a computer.</li><li>Pay by UPI and send us the UTR number. We check it and open the book, usually within 24 hours, Monday to Saturday.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read the free chapter first.</li><li>This is education only. No book promises any profit.</li></ul></div></div></section></main>''',
     "Books", quiet=True, tail=_cart_js + '<script src="assets/books.js?v=8"></script>\n',
     ld=_ldj({"@type": "ItemList", "name": "Trading books", "numberOfItems": len(BOOKS), "itemListElement": [{"@type": "ListItem", "position": b["n"], "name": b["t"], "url": _S + b["file"]} for b in BOOKS]}, _crumb(("Books", "books.html"))))

# ---------- all 8 books in one payment ----------
_rows = "".join(f'<li data-b="{b["n"]}"><img src="img/books/s{b["n"]}.webp" width="464" height="656" alt=""><a href="{b["file"]}" {_dk(b)}>{b["t"]}<small>Book {b["n"]} · {b["topic"]}</small><small class="cb-b">{_ben.BOOK[b["n"]][0]}</small></a><b>₹{b["price"]}</b></li>' for b in BOOKS)
page("combo.html", f"Combo: all 8 trading books, one payment | Stock Market Guru Ji",
     f"All 8 trading books in English, Hindi and Hinglish with one payment. One by one they cost {_in(_sum)}. Chapter 1 of every book is free.",
     f'''<link rel="stylesheet" href="assets/books.css?v=10">
<link rel="stylesheet" href="assets/booklang.css?v=3">
<main>{_sale.lights()}{phead("Combo", "All 8 books, one payment", _sale.both(f"Get all 8 books for {_in(COMBO)}. One by one they cost {_in(_sum)}.", f"{_sale.NAME[0]}: all 8 books and a year of the Trading Journal for {_in(_SP)}, {_sale.TILL[0]}."), "Combo")}
<section class="cb"><div class="wrap"><div><h2>What you get</h2><ul class="cb-l">{_rows}</ul>
<dl class="cb-t"><dt>Bought one by one</dt><dd>{_in(_sum)}</dd><dt>Combo</dt><dd><b>{_in(COMBO)}</b></dd><dt class="ny0">You save</dt><dd class="g ny0">{_save}</dd><dt class="ny1">{_sale.NAME[0]}: all 8 books + journal for a year</dt><dd class="g ny1">{_in(_SP)}</dd></dl></div>
<div class="cb-p"><div class="card" id="cbPay"><div class="ny0"><div class="cb-pr">{_sale.tag}</div><p>One payment for 8 books. <b>Lifetime access.</b></p><p class="bs-k">With 1 year of the Trading Journal: <a href="pack.html">{_in(PACK)}</a></p></div><div class="ny1">{_nyk}<div class="cb-pr">{_sale.sale_tag}</div><p>In the sale, the pack costs less than the combo ({_in(COMBO)}). You get the same 8 books with <b>lifetime access</b>, and the Trading Journal for <b>12 months</b>.</p><a class="btn primary" href="pack.html">Get the pack for {_in(_SP)}</a></div><noscript>Please turn on JavaScript in your browser to buy.</noscript></div>
<ul class="cb-n"><li><b>Lifetime access:</b> you pay once, and the books do not expire. There is no monthly fee.</li><li>{_ltext}</li><li>They open on this website. There is no PDF.</li><li>Each book works on 2 of your devices, like a phone and a computer.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read a free chapter first.</li><li>This is education only. No book promises any profit.</li></ul></div></div></section>
<section class="bnw"><div class="wrap">{_ben.section(False, _NCH, _NPG)}</div></section></main>
<script>window.SMGCOMBO = {_js.dumps(_combo)};</script>''',
     "Books", quiet=True, tail='<script src="assets/combo.js?v=6"></script>\n',
     ld=_ldj({"@type": "Product", "name": "Combo: all 8 trading books", "description": "All 8 online trading books in English, Hindi and Hinglish with one payment.", "image": [_S + "img/share/combo.jpg"], "url": _S + "combo.html", "sku": "smg-combo",
              "brand": {"@type": "Brand", "name": "Stock Market Guru Ji"}, "offers": _offer(COMBO, _S + "combo.html")}, _crumb(("Books", "books.html"), ("Combo", "combo.html"))))

# ---------- all 8 books and a year of the journal in one payment ----------
_pack_pts = ["Log every trade and see your P&amp;L, win rate and monthly report", "See which mistakes cost you the most", "Works on 2 of your devices, also without internet"]
page("pack.html", "8 trading books + Trading Journal for 1 year, one payment | Stock Market Guru Ji",
     f"All 8 trading books with lifetime access and the Trading Journal Premium for 12 months: {_in(PACK)} in one payment ({_in(_SP)} in the {_sale.NAME[0]}, {_sale.TILL[0]} 2027). The combo and the journal cost {_in(_APART)} separately.",
     f'''<link rel="stylesheet" href="assets/books.css?v=10">
<link rel="stylesheet" href="assets/booklang.css?v=3">
<main>{_sale.hero()}<div class="ny0">{phead("Books and Journal pack", "8 books + Trading Journal for 1 year", f"Learn from the books and write down your own trades. Both for {_sale.price}, in one payment.", "Books and Journal pack")}</div>
<section class="cb pk"><div class="wrap"><div><h2>What you get</h2><ul class="cb-l">{_rows}<li><a href="journal.html">Trading Journal Premium, 12 months{"".join(f'<small class="cb-b">{x}</small>' for x in _pack_pts)}</a><b>{_in(YEAR)}</b></li></ul>
<dl class="cb-t"><dt>Books one by one + journal for a year</dt><dd>{_in(_sum + YEAR)}</dd><dt>Combo + journal for a year</dt><dd>{_in(_APART)}</dd><dt class="ny1">This pack, normal price</dt><dd class="ny1">{_in(PACK)}</dd><dt>{_sale.both("This pack", f"This pack in the {_sale.NAME[0]}, {_sale.TILL[0]}")}</dt><dd><b>{_sale.price}</b></dd><dt>You save, compared with the combo and the journal</dt><dd class="g">{_sale.both(_in(_APART - PACK), _in(_APART - _SP))}</dd></dl></div>
<div class="cb-p"><div class="card" id="cbPay">{_nyk}<div class="cb-pr">{_sale.both(f'<span class="pt"><s>{_APART:,}</s> <b>{_in(PACK)}</b></span>', _sale.sale_tag)}</div><p>One payment. Books: <b>lifetime access</b>. Journal: <b>12 months</b>.</p><noscript>Please turn on JavaScript in your browser to buy.</noscript></div>
<ul class="cb-n"><li><b>Books:</b> you pay once, and they do not expire. {_ltext}</li><li><b>Journal:</b> Premium runs for 12 months from the day we switch it on. Is your Premium on already? The 12 months are added after it.</li><li>Nothing renews by itself. After 12 months you decide.</li><li>The books open on this website. There is no PDF. Each book works on 2 of your devices.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read a free chapter first.</li><li>This is education only. It does not promise any profit.</li></ul></div></div></section></main>
<script>window.SMGCOMBO = {_js.dumps({"p": PACK, "s": _SP, "all": _combo["all"], "plan": "pack", "year": YEAR})};</script>''',
     "Books", quiet=True, tail='<script src="assets/combo.js?v=6"></script>\n',
     ld=_ldj({"@type": "Product", "name": "8 trading books and Trading Journal Premium for 12 months", "description": "All 8 online trading books with lifetime access, and the Trading Journal Premium for 12 months.", "image": [_S + "img/share/combo.jpg"], "url": _S + "pack.html", "sku": "smg-pack",
              "brand": {"@type": "Brand", "name": "Stock Market Guru Ji"}, "offers": _offer(PACK, _S + "pack.html")}, _crumb(("Books", "books.html"), ("Books and Journal pack", "pack.html")))  # the normal price; while the sale is on, this script puts in the sale price, as on the page itself
     + f'<script>if(Date.now()<{_sale.END}){{const e=document.querySelector("script[type=\'application/ld+json\']"),d=JSON.parse(e.textContent);d.offers.price={_sale.SALE};d.offers.priceValidUntil=new Date({_sale.END}).toISOString();e.textContent=JSON.stringify(d)}}</script>\n')

# ---------- the cart ----------
page("cart.html", "Your book cart | Stock Market Guru Ji", "Choose the books you want and pay for all of them in one payment.",
     f'''<link rel="stylesheet" href="assets/books.css?v=10">
<main>{phead("Cart", "Your book cart", "Choose the books you want and pay for all of them in one payment.", "Cart")}
<section class="cb"><div class="wrap" id="cart"><div><p>Opening your cart…</p><noscript>Please turn on JavaScript in your browser to buy.</noscript></div></div>
<div class="wrap ctn"><ul class="cb-n"><li>You pay once, and the books do not expire. {_ltext}</li><li>They open on this website. There is no PDF. Each book works on 2 of your devices.</li><li>Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>), so please read a free chapter first.</li><li>This is education only. No book promises any profit.</li></ul></div></section></main>''',
     "Books", private=True, quiet=True, tail=_cart_js)
