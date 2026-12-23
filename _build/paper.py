# Paper trading terminal (paper-trading.html), in English and Hindi. A full-screen page without the site menu.
# Run from build_site.py with exec(), after hi.py. The page itself is _build/paper_trading.html;
# its prices come from the "paper-data" branch (see _build/paper_data.py).


PAPER_HI = [
    # screen text
    ("<small>Paper trading · virtual money</small>", "<small>पेपर ट्रेडिंग · वर्चुअल पैसा</small>"),
    ('>Light</button>', '>लाइट</button>'), ('t==="dark"?"Light":"Dark"', 't==="dark"?"लाइट":"डार्क"'),
    ('type="button">Reset</button>', 'type="button">रीसेट</button>'),
    ('data-v="eq">Stocks<', 'data-v="eq">शेयर<'),
    ("Search NIFTY 50 stocks", "NIFTY 50 के शेयर खोजें"), ('aria-label="Search stocks"', 'aria-label="शेयर खोजें"'),
    ('data-v="all">All<', 'data-v="all">सभी<'), (">Gainers<", ">बढ़े<"), (">Losers<", ">गिरे<"), (">Mine<", ">मेरे<"),
    ('data-v="999">All<', 'data-v="999">पूरा<'), (">Candle<", ">कैंडल<"), (">Line<", ">लाइन<"), (">Volume<", ">वॉल्यूम<"),
    ("20 and 50 day moving averages", "20 और 50 दिन का moving average"),
    ("▶ Play", "▶ चलाएँ"), ("❚❚ Pause", "❚❚ रोकें"), ("Next day →", "अगला दिन →"), ('aria-label="Play speed"', 'aria-label="रफ़्तार"'),
    ('data-v="buy">Buy<', 'data-v="buy">Buy (खरीदें)<'), ('data-v="sell">Sell<', 'data-v="sell">Sell (बेचें)<'),
    ('<label>Stop loss ₹', '<label>Stop loss ₹'), (">Max<", ">पूरा<"), ("Limit price ₹", "Limit भाव ₹"), ('placeholder="Optional"', 'placeholder="ज़रूरी नहीं"'),
    ("Education only, not SEBI-registered, not investment advice. Past NSE daily prices, at least 30 days old. Charges and margins are estimates.",
     "सिर्फ़ शिक्षा के लिए, SEBI में रजिस्टर्ड नहीं, निवेश की सलाह नहीं। NSE के पुराने दैनिक भाव, कम से कम 30 दिन पुराने। चार्ज और margin अंदाज़े से हैं।"),
    (">Risk disclosure</a>", ">जोखिम की सूचना</a>"),
    (">Market</button><button type=\"button\" data-v=\"cv\">Chart</button><button type=\"button\" data-v=\"ot\">Order</button><button type=\"button\" data-v=\"pf\">Portfolio</button>",
     ">मार्केट</button><button type=\"button\" data-v=\"cv\">चार्ट</button><button type=\"button\" data-v=\"ot\">ऑर्डर</button><button type=\"button\" data-v=\"pf\">पोर्टफोलियो</button>"),
    # messages on top of the page
    ("Loading past prices…", "पुराने भाव लोड हो रहे हैं…"), ("Loading option prices…", "ऑप्शन के भाव लोड हो रहे हैं…"), (">Try again<", ">फिर कोशिश करें<"),
    ("Please turn on JavaScript to use the paper trading terminal.", "पेपर ट्रेडिंग टर्मिनल चलाने के लिए JavaScript चालू करें।"),
    ("Prices could not be loaded. Check your internet connection and try again.", "भाव लोड नहीं हो पाए। इंटरनेट देखें और फिर कोशिश करें।"),
    ("Your saved practice was on a day that is no longer in the data, so it starts again.", "आपकी पिछली प्रैक्टिस का दिन अब डेटा में नहीं है, इसलिए शुरू से शुरू हो रही है।"),
    ("<h2>Start again</h2><p>This clears all your practice trades. Choose your virtual money:</p>", "<h2>नई शुरुआत</h2><p>आपके सारे प्रैक्टिस ट्रेड हट जाएँगे। वर्चुअल पैसा चुनें:</p>"),
    ("₹1 lakh: shares and option buying", "₹1 लाख: शेयर और ऑप्शन खरीदना"), ("₹5 lakh: 1 to 2 lots of option selling", "₹5 लाख: 1 से 2 lot ऑप्शन बेचना"), ("₹10 lakh: more option selling", "₹10 लाख: ज़्यादा ऑप्शन बेचना"),
    (">Cancel</button><button id=\"rdy\" type=\"button\">Start again<", ">रहने दें</button><button id=\"rdy\" type=\"button\">शुरू करें<"),
    ("Before you practise F&amp;O", "F&amp;O की प्रैक्टिस से पहले"),
    ("Options are risky. A SEBI study found that about 9 out of 10 individual traders in equity F&amp;O lost money. An option you buy can become worth ₹0 on expiry. An option you sell can lose many times the premium you received.",
     "ऑप्शन में जोखिम ज़्यादा है। SEBI की एक स्टडी के अनुसार equity F&amp;O में 10 में से करीब 9 ट्रेडर्स को नुकसान हुआ। खरीदा हुआ ऑप्शन एक्सपायरी पर ₹0 हो सकता है। बेचे हुए ऑप्शन में नुकसान मिले हुए प्रीमियम से कई गुना हो सकता है।"),
    ("This is virtual money on past prices. A profit here does not mean you will profit with real money.", "यह पुराने भाव पर वर्चुअल पैसा है। यहाँ मुनाफ़ा होने का मतलब यह नहीं कि असली पैसे से भी होगा।"),
    (">I understand<", ">मैं समझ गया/गई<"),
    # numbers at the top and the replay bar
    ('h("Virtual balance"', 'h("वर्चुअल बैलेंस"'), ('h("Total P&amp;L"', 'h("कुल P&amp;L"'), ('h("Available"', 'h("उपलब्ध"'), ('h("Invested"', 'h("लगा हुआ"'), ('h("Margin blocked"', 'h("Margin में"'),
    (">Open P&amp;L<", ">चालू P&amp;L<"), ('"Market replay · "+l+" days left"', '"मार्केट रीप्ले · "+l+" दिन बाकी"'), ("Replay finished. Press Reset to start again.", "रीप्ले पूरा हुआ। फिर से शुरू करने के लिए रीसेट दबाएँ।"),
    # lists
    ('"Holding "+st.pos[s].q', '"आपके पास "+st.pos[s].q'), ("You hold no shares yet.", "अभी आपके पास कोई शेयर नहीं है।"), ("No stock found.", "कोई शेयर नहीं मिला।"),
    ("View index chart", "इंडेक्स का चार्ट देखें"), ("Index closing value", "इंडेक्स का closing भाव"), ("<th>OI (lakh)</th>", "<th>OI (लाख)</th>"), ('"No trade"', '"सौदा नहीं"'),
    ('>Expiry "+new Date', '>एक्सपायरी "+new Date'), ('" day(s) left)</option>"', '" दिन बाकी)</option>"'), ('n:"Expiry "+', 'n:"एक्सपायरी "+'),
    ('" lot":" lots")', '" lot":" lots")'), ('" share":" shares")', '" शेयर":" शेयर")'), ('" lakh")+"</b>"', '" लाख")+"</b>"'),
    ('" sold":"")+", avg "', '" बेचे":"")+", औसत "'),
    # order panel
    ('I.idx?"Order":"Order: "', 'I.idx?"ऑर्डर":"ऑर्डर: "'), ('"Lots (1 lot = "', '"Lots (1 lot = "'), (':"Quantity";', ':"मात्रा (Quantity)";'), ('id="ql">Quantity<', 'id="ql">मात्रा (Quantity)<'),
    ("Tap a CALL or PUT price in the option chain to place an order.", "ऑर्डर लगाने के लिए option chain में CALL या PUT के भाव पर टैप करें।"),
    ("This contract did not trade on this day. You can only place a limit order.", "इस दिन इस contract में सौदा नहीं हुआ। सिर्फ़ limit ऑर्डर लगा सकते हैं।"),
    ("This buys back the option you sold.", "इससे आपका बेचा हुआ ऑप्शन वापस खरीदा जाएगा।"), ("This sells the option you bought.", "इससे आपका खरीदा हुआ ऑप्शन बिकेगा।"),
    ("Buying: the most you can lose is what you pay.", "खरीदने पर: ज़्यादा से ज़्यादा नुकसान उतना ही जितना आप देते हैं।"),
    ("Selling: your profit is limited to the premium, but the loss can be many times bigger. Use a stop loss.", "बेचने पर: मुनाफ़ा सिर्फ़ प्रीमियम तक, पर नुकसान कई गुना हो सकता है। Stop loss लगाएँ।"),
    ('r("Available"', 'r("उपलब्ध"'), ('"You have sold":"You hold"', '"आपने बेचा है":"आपके पास"'), ('r("Order value"', 'r("ऑर्डर की कीमत"'), ('r("Charges (approx.)"', 'r("चार्ज (लगभग)"'),
    ('b?"You pay":sht?"Premium you get":"You get"', 'b?"आप देंगे":sht?"प्रीमियम मिलेगा":"आपको मिलेगा"'), ('r("Margin needed (approx.)",x.e?"Not enough"', 'r("Margin चाहिए (लगभग)",x.e?"कम है"'),
    ('r("Loss if stop hits"', 'r("Stop लगा तो नुकसान"'), ('r("Profit if target hits"', 'r("Target लगा तो मुनाफ़ा"'),
    ('"Choose an option":(open?(b?"Buy ":"Sell "):b?"Buy back ":"Sell ")', '"ऑप्शन चुनें":(open?(b?"Buy ":"Sell "):b?"वापस खरीदें ":"Sell ")'),
    # errors
    ('"Enter a whole number of "+(I.o?"lots.":"shares.")', '"पूरी संख्या में "+(I.o?"lots":"शेयर")+" डालें।"'), ("This contract did not trade on this day. Try a limit order.", "इस दिन इस contract में सौदा नहीं हुआ। Limit ऑर्डर लगाकर देखें।"),
    ("Enter a limit price.", "Limit भाव डालें।"),
    ('up=b?"below":"above",dn=b?"above":"below"', 'up=b?"नीचे":"ऊपर",dn=b?"ऊपर":"नीचे"'),
    ('"Stop loss must be "+up+" the "+side+" price."', '"Stop loss "+side+" भाव से "+up+" होना चाहिए।"'), ('"Target must be "+dn+" the "+side+" price."', '"Target "+side+" भाव से "+dn+" होना चाहिए।"'),
    ('"You hold 0 shares of "+s+". Shares can only be sold if you hold them."', '"आपके पास "+s+" के शेयर नहीं हैं। शेयर तभी बेच सकते हैं जब आपके पास हों।"'),
    ('"You have "+qn(s,Math.abs(o.q))+(o.q<0?" sold. Buy back":" bought. Sell")+" that much or less."', '"आपने "+qn(s,Math.abs(o.q))+(o.q<0?" बेचे हैं। उतने या कम ही वापस खरीदें।":" खरीदे हैं। उतने या कम ही बेचें।")'),
    ("This option protects an option you sold. Close the sold option first.", "यह ऑप्शन आपके बेचे हुए ऑप्शन को बचा रहा है। पहले बेचा हुआ ऑप्शन बंद करें।"),
    ('"Not enough margin. Short by about "+rs(-f1,0)+"."+', '"Margin कम है। करीब "+rs(-f1,0)+" और चाहिए।"+'), (" Press Reset to practise with ₹5 lakh or ₹10 lakh.", " ₹5 लाख या ₹10 लाख से प्रैक्टिस के लिए रीसेट दबाएँ।"),
    ('"Not enough virtual cash. Short by "+rs(-f1)+"."', '"वर्चुअल पैसा कम है। "+rs(-f1)+" और चाहिए।"'),
    # what happened
    ('": stop loss hit"', '": stop loss लग गया"'), ('": target hit"', '": target लग गया"'), ('": limit order cancelled, contract expired"', '": limit ऑर्डर रद्द, contract एक्सपायर हो गया"'),
    ('": limit order "+(e?"cancelled. "+e:"filled")', '": limit ऑर्डर "+(e?"रद्द। "+e:"पूरा हुआ")'),
    ('" expired and settled at "+rs(p)', '" एक्सपायर हुआ, settlement "+rs(p)+" पर"'), ('" expired at ₹0"+(L?"":", you keep the premium")', '" ₹0 पर एक्सपायर हुआ"+(L?"":", प्रीमियम आपका रहा")'),
    ('"Margin call: "+nm(s)+" was closed because your balance no longer covers the margin"', '"Margin call: "+nm(s)+" बंद किया गया, क्योंकि बैलेंस अब margin के लिए काफ़ी नहीं है"'),
    ("Limit order placed. It is checked from the next day.", "Limit ऑर्डर लग गया। अगले दिन से जाँचा जाएगा।"),
    ('(b?"Bought ":"Sold ")', '(b?"खरीदा: ":"बेचा: ")'), ('(q<0?"Bought back ":"Sold ")', '(q<0?"वापस खरीदा: ":"बेचा: ")'), ('" of ":q+" ")+nm(', '" · ":q+" ")+nm('), ('+" at "+rs(p', '+", भाव "+rs(p'),
    # tables
    ('pos:"Positions ("', 'pos:"पोज़िशन ("'), ('ord:"Orders ("', 'ord:"ऑर्डर ("'), ('his:"History ("', 'his:"हिस्ट्री ("'),
    ('["Stock","P&amp;L","Qty","Average","Price","Stop loss","Target",""]', '["नाम","P&amp;L","मात्रा","औसत","भाव","Stop loss","Target",""]'),
    ('["Stock","Type","Qty","Limit price","Placed",""]', '["नाम","प्रकार","मात्रा","Limit भाव","तारीख","" ]'), ('["Stock","P&amp;L","Type","Qty","Price","Charges","Date"]', '["नाम","P&amp;L","प्रकार","मात्रा","भाव","चार्ज","तारीख"]'),
    ('"Not set"', '"नहीं लगा"'), (">Exit</button>", ">बंद करें</button>"), (">Cancel</button>'", ">रद्द करें</button>'"), ('class="tagS">Sold<', 'class="tagS">बेचा<'),
    ("No open positions. Pick a stock and place your first practice order.", "कोई पोज़िशन नहीं। शेयर चुनें और पहला प्रैक्टिस ऑर्डर लगाएँ।"), ("No pending orders.", "कोई ऑर्डर बाकी नहीं।"), ("Your trades will show here.", "आपके ट्रेड यहाँ दिखेंगे।"),
]

def paper_page(hi):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "paper_trading.html"), encoding="utf-8") as f:
        html = f.read()
    site, name = "https://stockmarketguruji.co.in/", "paper-trading.html"
    if hi:
        html = _sub(html, PAPER_HI)
        title = "Paper Trading हिंदी में: ₹1 लाख वर्चुअल पैसे से शेयर और F&O की फ्री प्रैक्टिस | Stock Market Guru Ji"
        desc = "फ्री पेपर ट्रेडिंग टर्मिनल: NIFTY 50 शेयर और NIFTY, BANKNIFTY ऑप्शन की प्रैक्टिस वर्चुअल पैसे और NSE के पुराने भाव से। Option chain, stop loss, target, margin। कोई साइन-अप नहीं।"
    else:
        title = "Paper Trading Terminal: Practise Stocks & Options Free with Virtual Money | Stock Market Guru Ji"
        desc = "Free paper trading terminal: practise NIFTY 50 shares and NIFTY, BANKNIFTY options with virtual money on past NSE prices. Option chain, stop loss, target and margin. No sign-up."
    canon = site + ("hi/" if hi else "") + name
    e = lambda s: s.replace("&", "&amp;")
    head = f'''<title>{e(title)}</title>
<meta name="theme-color" content="#0b1b33">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{site}img/guruji-badge.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{site}{name}">
<link rel="alternate" hreflang="hi" href="{site}hi/{name}">
<link rel="alternate" hreflang="x-default" href="{site}{name}">
<link rel="icon" href="{ICO}">'''
    for k, v in {"LANG": "hi" if hi else "en", "HEAD": head, "HOME": "./" if hi else "index.html", "ALT": ("../" if hi else "hi/") + name,
                 "ALTLANG": "en" if hi else "hi", "ALTNAME": "EN" if hi else "हिंदी", "BEACON": CF_BEACON}.items():
        assert "{{" + k + "}}" in html, k
        html = html.replace("{{" + k + "}}", v)
    out = os.path.join(OUT, "hi", name) if hi else os.path.join(OUT, name)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

paper_page(False)
paper_page(True)
