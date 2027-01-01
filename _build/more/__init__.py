"""The longer part of each free lesson (1 Jan 2027, AdSense said "Low value content"): en.txt, hi.txt, pa.txt, drawings below.

Text format, one block a line:  === lesson id | ## heading | "- " and "1. " lists | "> " example box (lines together)
| "| a | b" table, first row is the heading | "!name|caption" a drawing | "? question :: answer" | anything else is a paragraph. **bold**.
All three languages must have the same blocks in the same order; check() stops the build if they do not.
Trading words inside the drawings stay English in every language. Prices in the drawings are made up.
"""
import os, re
G, R, N, M, B = "#16a34a", "#dc2626", "#0b2545", "#64748b", "#2563eb"
_dir = os.path.dirname(os.path.abspath(__file__))

def t(x, y, s, c=N, a="middle", z=15, w=600): return f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-size="{z}" font-weight="{w}">{s}</text>'
def ln(x1, y1, x2, y2, c=M, w=1.5, d=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{d}{chr(34)}" if d else ""}/>'
def box(x, y, w, h, f, r=6, s="none", o=1): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" fill-opacity="{o}"/>'
def cn(x, o, h, l, c, w=14):  # a candle from y positions
    k = G if c < o else R
    return ln(x, h, x, l, k, 2) + box(x - w / 2, min(o, c), w, max(abs(o - c), 2), k, 2)
def run(pts, x0, dx, w=13):  # candles through closing prices (y positions)
    s = ""
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]; e = 5 + (i * 7) % 8
        s += cn(x0 + i * dx, a, min(a, b) - e, max(a, b) + (13 - e), b, w)
    return s
def svg(h, s): return f'<svg viewBox="0 0 700 {h}" role="img" aria-label="ALT" font-family="inherit">{s}</svg>'

def flow():
    s = ""
    for i, (a, b) in enumerate((("You", "Buy order"), ("Broker", "checks"), ("Exchange", "NSE / BSE"), ("Trade", "matched"), ("Demat", "T+1 day"))):
        x = 8 + i * 139
        s += box(x, 30, 116, 76, "#eff6ff" if i < 4 else "#f0fdf4", 12, B if i < 4 else G) + t(x + 58, 64, a, z=17, w=800) + t(x + 58, 88, b, M, z=14)
        if i < 4: s += ln(x + 118, 68, x + 132, 68, N, 2.5) + f'<path d="M{x+130} 62l9 6-9 6z" fill="{N}"/>'
    return svg(136, s)
def book():
    s = t(175, 26, "BID (buyers)", G, z=17, w=800) + t(525, 26, "ASK (sellers)", R, z=17, w=800)
    for i, (p, q, p2, q2) in enumerate((("100.00", 400, "100.10", 200), ("99.90", 350, "100.20", 300), ("99.80", 600, "100.50", 500))):
        y = 44 + i * 42
        s += box(320 - q * .42, y, q * .42, 32, G, 4, o=.18) + t(310, y + 22, "₹" + p, N, "end", 16, 700) + t(20, y + 22, q, M, "start")
        s += box(380, y, q2 * .42, 32, R, 4, o=.18) + t(390, y + 22, "₹" + p2, N, "start", 16, 700) + t(680, y + 22, q2, M, "end")
    return svg(206, s + ln(320, 180, 380, 180, B, 2.5) + t(350, 200, "spread ₹0.10", B))
def anatomy():
    s = ""
    for x, top, bot, a, b, k in ((200, 70, 180, "Close", "Open", G), (500, 70, 180, "Open", "Close", R)):
        s += ln(x, 30, x, 225, k, 4) + box(x - 32, top, 64, bot - top, k, 4) + t(x + 48, 36, "High", a="start") + t(x + 48, 228, "Low", a="start") + t(x + 48, top + 8, a, a="start") + t(x + 48, bot + 2, b, a="start")
        s += t(x - 48, 130, "Body", M, "end") + t(x - 48, 54, "Wick", M, "end") + t(x - 48, 208, "Wick", M, "end")
    return svg(245, s)
def shapes():
    s = ""
    for i, (n, o, h, l, c) in enumerate((("Long body", 165, 32, 170, 38), ("Doji", 100, 35, 165, 98), ("Hammer", 62, 35, 170, 42), ("Shooting star", 148, 30, 172, 166))):
        x = 95 + i * 170; s += cn(x, o, h, l, c, 34) + t(x, 205, n, z=16)
    return svg(220, s)
def levels():
    p = [70, 92, 120, 150, 176, 160, 128, 92, 62, 84, 118, 152, 178, 150, 122, 90, 60, 88, 120, 156, 177, 158, 130, 104]
    return svg(232, box(10, 38, 680, 24, R, 4, o=.16) + box(10, 172, 680, 24, G, 4, o=.18) + t(682, 30, "Resistance", R, "end", 16, 800) + t(682, 216, "Support", G, "end", 16, 800) + run(p, 30, 27))
def flip():
    p = [190, 165, 140, 118, 142, 168, 150, 120, 140, 128, 92, 64, 50, 72, 96, 84, 58, 40, 28]
    return svg(232, box(10, 98, 680, 22, B, 4, o=.15) + ln(370, 78, 370, 200, M, 1.5, "5 5") + t(160, 86, "Old resistance", R, z=16, w=800) + t(560, 142, "Now support", G, z=16, w=800) + t(380, 198, "Breakout", M, "start") + run(p, 40, 33))
def payoff():
    X = lambda p: 60 + (p - 24700) * .8; Y = lambda v: 150 - v * .4
    s = ln(60, Y(0), 690, Y(0), M, 1.5) + f'<path d="M{X(25000)} {Y(-100)}L{X(25100)} {Y(0)}H{X(24700)}V{Y(-100)}z" fill="{R}" fill-opacity=".14"/><path d="M{X(25100)} {Y(0)}L{X(25400)} {Y(300)}V{Y(0)}z" fill="{G}" fill-opacity=".16"/>'
    s += f'<path d="M{X(24700)} {Y(-100)}H{X(25000)}L{X(25400)} {Y(300)}" fill="none" stroke="{N}" stroke-width="3.5"/>'
    s += t(4, Y(-100) + 24, "−₹100", R, "start", 14) + t(50, Y(0) + 5, "0", M, "end", 14) + t(X(25400) + 6, Y(300) + 6, "+₹300", G, "start", 15)
    for p in (24800, 25000, 25100, 25250, 25400): s += ln(X(p), Y(0) - 4, X(p), Y(0) + 4, N) + t(X(p), 222, f"{p:,}", M, z=14)
    return svg(232, s + t(X(25100) + 8, Y(0) + 22, "Break-even 25,100", B, "start", 15, 800) + t(X(24850), Y(-100) - 10, "Loss", R, z=15) + t(X(25335), Y(70), "Profit", G, z=15))
def bars(rows, top, k=R, z=170):
    s = ""
    for i, (a, v, lab) in enumerate(rows):
        x = 60 + i * (620 // len(rows)); w = 620 // len(rows) - 50; h = v / top * z
        s += box(x, 205 - h, w, h, k if isinstance(k, str) else k[i], 5, o=.8) + t(x + w / 2, 197 - h, lab, N, z=16, w=800) + t(x + w / 2, 228, a, M, z=15)
    return svg(240, ln(40, 205, 680, 205, M) + s)
def lotbars(): return bars((("5 points", 325, "₹325"), ("10 points", 650, "₹650"), ("20 points", 1300, "₹1,300"), ("40 points", 2600, "₹2,600")), 2600)
def angry(): return bars((("Plan: stop", 1000, "−₹1,000"), ("Trade 3", 2000, "−₹2,000"), ("Trade 4", 4000, "−₹4,000")), 4000, (G, "#f59e0b", R))
def sizebars():
    s = ln(20, 40, 680, 40, B, 2) + t(20, 30, "Entry ₹500", B, "start", 15, 800)
    for i, (stop, q, d) in enumerate(((495, 200, 20), (480, 50, 70), (460, 25, 130))):
        x = 110 + i * 220
        s += box(x - 65, 40, 130, d, R, 0, o=.16) + ln(x - 65, 40 + d, x + 65, 40 + d, R, 3) + t(x, 60 + d, f"Stop ₹{stop}", R) + t(x, 217, f"{q} shares", N, z=18, w=800) + t(x, 241, "risk ₹1,000", M, z=14)
    return svg(250, s)
def rrbox():
    p = [128, 150, 172, 184, 168, 150]; q = [150, 138, 150, 128, 110, 120, 96, 74, 84, 58, 34]
    return svg(232, box(215, 150, 335, 55, R, 0, o=.16) + box(215, 40, 335, 110, G, 0, o=.16) + ln(215, 150, 550, 150, B, 2.5) + ln(215, 205, 550, 205, R, 2.5) + ln(215, 40, 550, 40, G, 2.5)
        + t(560, 155, "Entry ₹200", B, "start", 15, 800) + t(560, 210, "Stop ₹190", R, "start", 15, 800) + t(560, 45, "Target ₹220", G, "start", 15, 800) + run(p, 20, 35) + run(q, 210, 30)
        + t(540, 184, "Risk ₹10", R, "end", 15) + t(232, 64, "Reward ₹20", G, "start", 15))

def bold(s): return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
def html(src):
    out, kind, buf = [], None, []
    def flush():
        nonlocal buf
        if not buf: return
        if kind == "-": out.append("<ul>" + "".join(f"<li>{b}</li>" for b in buf) + "</ul>")
        if kind == "1": out.append("<ol>" + "".join(f"<li>{b}</li>" for b in buf) + "</ol>")
        if kind == ">": out.append('<div class="ex">' + "<br>".join(buf) + "</div>")
        if kind == "|":
            rows = [[c.strip() for c in b.split("|")] for b in buf]
            assert len({len(r) for r in rows}) == 1, rows
            out.append('<div class="tbl"><table><tr>' + "".join(f"<th>{c}</th>" for c in rows[0]) + "</tr>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</table></div>")
        buf = []
    for s in src.strip().split("\n"):
        s = bold(s.strip())
        k = s[0] if s[0] in "->|!?#" and not s.startswith("−") else "1" if re.match(r"\d+\. ", s) else "p"
        if k == "-" and s[1] != " ": k = "p"
        if k != kind: flush(); kind = k
        if k in "->": buf.append(s[2:])
        elif k == "1": buf.append(re.sub(r"^\d+\. ", "", s))
        elif k == "|": buf.append(s[1:])
        elif k == "#": out.append(f"<h2>{s[3:]}</h2>")
        elif k == "!":
            n, cap = s[1:].split("|", 1); alt = re.sub("<[^>]+>", "", cap).replace('"', "&quot;")
            out.append(f'<figure class="lfig">{globals()[n]().replace("ALT", alt)}<figcaption>{cap}</figcaption></figure>')
        elif k == "?":
            q, a = s[2:].split(" :: "); out.append(f"<h3>{q}</h3><p>{a}</p>")
        else: out.append(f"<p>{s}</p>")
    flush()
    return "\n".join(out)
def load(lang):
    parts = re.split(r"^=== (\w+)\n", open(os.path.join(_dir, lang + ".txt"), encoding="utf-8").read(), flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))
def check(langs):
    shape = lambda s: [re.match(r"(## |- |\d+\. |> |\||\?|!\w+|)", l.strip())[0] + str(l.count("|")) for l in s.strip().split("\n")]
    for lg in langs:
        d = load(lg)
        for k, v in load("en").items():
            a, b = shape(v), shape(d[k])
            for i, (x, y) in enumerate(zip(a, b)): assert x == y, f"{lg} {k} line {i+1}: {x!r} in English, {y!r} here"
            assert len(a) == len(b), f"{lg} {k}: {len(b)} lines, English has {len(a)}"
