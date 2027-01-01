"""What a reader gets from the 8 books. Used on the home page, books.html, combo.html and in the buy box of each book.

Write only what is really in the book. Never a promise of profit, returns or accuracy: these are skills to learn.
QUESTIONS counts the questions with an answer in the paid chapters of all books (292 in January 2027).
"""
QUESTIONS = "290+"
BOOK = {
    1: ["Read a candle and see who was stronger: buyers or sellers", "Mark trend, support and resistance yourself, with practice charts", "Fix your quantity and stop-loss first, then take a 20-question final test"],
    2: ["Use volume, RSI, MACD and VWAP without confusion", "Spot double tops, triangles and flags on a chart", "Test your own system on old charts first"],
    3: ["See BOS, CHOCH and liquidity sweeps on a chart", "Mark order blocks and choose the better FVGs", "Write your SMC trade plan on one page"],
    4: ["Read the option chain, OI and IV step by step", "Understand why a premium falls as time passes", "Learn how spreads limit your loss"],
    5: ["Follow a fixed morning routine before 9:15", "Learn clear rules for gaps, ORB and VWAP", "Stop at your own daily loss limit"],
    6: ["Shortlist good shares, step by step", "Read results, balance sheets and PE in simple words", "Understand portfolio, SIP, costs and tax"],
    7: ["Notice fear, greed and FOMO before you act on them", "Learn rules that stop revenge trading", "Build a habit with a 30-day discipline plan"],
    8: ["Practise on 100 charts without using real money", "See the answer and the reason at once", "Find your weak areas with a score card"],
}
TILES = [  # icon path, English title, text, Hindi title, text
    ("M5 9v9M5 5v2M12 5v14M19 3v3M19 13v5M3 9h4v6H3zM10 8h4v7h-4zM17 6h4v7h-4z", "Read Charts Yourself", "Candles, trend, patterns and indicators, so you do not have to depend on anyone's tips.", "चार्ट खुद पढ़ें", "कैंडल, ट्रेंड, पैटर्न और इंडिकेटर समझें, ताकि किसी की टिप पर निर्भर न रहना पड़े।"),
    ("M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4", "Control Your Risk", "Quantity, stop-loss and a daily loss limit, decided before the trade.", "रिस्क पर कंट्रोल", "Quantity, stop loss और दिन की loss limit, ट्रेड से पहले ही तय।"),
    ("M6 3h12v18H6zM9 8h6M9 12h6M9 16h3", "Trade With a Plan", "Write your own trading plan, one page at a time.", "प्लान के साथ ट्रेड", "एक-एक पेज करके अपना खुद का ट्रेडिंग प्लान लिखें।"),
    ("M12 21a9 9 0 100-18 9 9 0 000 18zM8.5 14.5c2 2 5 2 7 0M9 10h0M15 10h0", "Keep a Calm Mind", "Handle fear, greed, FOMO and revenge trading with simple rules.", "मन शांत रखें", "डर, लालच, FOMO और रिवेंज ट्रेडिंग को आसान नियमों से संभालें।"),
]


def facts(hi, chapters, pages):
    T = lambda en, hn: hn if hi else en
    f = [(chapters, T("chapters", "चैप्टर")), (pages, T("pages", "पेज")), (QUESTIONS, T("quiz questions", "क्विज़ सवाल")), (3, T("languages", "भाषाएँ")), (T("Lifetime", "लाइफ़टाइम"), T("access", "एक्सेस"))]
    return '<ul class="bnf">' + "".join(f"<li><b>{a}</b> {b}</li>" for a, b in f) + "</ul>"


def tiles(hi):
    return '<ul class="bnt">' + "".join(f'<li><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="{i}"/></svg><h3>{ht if hi else t}</h3><p>{hp if hi else p}</p></li>' for i, t, p, ht, hp in TILES) + "</ul>"


def section(hi, chapters, pages):
    T = lambda en, hn: hn if hi else en
    return f'''<div class="bn"><h2>{T("Become a Better-Prepared Trader", "ज़्यादा तैयार ट्रेडर बनें")}</h2><p class="bn-l">{T("The skills these 8 books help you build, from your first candle to your own plan.", "पहली कैंडल से लेकर अपने खुद के प्लान तक, ये 8 किताबें आपकी ये स्किल बनाने में मदद करती हैं।")}</p>{tiles(hi)}{facts(hi, chapters, pages)}<p class="bn-s">{T("Skill comes from reading and practice. No book can promise profit.", "स्किल पढ़ने और प्रैक्टिस से आती है। कोई भी किताब मुनाफ़े का वादा नहीं कर सकती।")}</p></div>'''
