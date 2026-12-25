"""book.html: the online book "Trading: Zero Se Discipline Tak" (₹99, one time), in Hinglish. One page for both languages.

Only the free chapter 1 and the list of chapters are here (book_free.json). NEVER put the paid chapters in this repo: it is public.
They are in the Worker's KV under "book"; the owner sends the file book.json to the Telegram bot to change them.
"""
import json as _js
_bk = _js.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "book_free.json"), encoding="utf-8"))
_data = _js.dumps({"t": "Trading: Zero Se Discipline Tak", "price": 99, "ch": _bk["toc"]}, ensure_ascii=False).replace("</", "<\\/")
_list = "".join(f"<li>{c['t']}: {c['s']}</li>" for c in _bk["toc"])
_book = f'''<link rel="stylesheet" href="assets/book.css?v=6">
<main class="bk" id="book" lang="hi-Latn"><span id="1"></span>
  <div class="btop"><div><button id="bHome" class="bic" type="button">Home</button><button id="bToc" type="button" aria-expanded="false" aria-controls="bSide">Chapters</button><h1>Trading: Zero Se Discipline Tak</h1><span id="bWhere"></span><button class="bic" id="bSnd" type="button" aria-pressed="true">Awaaz</button><button class="bic" id="bFull" type="button" hidden>Poori screen</button></div></div><div class="bbar"><i id="bBar"></i></div>
  <div class="blay"><nav class="bside" id="bSide" aria-label="Chapters"><h2>Chapters<button id="bClose" type="button" aria-label="Band karo">×</button></h2><div id="bList"></div></nav>
  <div class="bbook" id="bBook"><span class="bstk"></span><div id="bPage"><section class="bpage"><h2>Trading: Zero Se Discipline Tak</h2><ol>{_list}</ol></section></div><button class="bedge pv" type="button" tabindex="-1" aria-hidden="true"></button><button class="bedge nx" type="button" tabindex="-1" aria-hidden="true"></button></div></div>
  <div class="bnav"><button id="bPv" type="button">Back</button><span id="bNo" aria-live="polite"></span><button id="bOne" type="button">Chapter 1</button><button id="bNx" type="button">Next</button></div>
</main>
<template id="bFree">{"".join(f"<div>{p}</div>" for p in _bk["free"])}</template>
<script>window.SMGBOOK = {_data};</script>'''
page("book.html", "Trading: Zero Se Discipline Tak, 12 chapter Hinglish mein, ₹99 | Stock Market Guru Ji",
     "Share market, candlestick, support resistance, FVG, options aur risk: 12 chapter seedhi Hinglish mein, chart, picture aur quiz ke saath. Chapter 1 free, poori book ₹99 ek baar.",
     _book, "Courses", quiet=True, tail='<script src="assets/book.js?v=6"></script>\n')
