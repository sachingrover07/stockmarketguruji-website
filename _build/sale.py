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
HEAD = f'<script>if(Date.now()<{END})document.documentElement.classList.add("ny")</script>'
rs = lambda x: f"₹{x:,}"
both = lambda normal, sale: f'<span class="ny0">{normal}</span><span class="ny1">{sale}</span>'
price = both(rs(PACK), rs(SALE))  # the pack
def _tag(was, p):
    off = (was - p) * 100 // was
    return f'<span class="pt"><span class="pd" role="img" aria-label="{off}% off">↓{off}%</span> <s>{was:,}</s> <b>{rs(p)}</b></span>'
tag, sale_tag = _tag(ALL, COMBO), _tag(PACK, SALE)


def lights(n=20):
    bulbs = "".join(f'<i style="left:{(x + .5) * 100 / n}%;--y:{[4, 11, 15, 11][x % 4]}px;--d:{x % 5 * .5}s" class="c{x % 4}"></i>' for x in range(n))
    return f'<div class="nyl ny1" aria-hidden="true">{bulbs}</div>'
