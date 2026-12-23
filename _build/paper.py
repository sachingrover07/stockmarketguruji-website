# Paper trading terminal (paper-trading.html), in English and Hindi. A full-screen page without the site menu.
# Run from build_site.py with exec(), after hi.py. The page itself is _build/paper_trading.html;
# its prices come from the "paper-data" branch (see _build/paper_data.py).


PAPER_HI = [
    ('Log in to start paper trading', 'पेपर ट्रेडिंग शुरू करने के लिए लॉगिन करें'),
    ('It is free, with virtual money. Your practice is saved in your account and opens on all your devices.', 'यह फ्री है, वर्चुअल पैसे से। आपकी प्रैक्टिस आपके अकाउंट में सेव होती है और आपके सभी डिवाइस पर खुलती है।'),
    ('Google gives us only your name and email, never your password. Our team can see your practice trades to help you learn.', 'Google से हमें सिर्फ़ आपका नाम और ईमेल मिलता है, पासवर्ड कभी नहीं। हमारी टीम आपको सिखाने के लिए आपके प्रैक्टिस ट्रेड देख सकती है।'),
    ('The login could not be loaded. Please refresh the page.', 'लॉगिन लोड नहीं हो पाया। पेज रिफ़्रेश करें।'),
    ('Your practice will be saved in your account, so it opens on all your devices. Our team can see it to help you learn.', 'आपकी प्रैक्टिस आपके अकाउंट में सेव होगी, इसलिए आपके सभी डिवाइस पर खुलेगी। हमारी टीम आपको सिखाने के लिए इसे देख सकती है।'),
    ('id="nbo">OK<', 'id="nbo">ठीक है<'), ('id="nbx">Do not save<', 'id="nbx">सेव न करें<'),
    ('Log in to save your practice', 'प्रैक्टिस सेव करने के लिए लॉगिन करें'),
    ('Saved only on this device', 'सिर्फ़ इस डिवाइस पर सेव है'),
    ('Saving…', 'सेव हो रहा है…'),
    ('Not saved in your account yet', 'अकाउंट में अभी सेव नहीं हुआ'),
    ('✓ Saved in your account', '✓ आपके अकाउंट में सेव है'),
    ('Your practice was opened from your account.', 'आपकी प्रैक्टिस आपके अकाउंट से खुल गई।'),
    ('Your practice is saved in your account', 'आपकी प्रैक्टिस आपके अकाउंट में सेव है'),
    ('Save your practice in your account?', 'प्रैक्टिस अपने अकाउंट में सेव करें?'),
    ('It opens on every phone and computer where you log in to this page, and our team can see it to help you learn. If you stop, the copy on our server is deleted. Your practice stays on this device.', 'जिस फ़ोन या कंप्यूटर पर आप इस पेज में लॉगिन करेंगे, वहाँ यह खुल जाएगी, और हमारी टीम आपको सिखाने के लिए इसे देख सकती है। बंद करने पर हमारे सर्वर वाली कॉपी डिलीट हो जाएगी। इस डिवाइस पर आपकी प्रैक्टिस बनी रहेगी।'),
    ('Then it opens on every phone and computer where you log in, and it is safe if this browser is cleared. Our team can see your practice trades to help you learn. You can stop any time, and the copy is then deleted.', 'फिर यह हर उस फ़ोन और कंप्यूटर पर खुलेगी जहाँ आप लॉगिन करेंगे, और ब्राउज़र साफ़ होने पर भी सुरक्षित रहेगी। हमारी टीम आपको सिखाने के लिए आपके प्रैक्टिस ट्रेड देख सकती है। आप कभी भी बंद कर सकते हैं, तब कॉपी डिलीट हो जाती है।'),
    ('Stop and delete the copy', 'बंद करें और कॉपी डिलीट करें'),
    ('Only on this device', 'सिर्फ़ इस डिवाइस पर'),
    ('Keep saving', 'सेव करते रहें'),
    ('Save in my account', 'अकाउंट में सेव करें'),
    ('Saving in your account was switched off on another device. Your practice is still on this device.', 'अकाउंट में सेव करना दूसरे डिवाइस से बंद किया गया है। आपकी प्रैक्टिस इस डिवाइस पर अब भी है।'),
    ('This did not work. Please check your internet and try again.', 'यह नहीं हो पाया। इंटरनेट देखकर फिर कोशिश करें।'),
    ('The copy in your account was deleted.', 'आपके अकाउंट वाली कॉपी डिलीट हो गई।'),
    ('Which practice do you want to keep?', 'कौन सी प्रैक्टिस रखनी है?'),
    ('Your practice went on separately on two devices. The one you do not choose is removed.', 'दो डिवाइस पर प्रैक्टिस अलग-अलग आगे बढ़ी है। जो आप नहीं चुनेंगे, वह हट जाएगी।'),
    ('>From my account<', '>मेरे अकाउंट वाली<'),
    ('>From this device<', '>इस डिवाइस वाली<'),
    (' orders done, ', ' ऑर्डर हुए, '),
    ('+" open now"', '+" अभी खुले"'),
    ('" · saved "', '" · सेव: "'),
    ('rel="noopener">Privacy Policy<', 'rel="noopener">प्राइवेसी पॉलिसी<'),
    ('← Back to website', '← वेबसाइट पर जाएँ'),
    ('"Day "+(k<0', '"दिन "+(k<0'),
    ('Your loss limit for today is reached. No new trades today. You can still close positions.', 'आज की loss की सीमा पूरी हो गई। आज नया ट्रेड नहीं लगेगा। आप पोज़िशन बंद कर सकते हैं।'),
    ('"You have used all the trades you set for today ("+st.rl.n+"). You can still close positions."', '"आज के लिए तय किए सारे ट्रेड हो गए ("+st.rl.n+")। आप पोज़िशन बंद कर सकते हैं।"'),
    ('Buy · Sell price (approx.)', 'Buy · Sell भाव (अंदाज़ा)'),
    ('"Today: "+[st.rl.n?st.n+" of "+st.rl.n+" trades":"",st.rl.l?"loss limit "+rs(st.rl.l,0):""]', '"आज: "+[st.rl.n?st.rl.n+" में से "+st.n+" ट्रेड":"",st.rl.l?"loss सीमा "+rs(st.rl.l,0):""]'),
    ('Set my limits for the day', 'दिन की सीमा तय करें'),
    ('data-r="rep">Day report<', 'data-r="rep">दिन की रिपोर्ट<'),
    ('data-r="rule">My limits<', 'data-r="rule">मेरी सीमा<'),
    ('"Day report · "+', '"दिन की रिपोर्ट · "+'),
    ('Result of the day', 'दिन का नतीजा'),
    ('R("Before costs"', 'R("खर्च से पहले"'),
    ('R("Charges (approx.)","−"', 'R("चार्ज (अंदाज़ा)","−"'),
    ('Spread and slippage (approx.)', 'Spread और slippage (अंदाज़ा)'),
    ('Trades closed', 'बंद हुए ट्रेड'),
    ('In profit · in loss', 'फ़ायदे में · नुकसान में'),
    ('Average profit', 'औसत फ़ायदा'),
    ('Average loss', 'औसत नुकसान'),
    ('Biggest profit', 'सबसे बड़ा फ़ायदा'),
    ('Biggest loss', 'सबसे बड़ा नुकसान'),
    ('Closed without a stop loss set', 'बिना stop loss लगाए बंद हुए'),
    ('ns+" of "+C.length', 'C.length+" में से "+ns'),
    ('New trades today', 'आज के नए ट्रेड'),
    ('st.n+(st.rl.n?" of "+st.rl.n:"")', 'st.n+(st.rl.n?" / "+st.rl.n:"")'),
    ('R("Loss limit"', 'R("Loss की सीमा"'),
    ('" · reached":" · not reached"', '" · पूरी हुई":" · पूरी नहीं हुई"'),
    ('>The result includes \'+P+" open position(s) at the current price.<', '>इस नतीजे में \'+P+" खुली पोज़िशन मौजूदा भाव पर शामिल हैं।<'),
    ('+"</small>":"None"', '+"</small>":"कोई नहीं"'),
    ('"pl")/W.length,0):"None"', '"pl")/W.length,0):"कोई नहीं"'),
    ('"pl")/X0.length,0):"None"', '"pl")/X0.length,0):"कोई नहीं"'),
    ('"This day was "+dR(st.i,{weekday:"long",day:"numeric",month:"long",year:"numeric"})', '"यह दिन था: "+dR(st.i,{day:"numeric",month:"short",year:"numeric"})'),
    ('These limits start from the next day.', 'ये सीमाएँ अगले दिन से लागू होंगी।'),
    ('Enter whole numbers, or leave a box empty.', 'पूरी संख्या लिखें, या डिब्बा खाली छोड़ दें।'),
    ('You have already traded today, so the easier limits start from the next day.', 'आप आज ट्रेड कर चुके हैं, इसलिए ढीली सीमा अगले दिन से लागू होगी।'),
    ('Limits saved.', 'सीमा सेव हो गई।'),
    ('title="A random past day with its date hidden">Surprise day (date hidden)<', 'title="कोई भी पुराना दिन, तारीख छुपी हुई">अनजान दिन (तारीख छुपी)<'),
    ('Show the date of this day', 'इस दिन की तारीख दिखाएँ'),
    ('<h2>My limits for the day<', '<h2>दिन की मेरी सीमा<'),
    ('These stop you from opening new trades. You can always close a position. Leave a box empty for no limit.', 'ये सीमाएँ नया ट्रेड रोकती हैं। पोज़िशन बंद करना हमेशा हो सकता है। सीमा नहीं चाहिए तो डिब्बा खाली छोड़ें।'),
    ('Most I can lose in a day ₹', 'एक दिन में ज़्यादा से ज़्यादा नुकसान ₹'),
    ('Most new trades in a day', 'एक दिन में ज़्यादा से ज़्यादा नए ट्रेड'),
    ('placeholder="No limit"', 'placeholder="कोई सीमा नहीं"'),
    ('Market orders with spread and slippage (closer to real)', 'Market ऑर्डर में spread और slippage (असली के करीब)'),
    ('id="rq" type="button">Cancel<', 'id="rq" type="button">रहने दें<'),
    ('Save limits', 'सीमा सेव करें'),
    ('id="dl" type="button">My limits<', 'id="dl" type="button">मेरी सीमा<'),
    ('id="ds" type="button">Show the date<', 'id="ds" type="button">तारीख दिखाएँ<'),
    ('id="dc" type="button">Close<', 'id="dc" type="button">बंद करें<'),
    ('Drag to change the size of the two charts. Double tap to reset.', 'दोनों चार्ट का साइज़ बदलने के लिए खींचें। वापस करने के लिए दो बार टैप करें।'),
    ('Change the size of the two charts', 'दोनों चार्ट का साइज़ बदलें'),
    ('No option contracts for this day.', 'इस दिन के लिए कोई ऑप्शन contract नहीं है।'),
    ('aria-label="Choose a strike"', 'aria-label="Strike चुनें"'),
    ('" disabled")+">Exit"+(h', '" disabled")+">बंद करें"+(h'),
    ('rs(Math.max(0,x.m),0)):"Close")+\'</small></button></div>', 'rs(Math.max(0,x.m),0)):"बंद करें")+\'</small></button></div>'),
    ('<small>Free</small>', '<small>बाकी पैसा</small>'),
    ('</svg>Basket</button>', '</svg>बास्केट</button>'),
    ('aria-pressed="false">Basket</button>', 'aria-pressed="false">बास्केट</button>'),
    ('"View ("+BK', '"देखें ("+BK'),
    ('aria-label="Basket"', 'aria-label="बास्केट"'),
    ('Examples to study, not advice:', 'सीखने के उदाहरण, सलाह नहीं:'),
    ('data-v="clr">Clear<', 'data-v="clr">खाली करें<'),
    ('aria-label="Profit or loss at expiry"', 'aria-label="एक्सपायरी पर फायदा या नुकसान"'),
    ('Change the panel width', 'पैनल की चौड़ाई बदलें'),
    ('Drag to change the panel width', 'पैनल की चौड़ाई बदलने के लिए खींचें'),
    ('pl:"P&L chart"', 'pl:"P&L चार्ट"'),
    ('k("Today now",', 'k("आज अभी",'),
    ('k("Highest",', 'k("सबसे ज़्यादा",'),
    ('k("Lowest",', 'k("सबसे कम",'),
    ('Profit and loss through the day', 'दिन भर का फायदा और नुकसान'),
    ('"Your open options":"Basket"', '"आपके चालू ऑप्शन":"बास्केट"'),
    ('n?"Basket: "+', 'n?"बास्केट: "+'),
    ('"Place all orders ("+n+")"', '"सारे ऑर्डर लगाएँ ("+n+")"'),
    ('Turn on Basket in the option chain, then tap B or S on a price. You can also start with an example above.', 'ऑप्शन चेन में बास्केट चालू करें, फिर भाव पर B या S दबाएँ। ऊपर के किसी उदाहरण से भी शुरू कर सकते हैं।'),
    ('title="Change buy or sell"', 'title="Buy या Sell बदलें"'),
    ('aria-label="Remove"', 'aria-label="हटाएँ"'),
    ('"Most profit at expiry",P.mx===Infinity?"No limit"', '"एक्सपायरी पर ज़्यादा से ज़्यादा फायदा",P.mx===Infinity?"कोई सीमा नहीं"'),
    ('"Most loss at expiry",P.mn===-Infinity?"No limit"', '"एक्सपायरी पर ज़्यादा से ज़्यादा नुकसान",P.mn===-Infinity?"कोई सीमा नहीं"'),
    ('"Break-even",P.be', '"बराबरी का भाव",P.be'),
    ('join(" · "):"None")', 'join(" · "):"कोई नहीं")'),
    ('"Net premium you pay":"Net premium you get"', '"कुल प्रीमियम देना है":"कुल प्रीमियम मिलेगा"'),
    ('"Margin needed (approx.)",t.e?"Not enough"', '"मार्जिन लगेगा (लगभग)",t.e?"कम है"'),
    ('"Charges (approx.)",rs(t.ch)', '"चार्ज (लगभग)",rs(t.ch)'),
    ('Solid line: at expiry. Dashed line: today (estimate).', 'सीधी लाइन: एक्सपायरी पर। टूटी लाइन: आज (अंदाज़ा)।'),
    ('"A basket holds one index and one expiry. Clear it first."', '"एक बास्केट में एक ही इंडेक्स और एक ही एक्सपायरी होती है। पहले उसे खाली करें।"'),
    ('"A basket can hold 8 orders."', '"एक बास्केट में 8 ऑर्डर तक आते हैं।"'),
    ('"Not enough strikes for this example."', '"इस उदाहरण के लिए काफी strike नहीं हैं।"'),
    ('": added to the basket"', '": बास्केट में जुड़ गया"'),
    ('"Basket is on: B and S now add to the basket."', '"बास्केट चालू है: अब B और S बास्केट में जोड़ेंगे।"'),
    ('n+" orders placed together."', 'n+" ऑर्डर एक साथ लग गए।"'),
    ('": this contract did not trade on this day."', '": इस दिन इस contract में ट्रेड नहीं हुआ।"'),
    ('"Limit price changed to ":k==="sl"?"Stop loss set at ":"Target set at "', '"Limit भाव बदला: ":k==="sl"?"Stop loss लगा: ":"Target लगा: "'),
    ('v==="sl"?"Stop loss set at ":"Target set at "', 'v==="sl"?"Stop loss लगा: ":"Target लगा: "'),
    ('"Set target at "+', '"Target लगाएँ: "+'),
    ('"Set stop loss at "+', '"Stop loss लगाएँ: "+'),
    ("</svg>Chain</button>", "</svg>चेन</button>"), ("</svg>Stocks</button>", "</svg>शेयर</button>"), ("</svg>Order</button>", "</svg>ऑर्डर</button>"), ("</svg>Positions</button>", "</svg>पोज़िशन</button>"), ("</svg>Orders</button>", "</svg>ऑर्डर बुक</button>"),
    ("</svg>1 chart</button>", "</svg>1 चार्ट</button>"), ("</svg>2 charts</button>", "</svg>2 चार्ट</button>"), ("</svg>Scalper</button>", "</svg>स्कैल्पर</button>"), ('aria-label="Tools"', 'aria-label="टूल"'), ('aria-label="Quick orders"', 'aria-label="झटपट ऑर्डर"'),
    ('<div id="hb"><button type="button" data-v="buy">Buy</button><button type="button" data-v="sell">Sell</button>', '<div id="hb"><button type="button" data-v="buy">खरीदें</button><button type="button" data-v="sell">बेचें</button>'),
    ('data-q="buy">Buy</button>', 'data-q="buy">खरीदें</button>'), ('data-q="sell">Sell</button>', 'data-q="sell">बेचें</button>'),
    ('aria-label="Lower strike"', 'aria-label="नीचे की strike"'), ('aria-label="Higher strike"', 'aria-label="ऊपर की strike"'), ('aria-label="Fewer lots"', 'aria-label="लॉट कम करें"'), ('aria-label="More lots"', 'aria-label="लॉट बढ़ाएँ"'),
    ('"Low margin":"Margin "', '"मार्जिन कम":"मार्जिन "'), (':"Close")+" · Shift "', ':"बंद करें")+" · Shift "'), ('<small>Open P&amp;L</small>', '<small>चालू P&amp;L</small>'), ('" disabled")+">Exit all<', '" disabled")+">सब बंद करें<'),
    # screen text
    ("<small>Paper trading · virtual money</small>", "<small>पेपर ट्रेडिंग · वर्चुअल पैसा</small>"),
    ('>Light</button>', '>लाइट</button>'), ('t==="dark"?"Light":"Dark"', 't==="dark"?"लाइट":"डार्क"'),
    ('type="button">Reset</button>', 'type="button">रीसेट</button>'),
    ('data-v="eq">Stocks<', 'data-v="eq">शेयर<'),
    ("Search NIFTY 50 stocks", "NIFTY 50 के शेयर खोजें"), ('aria-label="Search stocks"', 'aria-label="शेयर खोजें"'),
    ('data-v="all">All<', 'data-v="all">सभी<'), (">Gainers<", ">बढ़े<"), (">Losers<", ">गिरे<"), (">Mine<", ">मेरे<"),
    (">Candle<", ">कैंडल<"), (">Line<", ">लाइन<"), ("Reset view", "चार्ट रीसेट"),
    ("Move the chart", "चार्ट खिसकाएँ"), ("Trend line", "ट्रेंड लाइन"), ("Horizontal line", "सीधी लाइन (support/resistance)"), ("Rectangle", "बॉक्स"), ("Fibonacci levels", "Fibonacci लेवल"),
    ("Delete the selected drawing", "चुनी हुई ड्रॉइंग हटाएँ"), ("Delete all drawings", "सारी ड्रॉइंग हटाएँ"), ("Large chart", "बड़ा चार्ट"), ("Chart tools", "चार्ट के टूल"),
    ("Make candles smaller", "कैंडल छोटी करें"), ("Make candles bigger", "कैंडल बड़ी करें"), ("Change the chart height", "चार्ट की ऊँचाई बदलें"), ("Drag to change the chart height", "चार्ट की ऊँचाई बदलने के लिए खींचें"),
    ('aria-controls="ip">Indicators<', 'aria-controls="ip">इंडिकेटर<'), ('textContent="Indicators"', 'textContent="इंडिकेटर"'), ('vol:["Volume"', 'vol:["वॉल्यूम"'), ('"MA 20 and 50"', '"MA 20 और 50"'), ('"EMA 9 and 21"', '"EMA 9 और 21"'), (" (not available here)", " (यहाँ उपलब्ध नहीं)"),
    ("Tap the chart at the price you want.", "चार्ट पर जिस भाव पर लाइन चाहिए वहाँ टैप करें।"), ("Click where it starts, then click where it ends.", "जहाँ से शुरू करना है वहाँ क्लिक करें, फिर जहाँ खत्म करना है वहाँ क्लिक करें।"), ("Older candles", "पुरानी कैंडल"), ("Choose a day to practise", "प्रैक्टिस का दिन चुनें"), ("Next candle", "अगली कैंडल"), ("Previous month", "पिछला महीना"), ("Next month", "अगला महीना"), (">Start time<", ">शुरू का समय<"), (">Start from this day<", ">इस दिन से शुरू करें<"), ('id="cn" type="button">Cancel<', 'id="cn" type="button">रहने दें<'), ('"1 sec = "+(m<1?m*60+" sec":m+" min")', '"1 से. = "+(m<1?m*60+" से.":m+" मि.")'), ("Your practice trades so far will be cleared.", "अब तक के प्रैक्टिस ट्रेड हट जाएँगे।"), ('"You start with "+rs(st.cap,0)+" of virtual money. Days available: "+dR(WARM,y)+" to "+dR(LAST,y)+"."', '"शुरुआत "+rs(st.cap,0)+" वर्चुअल पैसे से होगी। उपलब्ध दिन: "+dR(WARM,y)+" से "+dR(LAST,y)+" तक।"'), ("Newer candles", "नई कैंडल"),
    ("<span> Start market<", "<span> मार्केट चलाएँ<"), ("Go to close", "बंद होने तक जाएँ"), (">Delivery<", ">डिलीवरी<"), (">Intraday<", ">इंट्राडे<"), ('I.o?"Carry forward":"Delivery"', 'I.o?"आगे ले जाएँ":"डिलीवरी"'), ("<span> Pause<", "<span> रोकें<"), ("Next day →", "अगला दिन →"), ('aria-label="Play speed"', 'aria-label="रफ़्तार"'),
    ('data-v="buy">Buy<', 'data-v="buy">Buy (खरीदें)<'), ('data-v="sell">Sell<', 'data-v="sell">Sell (बेचें)<'),
    ('<label>Stop loss ₹', '<label>Stop loss ₹'), (">Max<", ">पूरा<"), ("Limit price ₹", "Limit भाव ₹"), ('placeholder="Optional"', 'placeholder="ज़रूरी नहीं"'),
    ("Education only, not SEBI-registered, not investment advice. <span class=\"fl\">Real past NSE open, high, low and close, at least 30 days old. Movement inside the day is simulated. Buy and sell prices, charges and margins are estimates.</span><span class=\"fs\">Prices are 30+ days old, movement is simulated.</span>",
     "सिर्फ़ शिक्षा के लिए, SEBI में रजिस्टर्ड नहीं, निवेश की सलाह नहीं। <span class=\"fl\">NSE के असली पुराने open, high, low, close, कम से कम 30 दिन पुराने। दिन के अंदर की चाल simulated है। Buy और Sell के भाव, चार्ज और margin अंदाज़े से हैं।</span><span class=\"fs\">भाव 30+ दिन पुराने, चाल simulated है।</span>"),
    (">Risk disclosure</a>", ">जोखिम की सूचना</a>"),
    (">Market</button><button type=\"button\" data-v=\"cv\">Chart</button><button type=\"button\" data-v=\"qs\">Scalp</button><button type=\"button\" data-v=\"ot\">Order</button><button type=\"button\" data-v=\"pf\">Portfolio</button>",
     ">मार्केट</button><button type=\"button\" data-v=\"cv\">चार्ट</button><button type=\"button\" data-v=\"qs\">स्कैल्प</button><button type=\"button\" data-v=\"ot\">ऑर्डर</button><button type=\"button\" data-v=\"pf\">पोर्टफोलियो</button>"),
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
    (">Open P&amp;L<", ">चालू P&amp;L<"), ('"Market closed":"Market closed · "+l+" days left"', '"मार्केट बंद":"मार्केट बंद · "+l+" दिन बाकी"'), ("Market open · replay of a past day", "मार्केट चालू · पुराने दिन का रीप्ले"), ('h("Today"', 'h("आज"'), (">Exit all<", ">सब बंद करें<"), ("Replay finished. Press Reset to start again.", "रीप्ले पूरा हुआ। फिर से शुरू करने के लिए रीसेट दबाएँ।"),
    # lists
    ('"Holding "+(', '"आपके पास "+('), ("You hold no shares yet.", "अभी आपके पास कोई शेयर नहीं है।"), ("No stock found.", "कोई शेयर नहीं मिला।"),
    (">← Back<", ">← वापस<"), ('n:"Index",idx', 'n:"इंडेक्स",idx'), ('data-v="pr">Prices<', 'data-v="pr">भाव<'), ('"No trade"', '"सौदा नहीं"'),
    ('>Expiry "+dE', '>एक्सपायरी "+dE'), ('" day(s) left)</option>"', '" दिन बाकी)</option>"'), ('return "Expiry "+', 'return "एक्सपायरी "+'),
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
    ('"Open option chain":(open?(b?"Buy ":"Sell "):b?"Buy back ":"Sell ")', '"Option chain खोलें":(open?(b?"Buy ":"Sell "):b?"वापस खरीदें ":"Sell ")'),
    # errors
    ('"Enter a whole number of "+(I.o?"lots.":"shares.")', '"पूरी संख्या में "+(I.o?"lots":"शेयर")+" डालें।"'), ("This contract did not trade on this day. Try a limit order.", "इस दिन इस contract में सौदा नहीं हुआ। Limit ऑर्डर लगाकर देखें।"),
    ("Enter a limit price.", "Limit भाव डालें।"),
    ('up=b?"below":"above",dn=b?"above":"below"', 'up=b?"नीचे":"ऊपर",dn=b?"ऊपर":"नीचे"'),
    ('"Stop loss must be "+up+" the "+side+" price."', '"Stop loss "+side+" भाव से "+up+" होना चाहिए।"'), ('"Target must be "+dn+" the "+side+" price."', '"Target "+side+" भाव से "+dn+" होना चाहिए।"'),
    ('"You hold 0 shares of "+s+". Shares you do not hold can only be sold as Intraday."', '"आपके पास "+s+" के शेयर नहीं हैं। बिना शेयर के बेचना सिर्फ़ इंट्राडे में हो सकता है।"'),
    ('"You have "+qn(s,Math.abs(o.q))+(o.q<0?" sold. Buy back":" bought. Sell")+" that much or less."', '"आपने "+qn(s,Math.abs(o.q))+(o.q<0?" बेचे हैं। उतने या कम ही वापस खरीदें।":" खरीदे हैं। उतने या कम ही बेचें।")'),
    ("This option protects an option you sold. Close the sold option first.", "यह ऑप्शन आपके बेचे हुए ऑप्शन को बचा रहा है। पहले बेचा हुआ ऑप्शन बंद करें।"),
    ('"Not enough margin. Short by about "+rs(-f1,0)+"."+', '"Margin कम है। करीब "+rs(-f1,0)+" और चाहिए।"+'), (" Press Reset to practise with ₹5 lakh or ₹10 lakh.", " ₹5 लाख या ₹10 लाख से प्रैक्टिस के लिए रीसेट दबाएँ।"),
    ('"Not enough virtual cash. Short by "+rs(-f1)+"."', '"वर्चुअल पैसा कम है। "+rs(-f1)+" और चाहिए।"'),
    # what happened
    ('": stop loss hit"', '": stop loss लग गया"'), ('": target hit"', '": target लग गया"'), 
    ('": limit order "+(e?"cancelled. "+e:"filled")', '": limit ऑर्डर "+(e?"रद्द। "+e:"पूरा हुआ")'),
    ('" expired and settled at "+rs(p)', '" एक्सपायर हुआ, settlement "+rs(p)+" पर"'), ('" expired at ₹0"+(L?"":", you keep the premium")', '" ₹0 पर एक्सपायर हुआ"+(L?"":", प्रीमियम आपका रहा")'),
    ('"Margin call: "+nm(s)+" was closed because your balance no longer covers the margin"', '"Margin call: "+nm(s)+" बंद किया गया, क्योंकि बैलेंस अब margin के लिए काफ़ी नहीं है"'),
    ("Limit order placed. It is valid for the day.", "Limit ऑर्डर लग गया। यह आज के दिन के लिए है।"),
    ('(b?"Bought ":"Sold ")', '(b?"खरीदा: ":"बेचा: ")'), ('(q<0?"Bought back ":"Sold ")', '(q<0?"वापस खरीदा: ":"बेचा: ")'), ('" of ":q+" ")+nm(', '" · ":q+" ")+nm('), ('+" at "+rs(e?0', '+", भाव "+rs(e?0'), ('+" at "+rs(st.his', '+", भाव "+rs(st.his'),
    # tables
    ('pos:"Positions ("', 'pos:"पोज़िशन ("'), ('ord:"Orders ("', 'ord:"ऑर्डर ("'), ('his:"History ("', 'his:"हिस्ट्री ("'),
    ('["Stock","P&amp;L","Qty","Average","Price","Stop loss","Target",""]', '["नाम","P&amp;L","मात्रा","औसत","भाव","Stop loss","Target",""]'),
    ('["Stock","Type","Qty","Limit price","Placed",""]', '["नाम","प्रकार","मात्रा","Limit भाव","तारीख","" ]'), ('["Stock","P&amp;L","Type","Qty","Price","Charges","Time"]', '["नाम","P&amp;L","प्रकार","मात्रा","भाव","चार्ज","समय"]'),
    ('"Not set"', '"नहीं लगा"'), (">Exit</button>", ">बंद करें</button>"), (">Cancel</button>'", ">रद्द करें</button>'"), ('class="tagS">Sold<', 'class="tagS">बेचा<'),
    ("No open positions. Pick a stock and place your first practice order.", "कोई पोज़िशन नहीं। शेयर चुनें और पहला प्रैक्टिस ऑर्डर लगाएँ।"), ("Market closed. Unfilled limit orders were cancelled.", "मार्केट बंद। जो limit ऑर्डर पूरे नहीं हुए वे रद्द हो गए।"), ('"Market closed for the day. Your day: "', '"आज का मार्केट बंद। आपका दिन: "'), ('" was closed automatically at 3:20 pm"', '" 3:20 pm पर अपने आप बंद हो गया"'),
    ("An index cannot be bought directly. You can trade its options.", "इंडेक्स सीधे नहीं खरीदा जा सकता। उसके ऑप्शन में ट्रेड कर सकते हैं।"), ("The market is closed. A limit order will be checked from the next day's open.", "मार्केट बंद है। Limit ऑर्डर अगले दिन खुलते ही जाँचा जाएगा।"),
    ("Intraday needs 20% of the value and is closed automatically at 3:20 pm. Losses grow 5 times faster.", "इंट्राडे में कीमत का 20% margin लगता है और 3:20 pm पर अपने आप बंद हो जाता है। नुकसान 5 गुना तेज़ हो सकता है।"), ("This closes your intraday position.", "इससे आपकी इंट्राडे पोज़िशन बंद होगी।"),
    ("The market is closed. Press Next day, or place a limit order.", "मार्केट बंद है। अगला दिन दबाएँ, या limit ऑर्डर लगाएँ।"), ("The market is closed. Press Next day first.", "मार्केट बंद है। पहले अगला दिन दबाएँ।"), ("No new intraday orders after 3:20 pm.", "3:20 pm के बाद नया इंट्राडे ऑर्डर नहीं लगता।"),
    ("Stop loss must be below the current price.", "Stop loss मौजूदा भाव से नीचे होना चाहिए।"), ("Stop loss must be above the current price.", "Stop loss मौजूदा भाव से ऊपर होना चाहिए।"), ("Target must be above the current price.", "Target मौजूदा भाव से ऊपर होना चाहिए।"), ("Target must be below the current price.", "Target मौजूदा भाव से नीचे होना चाहिए।"),
    ('"Current price "', '"मौजूदा भाव "'), (">Go back<", ">वापस<"), (">Save<", ">सेव करें<"), ("All positions closed.", "सारी पोज़िशन बंद हो गईं।"), ('" (intraday)"', '" (इंट्राडे)"'),
    ("Stop loss / target<", "Stop loss / target बदलें<"), ('r("Margin needed (approx.)",rs(v*.2,0))', 'r("Margin चाहिए (लगभग)",rs(v*.2,0))'), ("No pending orders.", "कोई ऑर्डर बाकी नहीं।"), ("Your trades will show here.", "आपके ट्रेड यहाँ दिखेंगे।"),
]

def paper_page(hi):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "paper_trading.html"), encoding="utf-8") as f:
        html = f.read()
    site, name = "https://stockmarketguruji.co.in/", "paper-trading.html"
    if hi:
        html = _sub(html, PAPER_HI)
        title = "Paper Trading हिंदी में: ₹1 लाख वर्चुअल पैसे से शेयर और F&O की फ्री प्रैक्टिस | Stock Market Guru Ji"
        desc = "फ्री पेपर ट्रेडिंग टर्मिनल: NIFTY 50 शेयर और NIFTY, BANKNIFTY ऑप्शन की प्रैक्टिस वर्चुअल पैसे और NSE के पुराने भाव से। Option chain, stop loss, target, margin।"
    else:
        title = "Paper Trading Terminal: Practise Stocks & Options Free with Virtual Money | Stock Market Guru Ji"
        desc = "Free paper trading terminal: practise NIFTY 50 shares and NIFTY, BANKNIFTY options with virtual money on past NSE prices. Option chain, stop loss, target and margin."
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
    for k, v in {"ROOT": "../" if hi else "", "LANG": "hi" if hi else "en", "HEAD": head, "HOME": "./" if hi else "index.html", "ALT": ("../" if hi else "hi/") + name,
                 "ALTLANG": "en" if hi else "hi", "ALTNAME": "EN" if hi else "हिंदी", "BEACON": CF_BEACON}.items():
        assert "{{" + k + "}}" in html, k
        html = html.replace("{{" + k + "}}", v)
    out = os.path.join(OUT, "hi", name) if hi else os.path.join(OUT, name)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)

paper_page(False)
paper_page(True)
