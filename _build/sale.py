"""The price of the combo (all 8 books), with a sale that starts and ends by itself.

Every page holds both prices. A small script in the head sets the class "ny" on <html> until END; site.css then shows .ny1 (sale) and hides .ny0.
The scripts take C["s"] in place of C["p"] while that class is there. The same numbers are in the Worker (COMBO and SALE): keep them equal.
For a new sale: change SALE and END here and in the Worker, and the words in new_year() below. A struck-out price must be real: here it is the 8 books bought one by one.
"""
import datetime, json, os
BOOK_PRICES = [b["price"] for b in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "books.json"), encoding="utf-8"))]
COMBO, SALE, ALL = 799, 599, sum(BOOK_PRICES)
YEAR, PACK = 399, 999  # a year of the journal, and the pack (all 8 books and that year). The same numbers are in the Worker (PRICE, PACK), and YEAR in assets/account.js
PACK_APART = COMBO + YEAR  # the combo and the year bought separately
END = int(datetime.datetime(2027, 1, 1, 18, 30, tzinfo=datetime.timezone.utc).timestamp() * 1000)  # midnight after 1 January, India time
assert PACK < (SALE if datetime.datetime.now().timestamp() * 1000 < END else COMBO) + YEAR, "The pack must cost less than the combo and a year of the journal"
DATA = {"p": COMBO, "s": SALE, "all": BOOK_PRICES}
HEAD = f'<script>if(Date.now()<{END})document.documentElement.classList.add("ny")</script>'
rs = lambda x: f"₹{x:,}"
both = lambda normal, sale: f'<span class="ny0">{normal}</span><span class="ny1">{sale}</span>'
price = both(rs(COMBO), rs(SALE))
def _tag(p):
    off = (ALL - p) * 100 // ALL
    return f'<span class="pt"><span class="pd" role="img" aria-label="{off}% off">↓{off}%</span> <s>{ALL:,}</s> <b>{rs(p)}</b></span>'
tag = both(_tag(COMBO), _tag(SALE))
def book_tag(p):
    """One book's share of the sale combo, beside its own real price. Say next to it that this is for all 8 books."""
    off = (ALL - SALE) * 100 // ALL
    return f'<span class="pt"><span class="pd" role="img" aria-label="{off}% off">↓{off}%</span> <s>{p}</s> <strong>{rs(round(p * SALE / ALL))}</strong></span>'


def lights(n=20):
    bulbs = "".join(f'<i style="left:{(x + .5) * 100 / n}%;--y:{[4, 11, 15, 11][x % 4]}px;--d:{x % 5 * .5}s" class="c{x % 4}"></i>' for x in range(n))
    return f'<div class="nyl ny1" aria-hidden="true">{bulbs}</div>'


def _skyline():
    """A row of candles along the bottom, rising into the new year."""
    out, y = [], 96
    for x in range(48):
        step = [6, -4, 7, 3, -6, 8, -3, 2][x % 8]
        o = y; c = max(12, min(98, y - step * 1.3 - .5)); y = c; up = c < o
        out.append(f'<g class="{"u" if up else "d"}"><path d="M{x * 25 + 12} {min(o, c) - 7:.0f}V{max(o, c) + 8:.0f}"/><rect x="{x * 25 + 5}" y="{min(o, c):.0f}" width="14" height="{max(3, abs(c - o)):.0f}" rx="2"/></g>')
    return f'<svg class="nyc" viewBox="0 0 1200 110" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">{"".join(out)}</svg>'


def new_year(hi):
    """The New Year part on top of the home page. Seen only while the sale is on."""
    T = lambda en, hn: hn if hi else en
    P = "../" if hi else ""
    fan = "".join(f'<img src="{P}img/books/s{k}.webp" width="464" height="656" alt="" style="--r:{(k - 4.5) * 5}deg;--x:{(k - 4.5) * 2}px;--u:{abs(k - 4.5) ** 2 * 1.6:.1f}px">' for k in range(1, 9))
    tick = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'
    pts = "".join(f"<li>{tick}{t}</li>" for t in (T("Read charts yourself, without tips", "बिना टिप्स के खुद चार्ट पढ़ना सीखें"), T("Know your risk before every trade", "हर ट्रेड से पहले अपना रिस्क जानें"), T("Practise on 100 charts first", "पहले 100 चार्ट पर प्रैक्टिस करें")))
    box = "".join(f'<span><b id="ny{k}">0</b>{t}</span>' for k, t in (("D", T("days", "दिन")), ("H", T("hours", "घंटे")), ("M", T("min", "मिनट")), ("S", T("sec", "सेकंड"))))
    return f'''<section class="nyb ny1" id="ny" data-end="{END}">{_skyline()}<canvas id="nyF" aria-hidden="true"></canvas>{lights()}
<div class="wrap"><div class="nyi"><p class="nyh2">{T("New year, new skill", "नया साल, नई स्किल")}</p><h2>{T("Happy New Year", "नया साल मुबारक")} <em>2027</em></h2><p>{T("Make 2027 the year you learn trading the right way.", "2027 को वह साल बनाएँ जब आप ट्रेडिंग सही तरीके से सीखें।")}</p><ul class="nyp nyh">{pts}</ul></div>
<div class="nys nyh" id="nySale"><div class="nyg" aria-hidden="true">{fan}</div><p><b>{T("New Year Sale", "न्यू ईयर सेल")}</b> {T("All 8 books, lifetime access", "सभी 8 किताबें, लाइफ़टाइम एक्सेस")}</p>{_tag(SALE)}<div class="nyt" role="timer" aria-label="{T("The sale ends at the end of 1 January", "सेल 1 जनवरी की रात 12 बजे खत्म होगी")}">{box}</div><a class="btn gold" href="{P}combo.html">{T("Get all 8 books", "सभी 8 किताबें लें")}</a><small>{T("Till the end of 1 January", "1 जनवरी की रात 12 बजे तक")} · <a href="{P}books.html">{T("Read a free chapter first", "पहले फ्री चैप्टर पढ़ें")}</a></small></div></div></section>
<script>(()=>{{const e=document.getElementById("ny"),$=k=>document.getElementById("ny"+k),E=+e.dataset.end;
(function f(){{const s=Math.floor((E-Date.now())/1e3);if(s<0)return document.documentElement.classList.remove("ny");$("D").textContent=Math.floor(s/86400);$("H").textContent=Math.floor(s/3600)%24;$("M").textContent=Math.floor(s/60)%60;$("S").textContent=s%60;setTimeout(f,1e3)}})();
const c=$("F"),x=c.getContext("2d"),C=["#f5c451","#4ade80","#f87171","#60a5fa","#fff"];let P=[],on=0,n=0,last=0;if(!e.clientHeight||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
const size=()=>{{c.width=e.clientWidth;c.height=e.clientHeight}};size();addEventListener("resize",size);
function boom(){{const X=c.width*(.05+Math.random()*.9),Y=c.height*(.15+Math.random()*.45),k=C[Math.random()*5|0],m=c.width<700?26:44;for(let i=0;i<m;i++){{const a=i/m*6.283,v=1.4+Math.random()*1.5;P.push([X,Y,Math.cos(a)*v,Math.sin(a)*v,1,k])}}}}
function draw(t){{if(!on)return;requestAnimationFrame(draw);if(t-last<30)return;last=t;if(n--<=0){{boom();n=26}}x.clearRect(0,0,c.width,c.height);P=P.filter(p=>p[4]>0);for(const p of P){{p[0]+=p[2];p[1]+=p[3];p[2]*=.97;p[3]=p[3]*.97+.03;p[4]-=.017;x.globalAlpha=Math.max(0,p[4]);x.fillStyle=p[5];x.beginPath();x.arc(p[0],p[1],1.9,0,7);x.fill()}}}}
new IntersectionObserver(r=>{{const w=on;on=r[0].isIntersecting?1:0;if(on&&!w)requestAnimationFrame(draw)}}).observe(e)}})()</script>
'''
