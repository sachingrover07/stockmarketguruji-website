"""The price of the combo (all 8 books), with a sale that starts and ends by itself.

Every page holds both prices. A small script in the head sets the class "ny" on <html> until END; site.css then shows .ny1 (sale) and hides .ny0.
The scripts take C["s"] in place of C["p"] while that class is there. The same numbers are in the Worker (COMBO and SALE): keep them equal.
For a new sale: change SALE and END here and in the Worker, and the words in new_year() below. A struck-out price must be real: here it is the 8 books bought one by one.
"""
import datetime, json, os
BOOK_PRICES = [b["price"] for b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "books.json"), encoding="utf-8"))]
COMBO, SALE, ALL = 799, 599, sum(BOOK_PRICES)
END = int(datetime.datetime(2027, 1, 1, 18, 30, tzinfo=datetime.timezone.utc).timestamp() * 1000)  # midnight after 1 January, India time
DATA = {"p": COMBO, "s": SALE, "all": BOOK_PRICES}
HEAD = f'<script>if(Date.now()<{END})document.documentElement.classList.add("ny")</script>'
rs = lambda x: f"₹{x:,}"
both = lambda normal, sale: f'<span class="ny0">{normal}</span><span class="ny1">{sale}</span>'
price = both(rs(COMBO), rs(SALE))
def _tag(p):
    off = (ALL - p) * 100 // ALL
    return f'<span class="pt"><span class="pd" role="img" aria-label="{off}% off">↓{off}%</span> <s>{ALL:,}</s> <b>{rs(p)}</b></span>'
tag = both(_tag(COMBO), _tag(SALE))


def new_year(hi):
    """The New Year part on top of the home page. Seen only while the sale is on."""
    T = lambda en, hn: hn if hi else en
    P = "../" if hi else ""
    bulbs = "".join(f'<i style="left:{x * 5 + 2.5}%;--y:{[4, 11, 15, 11][x % 4]}px;--d:{x % 5 * .5}s" class="c{x % 4}"></i>' for x in range(20))
    ray = "".join(f'<path d="M0-16V-{54 if a % 2 else 42}" transform="rotate({a * 30})"/>' for a in range(12))
    fire = "".join(f'<svg class="nyf f{n}" viewBox="-60 -60 120 120" aria-hidden="true"><g>{ray}</g></svg>' for n in (1, 2, 3))
    return f'''<section class="nyb ny1" id="ny" data-end="{END}"><div class="nyl" aria-hidden="true">{bulbs}</div>{fire}
<div class="wrap"><div><h2>{T("Happy New Year <em>2027</em>", "नया साल मुबारक <em>2027</em>")}</h2><p>{T("Start the year with learning.", "नए साल की शुरुआत सीखने से करें।")}</p></div>
<div class="nys" id="nySale"><p><b>{T("New Year Sale", "न्यू ईयर सेल")}</b> {T("All 8 trading books, lifetime access", "ट्रेडिंग की सभी 8 किताबें, लाइफ़टाइम एक्सेस")}</p>{_tag(SALE)}<a class="btn gold" href="{P}combo.html">{T("Get all 8 books", "सभी 8 किताबें लें")}</a><small>{T("Till the end of 1 January", "1 जनवरी की रात 12 बजे तक")}<span id="nyT"></span></small></div></div></section>
<script>(()=>{{const e=document.getElementById("ny"),t=document.getElementById("nyT"),E=+e.dataset.end;(function f(){{const m=Math.floor((E-Date.now())/6e4);if(m<0)return document.documentElement.classList.remove("ny");const d=Math.floor(m/1440),h=Math.floor(m/60)%24;t.textContent=" · "+{T('(d?d+(d>1?" days ":" day "):"")+h+" h "+m%60+" min left"', '(d?d+" दिन ":"")+h+" घंटे "+m%60+" मिनट बाकी"')};setTimeout(f,3e4)}})()}})()</script>
'''
