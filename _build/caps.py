"""Capital First Letters for names on the English pages: headings, menu, buttons, tool names and table labels (owner's request, 26 Dec 2026).

page() in build_site.py calls caps() on every finished English page, so texts can be written normally in the sources.
Full sentences keep their normal letters; there only the names in NAMES are changed. Quiz answers are left alone.
"""
import re

SMALL = set("a an the and or of to in on for with from at by vs per".split())
NAMES = {"paper trading": "Paper Trading", "trading journal": "Trading Journal", "stock market": "Stock Market", "stock screener": "Stock Screener",
         "option chain": "Option Chain", "demat": "Demat", "nifty": "NIFTY", "sensex": "SENSEX", "india": "India", "punjab": "Punjab", "mohali": "Mohali"}
_names = re.compile(r"(?<![\w./#@-])(" + "|".join(NAMES) + r")(?![\w/@-]|\.\w)")
names = lambda t: _names.sub(lambda m: NAMES[m[1]], t)


def title(t, first=True):
    """Capital first letter for each word, except small words in the middle."""
    out = []
    for w in re.split(r"(&\w+;|\s+)", t):
        if not w or w.isspace() or w.startswith("&"): out.append(w); continue
        m = re.match(r"([(\"'“‘]*)([a-z])(.*)", w, re.S)
        if m and (first or m[1] or re.match(r"[a-z]+", w)[0] not in SMALL) and "@" not in w and not re.match(r"[\w-]+\.\w", w): w = m[1] + m[2].upper() + m[3]
        out.append(w); first = w[-1] in ".?!:|·"
    return "".join(out)


def _inner(h):  # text between tags, tags untouched
    first, out = True, []
    for p in re.split(r"(<[^>]+>)", h):
        if p.startswith("<") or not p.strip(): out.append(p); continue
        out.append(title(p, first)); first = p.rstrip()[-1] in ".?!:|·"
    return "".join(out)


_SKIP = re.compile(r"(<(script|style|template|svg)\b.*?</\2>)", re.S)
_HEAD = [re.compile(p, re.S) for p in (
    r"(<(h[1-4]|title|label|dt|th)\b[^>]*>)(.*?)(</\2>)",
    r"(<(a|button|span) [^>]*class=\"?[^\">]*\b(?:btn|more|ma|go|kicker|tag|nxt)\b[^>]*>)(.*?)(</\2>)",
    r"(<(div) class=\"kicker\">)(.*?)(</\2>)", r"(<(b)>)([^<]{2,60})(</\2>)(?=<small>|<span>)", r"(<span><(b)>)(.*?)(</\2><small>)")]


def caps(html):
    a = html.index("<title>"); head, body = html[:a], html[a:]
    parts, out = _SKIP.split(body), []
    for i in range(0, len(parts), 3):
        t = parts[i]
        # the menu and the footer are only names
        t = re.sub(r"<nav>.*?</nav>|<div class=\"links\".*|<div class=\"m[icp][ \"].*?(?=</nav>|$)|<div class=\"cols\">.*?(?=<div class=\"legal\">)", lambda m: re.sub(r"(<(a|b|span|button|h4)\b[^>]*>)([^<]+)", lambda x: x[1] + title(x[3]), m[0]), t, flags=re.S)
        for r in _HEAD: t = r.sub(lambda m: m[1] + _inner(m[3]) + m[4], t)
        t = re.sub(r"(?<=>)[^<]+", lambda m: names(m[0]), t)
        out.append(t)
        if i + 1 < len(parts): out.append(parts[i + 1])
    return head + "".join(out)
