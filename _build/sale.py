"""The prices of the combo (all 8 books) and the pack (all 8 books and a year of the journal), with a sale on the pack that ends by itself.

Every page holds both prices. A small script in the head sets the class "ny" on <html> until END; the styles then show .ny1 (sale) and hide .ny0.
While the sale is on, the pack costs less than the combo. So each place that offers the combo offers the pack instead (in the scripts: C.s and C.y).
The same numbers are in the Worker (COMBO, PACK, SALE): keep them equal. The names of the sale and its last day: NAME and TILL here, policies.html and hi2.py (policies), SALE in the Worker.
A struck-out price must be real: here it is PACK, the price before and after the sale.
"""
import datetime, json, os
BOOK_PRICES = [b["price"] for b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "books.json"), encoding="utf-8"))]
COMBO, ALL = 799, sum(BOOK_PRICES)
YEAR, PACK, SALE = 399, 999, 699  # a year of the journal; the pack; the pack in the sale. YEAR, PACK and SALE are also in assets/account.js
PACK_APART = COMBO + YEAR  # the combo and the year bought separately
END = int(datetime.datetime(2027, 1, 31, 18, 30, tzinfo=datetime.timezone.utc).timestamp() * 1000)  # midnight after 31 January, India time
NAME, TILL = ("Winter Sale", "विंटर सेल", "Winter Sale"), ("till 31 January", "31 जनवरी तक", "31 ਜਨਵਰੀ ਤੱਕ")  # English, Hindi, Punjabi
assert SALE < PACK < PACK_APART and SALE < COMBO, "The sale pack must cost less than the combo, and the pack less than the combo and a year of the journal"
DATA = {"p": COMBO, "s": SALE, "y": YEAR, "all": BOOK_PRICES}  # s and y: in the sale the offer is the pack, with a year of the journal in it
HEAD = f'<script>if(Date.now()<{END})document.documentElement.classList.add("ny"),window.SMGSALE={END}</script>'
rs = lambda x: f"₹{x:,}"
both = lambda normal, sale: f'<span class="ny0">{normal}</span><span class="ny1">{sale}</span>'
price = both(rs(PACK), rs(SALE))  # the pack
def _tag(was, p):
    off = (was - p) * 100 // was
    return f'<span class="pt"><span class="pd" role="img" aria-label="{off}% off">↓{off}%</span> <s>{was:,}</s> <b>{rs(p)}</b></span>'
tag, sale_tag = _tag(ALL, COMBO), _tag(PACK, SALE)


def hero():
    """The top of pack.html while the sale is on: snow, the books and the time that is left (assets/winter.js counts it down)."""
    box = "".join(f'<span><b data-t="{k}">00</b>{t}</span>' for k, t in (("d", "days"), ("h", "hours"), ("m", "min"), ("s", "sec")))
    fan = "".join(f'<img src="img/books/s{k}.webp" width="464" height="656" alt="" style="--r:{(k - 4.5) * 4}deg;--u:{abs(k - 4.5) ** 2 * 1.3:.1f}px">' for k in range(1, 9))
    return f'''<header class="wsh ny1"><canvas class="wsn" aria-hidden="true"></canvas><div class="wrap"><p class="wsk">{NAME[0]}</p><h1>8 books + Trading Journal for 1 year</h1>
<p class="wsp"><s>{rs(PACK)}</s> <b>{rs(SALE)}</b> <i>{(PACK - SALE) * 100 // PACK}% off</i></p><div class="wsf" aria-hidden="true">{fan}</div>
<div class="wst" data-end role="timer" aria-label="The sale ends at the end of 31 January">{box}</div><a class="btn gold" href="#cbPay">Get the pack</a></div>
<svg class="wsg" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 46C160 6 300 10 470 44s330 44 520 8 300-46 450-12v80H0z" fill="#fff"/><path d="M0 82c200-34 380-16 560 6s420 20 880-18v50H0z" fill="#0f6b43"/></svg>
<img class="wsa" src="img/sale/pine.svg" width="180" height="250" alt=""><img class="wsb" src="img/sale/snowman.svg" width="200" height="250" alt=""><img class="wsc" src="img/sale/gift.svg" width="170" height="150" alt=""><img class="wsd" src="img/sale/pine.svg" width="180" height="250" alt=""></header>'''


def lights(n=20):
    bulbs = "".join(f'<i style="left:{(x + .5) * 100 / n}%;--y:{[4, 11, 15, 11][x % 4]}px;--d:{x % 5 * .5}s" class="c{x % 4}"></i>' for x in range(n))
    return f'<div class="nyl ny1" aria-hidden="true">{bulbs}</div>'
