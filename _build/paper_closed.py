# Pages that are closed since 31 Dec 2026, because they used NSE data (see NOTES.md). Run from build_site.py with exec().
# Each old address shows a short page that search engines leave out. The paper trading terminal is kept in paper.py, paper_trading.html and
# paper_data.py, which are no longer built; the Daily Market Recap is in the git history of extra.py.
import json
for _f, _en, _hn in (("paper-trading.html", "Paper Trading", "पेपर ट्रेडिंग"), ("market-recap.html", "Daily Market Recap", "डेली मार्केट रिकैप")):
    for _hi in (False, True):
        _n = _hn if _hi else _en; _t = f"{_n} अभी बंद है" if _hi else f"{_n} is closed for now"
        page(_f, _t + " | Stock Market Guru Ji", _t + ("।" if _hi else "."),
             phead(_n, _t, "फ्री लेसन और कैलकुलेटर पहले की तरह खुले हैं।" if _hi else "The free lessons and calculators are open as before.", _n, hi=_hi)
             + f'''<section><div class="wrap"><p><a class="btn primary" href="learn.html">{"फ्री लेसन पढ़ें" if _hi else "Read the free lessons"}</a> <a class="btn ghost" href="tools.html">{"फ्री टूल्स देखें" if _hi else "See the free tools"}</a></p></div></section>''',
             "", "hi" if _hi else "en", private=True)
