# Paper Trading is closed since 31 Dec 2026 (NSE does not allow its data for virtual trading). Run from build_site.py with exec().
# The old address shows this short page. The terminal itself is kept in paper.py, paper_trading.html and paper_data.py, which are no longer built.
import json
for _hi in (False, True):
    page("paper-trading.html", ("पेपर ट्रेडिंग अभी बंद है" if _hi else "Paper Trading is closed for now") + " | Stock Market Guru Ji",
         "पेपर ट्रेडिंग पेज अभी बंद है।" if _hi else "The Paper Trading page is closed for now.",
         phead("पेपर ट्रेडिंग" if _hi else "Paper Trading", "पेपर ट्रेडिंग अभी बंद है" if _hi else "Paper Trading is closed for now",
               "फ्री लेसन और कैलकुलेटर पहले की तरह खुले हैं।" if _hi else "The free lessons and calculators are open as before.", "पेपर ट्रेडिंग" if _hi else "Paper Trading", hi=_hi)
         + f'''<section><div class="wrap"><p><a class="btn primary" href="learn.html">{"फ्री लेसन पढ़ें" if _hi else "Read the free lessons"}</a> <a class="btn ghost" href="tools.html">{"फ्री टूल्स देखें" if _hi else "See the free tools"}</a></p></div></section>''',
         "", "hi" if _hi else "en", private=True)
