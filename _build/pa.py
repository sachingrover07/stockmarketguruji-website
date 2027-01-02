# Punjabi pages (/pa/): home, free learning and the 9 lessons. Run from build_site.py with exec(), after hi2.py.
# Home page, menu and footer: the Hindi page with each text changed by to_pa() (pa_words.py). Lesson texts: pa_lessons.py.
from pa_lessons import LP, LES_PA

page("index.html", "Stock Market Guru Ji | Share Market ਸਿੱਖੋ ਪੰਜਾਬੀ ਵਿੱਚ – Share market kiven sikhiye",
     "Share market ਤੇ option trading ਸੌਖੀ ਪੰਜਾਬੀ ਵਿੱਚ ਸਿੱਖੋ: 9 ਫ੍ਰੀ lessons ਤੇ ਫ੍ਰੀ trading tools। Share market ki hai, Punjabi vich. ਸਿਰਫ਼ ਸਿੱਖਿਆ, ਨਿਵੇਸ਼ ਦੀ ਸਲਾਹ ਨਹੀਂ।",
     home_hi.replace("hi-learn.jpg", "pa-learn.jpg"), "Home", lang="pa")

_ids = list(LFILE); _n = 0; _html = ""
for _cat, _part in (("Market ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ", _ids[:4]), ("Options", _ids[4:6]), ("Risk ਤੇ psychology", _ids[6:])):
    _html += f'<div class="cat">{_cat}</div><div class="lessons">'
    for _i in _part: _n += 1; _html += lesson(_i, _n, *LP[_i])
    _html += "</div>"
learn_pa = phead("Free Learning", "Basics ਸਿੱਖੋ, ਬਿਲਕੁਲ ਫ੍ਰੀ", "ਹਰ trader ਨੂੰ ਜੋ ਗੱਲਾਂ ਪਤਾ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ, ਉਨ੍ਹਾਂ 'ਤੇ ਛੋਟੇ ਤੇ ਸੌਖੇ lessons। ਹਰ lesson ਦੇ ਅੰਤ ਵਿੱਚ ਤਿੰਨ ਛੋਟੇ ਸਵਾਲ ਹਨ।", "Free Learning", hi=True) + f'''
<section style="padding-top:40px">
  <div class="wrap">
    <p style="margin:0 0 18px"><a class="btn ghost" href="glossary.html">📖 Share market ਦੇ 100+ ਸ਼ਬਦ, A–Z (ਹਿੰਦੀ ਵਿੱਚ) →</a></p>
    <div class="wls" style="margin:0 0 22px"><div><h2>21 ਦਿਨਾਂ ਦਾ discipline challenge</h2><p>ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ, ਕਰੀਬ 10 ਮਿੰਟ। Trade ਕਰਨਾ ਜ਼ਰੂਰੀ ਨਹੀਂ।</p></div><a class="btn primary" href="discipline-challenge.html">ਪਹਿਲਾ ਦਿਨ ਸ਼ੁਰੂ ਕਰੋ</a></div>
    {PROG(True)}{_html}
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">ਦੇਖੋ ਤੇ ਸਿੱਖੋ</div><h2>ਹਰ ਹਫ਼ਤੇ ਫ੍ਰੀ videos</h2><p>ਸਾਡੇ channels 'ਤੇ concepts, chart study ਤੇ market ਦੀ ਸਿੱਖਿਆ।</p></div>
    <div class="soc" data-social></div>
  </div>
</section>'''
page("learn.html", "Share Market ਦੇ 9 ਫ੍ਰੀ Lessons ਪੰਜਾਬੀ ਵਿੱਚ – Share market ki hai, option trading kiven sikhiye | Stock Market Guru Ji",
     "ਪੰਜਾਬੀ ਵਿੱਚ ਫ੍ਰੀ lessons: share market ਕੀ ਹੈ, candlestick, call ਤੇ put option, position sizing, risk reward ਤੇ trading psychology।", learn_pa + '<script src="../assets/lessons.js?v=2"></script>', "Free Learning", lang="pa")

# ---------------- HOLIDAYS (pa): the Hindi page, text by text. The build stops when a Hindi text is left. ----------------
HOL_PA = [
("मार्केट कैलेंडर", "Market calendar"), ("शेयर मार्केट छुट्टियाँ और F&amp;O एक्सपायरी कैलेंडर", "Share market ਦੀਆਂ ਛੁੱਟੀਆਂ ਤੇ F&amp;O expiry calendar"),
("क्या आज मार्केट खुला है? NSE और BSE की आने वाली छुट्टियाँ और हर NIFTY, SENSEX और मंथली F&amp;O एक्सपायरी की तारीख़, एक ही जगह।", "ਕੀ ਅੱਜ market ਖੁੱਲ੍ਹਾ ਹੈ? NSE ਤੇ BSE ਦੀਆਂ ਆਉਣ ਵਾਲੀਆਂ ਛੁੱਟੀਆਂ ਤੇ ਹਰ NIFTY, SENSEX ਤੇ monthly F&amp;O expiry ਦੀ ਤਾਰੀਖ਼, ਇੱਕੋ ਥਾਂ।"),
("छुट्टियाँ और एक्सपायरी", "ਛੁੱਟੀਆਂ ਤੇ expiry"), ("देख रहे हैं…", "ਦੇਖ ਰਹੇ ਹਾਂ…"), ("एक्सपायरी कैलेंडर", "Expiry calendar"),
("F&amp;O एक्सपायरी की तारीख़ें, महीने-दर-महीने", "F&amp;O expiry ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ, ਮਹੀਨਾਵਾਰ"),
("NSE के कॉन्ट्रैक्ट <b>मंगलवार</b> को और BSE के <b>गुरुवार</b> को एक्सपायर होते हैं। अगर उस दिन छुट्टी हो, तो एक्सपायरी उससे पहले वाले ट्रेडिंग दिन पर खिसक जाती है (", "NSE ਦੇ contract <b>ਮੰਗਲਵਾਰ</b> ਨੂੰ ਤੇ BSE ਦੇ <b>ਵੀਰਵਾਰ</b> ਨੂੰ expire ਹੁੰਦੇ ਹਨ। ਜੇ ਉਸ ਦਿਨ ਛੁੱਟੀ ਹੋਵੇ, ਤਾਂ expiry ਉਸ ਤੋਂ ਪਹਿਲੇ trading ਦਿਨ 'ਤੇ ਚਲੀ ਜਾਂਦੀ ਹੈ ("),
("नारंगी</span> रंग में दिखाई गई)।", "ਸੰਤਰੀ</span> ਰੰਗ ਵਿੱਚ ਦਿਖਾਈ ਗਈ)।"),
("<th>महीना</th>", "<th>ਮਹੀਨਾ</th>"), ("NIFTY वीकली (मंगल)", "NIFTY weekly (ਮੰਗਲ)"), ("NSE मंथली (आख़िरी मंगल)", "NSE monthly (ਆਖ਼ਰੀ ਮੰਗਲ)"), ("MIDCPNIFTY, स्टॉक</small>", "MIDCPNIFTY, stocks</small>"),
("SENSEX वीकली (गुरु)", "SENSEX weekly (ਵੀਰ)"), ("BSE मंथली (आख़िरी गुरु)", "BSE monthly (ਆਖ਼ਰੀ ਵੀਰ)"),
("ट्रेडिंग छुट्टियाँ", "Trading ਛੁੱਟੀਆਂ"), ("आने वाली मार्केट छुट्टियाँ", "Market ਦੀਆਂ ਆਉਣ ਵਾਲੀਆਂ ਛੁੱਟੀਆਂ"),
("हफ़्ते के वो दिन जब NSE और BSE में equity और F&amp;O बंद रहते हैं। शनिवार और रविवार हमेशा बंद।", "ਹਫ਼ਤੇ ਦੇ ਉਹ ਦਿਨ ਜਦੋਂ NSE ਤੇ BSE ਵਿੱਚ equity ਤੇ F&amp;O ਬੰਦ ਰਹਿੰਦੇ ਹਨ। ਸ਼ਨੀਵਾਰ ਤੇ ਐਤਵਾਰ ਹਮੇਸ਼ਾ ਬੰਦ।"),
("<th>तारीख़</th><th>दिन</th><th>छुट्टी</th>", "<th>ਤਾਰੀਖ਼</th><th>ਦਿਨ</th><th>ਛੁੱਟੀ</th>"),
("शेयर मार्केट का समय क्या है? (share market timing)", "Share market ਦਾ ਸਮਾਂ ਕੀ ਹੈ? (share market timing)"),
("Equity और F&amp;O में ट्रेडिंग सुबह 9:15 से दोपहर 3:30 बजे (IST) तक, सोमवार से शुक्रवार होती है। प्री-ओपन सेशन सुबह 9:00 से 9:15 बजे तक चलता है।", "Equity ਤੇ F&amp;O ਵਿੱਚ trading ਸਵੇਰੇ 9:15 ਤੋਂ ਦੁਪਹਿਰ 3:30 ਵਜੇ (IST) ਤੱਕ, ਸੋਮਵਾਰ ਤੋਂ ਸ਼ੁੱਕਰਵਾਰ ਹੁੰਦੀ ਹੈ। Pre-open session ਸਵੇਰੇ 9:00 ਤੋਂ 9:15 ਵਜੇ ਤੱਕ ਚੱਲਦਾ ਹੈ।"),
("अगर एक्सपायरी के दिन छुट्टी हो तो क्या होता है?", "ਜੇ expiry ਵਾਲੇ ਦਿਨ ਛੁੱਟੀ ਹੋਵੇ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ?"),
("कॉन्ट्रैक्ट उससे पहले वाले ट्रेडिंग दिन पर एक्सपायर होता है। जैसे, अगर मंगलवार को छुट्टी है, तो NIFTY उससे पहले वाले सोमवार को एक्सपायर होगा।", "Contract ਉਸ ਤੋਂ ਪਹਿਲੇ trading ਦਿਨ expire ਹੁੰਦਾ ਹੈ। ਜਿਵੇਂ, ਜੇ ਮੰਗਲਵਾਰ ਨੂੰ ਛੁੱਟੀ ਹੈ, ਤਾਂ NIFTY ਉਸ ਤੋਂ ਪਹਿਲੇ ਸੋਮਵਾਰ ਨੂੰ expire ਹੋਵੇਗਾ।"),
("किन इंडेक्स की वीकली एक्सपायरी होती है?", "ਕਿਹੜੇ index ਦੀ weekly expiry ਹੁੰਦੀ ਹੈ?"),
("सिर्फ़ NSE पर NIFTY 50 (हर मंगलवार) और BSE पर SENSEX (हर गुरुवार)। BANKNIFTY, FINNIFTY, MIDCPNIFTY, BANKEX और स्टॉक F&amp;O महीने में एक बार एक्सपायर होते हैं।", "ਸਿਰਫ਼ NSE 'ਤੇ NIFTY 50 (ਹਰ ਮੰਗਲਵਾਰ) ਤੇ BSE 'ਤੇ SENSEX (ਹਰ ਵੀਰਵਾਰ)। BANKNIFTY, FINNIFTY, MIDCPNIFTY, BANKEX ਤੇ stock F&amp;O ਮਹੀਨੇ ਵਿੱਚ ਇੱਕ ਵਾਰ expire ਹੁੰਦੇ ਹਨ।"),
("मुहूर्त ट्रेडिंग क्या है?", "Muhurat trading ਕੀ ਹੈ?"),
("दिवाली (लक्ष्मी पूजन) पर एक घंटे का खास सेशन। एक्सचेंज इसका सही समय कुछ दिन पहले बताता है।", "ਦੀਵਾਲੀ (ਲਕਸ਼ਮੀ ਪੂਜਨ) 'ਤੇ ਇੱਕ ਘੰਟੇ ਦਾ ਖ਼ਾਸ session। Exchange ਇਸਦਾ ਸਹੀ ਸਮਾਂ ਕੁਝ ਦਿਨ ਪਹਿਲਾਂ ਦੱਸਦਾ ਹੈ।"),
("सिर्फ़ जानकारी के लिए। तारीख़ें एक्सचेंज के मौजूदा नियमों और छुट्टियों की लिस्ट पर आधारित हैं; एक्सचेंज इन्हें बदल सकते हैं। ट्रेड करने से पहले हमेशा NSE और BSE के आधिकारिक सर्कुलर से पक्का करें।", "ਸਿਰਫ਼ ਜਾਣਕਾਰੀ ਲਈ। ਤਾਰੀਖ਼ਾਂ exchange ਦੇ ਮੌਜੂਦਾ ਨਿਯਮਾਂ ਤੇ ਛੁੱਟੀਆਂ ਦੀ list ਦੇ ਹਿਸਾਬ ਨਾਲ ਹਨ; exchange ਇਹਨਾਂ ਨੂੰ ਬਦਲ ਸਕਦੇ ਹਨ। Trade ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹਮੇਸ਼ਾ NSE ਤੇ BSE ਦੇ official circular ਤੋਂ ਪੱਕਾ ਕਰੋ।"),
# the script
('"क्रिसमस"', '"Christmas"'), ('"गणतंत्र दिवस"', '"ਗਣਤੰਤਰ ਦਿਵਸ"'), ("ईद-उल-फ़ित्र (रमज़ान ईद)", "ਈਦ-ਉਲ-ਫ਼ਿਤਰ (ਰਮਜ਼ਾਨ ਈਦ)"), ('"होली"', '"ਹੋਲੀ"'), ("गुड फ़्राइडे", "ਗੁੱਡ ਫ਼੍ਰਾਈਡੇ"), ("डॉ. बाबा साहेब आंबेडकर जयंती", "ਡਾ. ਬਾਬਾ ਸਾਹਿਬ ਅੰਬੇਡਕਰ ਜਯੰਤੀ"),
("श्री राम नवमी", "ਸ੍ਰੀ ਰਾਮ ਨੌਮੀ"), ("श्री महावीर जयंती", "ਸ੍ਰੀ ਮਹਾਵੀਰ ਜਯੰਤੀ"), ("बकरीद", "ਬਕਰੀਦ"), ("मुहर्रम", "ਮੁਹੱਰਮ"), ("दिवाली लक्ष्मी पूजन (खास सेशन में मुहूर्त ट्रेडिंग)", "ਦੀਵਾਲੀ ਲਕਸ਼ਮੀ ਪੂਜਨ (ਖ਼ਾਸ session ਵਿੱਚ Muhurat trading)"),
("आज मार्केट बंद है", "ਅੱਜ market ਬੰਦ ਹੈ"), (" की छुट्टी", " ਦੀ ਛੁੱਟੀ"), ("वीकेंड", "ਹਫ਼ਤੇ ਦੀ ਛੁੱਟੀ"), ("अगला ट्रेडिंग दिन: ", "ਅਗਲਾ trading ਦਿਨ: "),
("आज मार्केट 9:15 AM पर खुलेगा", "ਅੱਜ market 9:15 AM 'ਤੇ ਖੁੱਲ੍ਹੇਗਾ"), ("प्री-ओपन 9:00 से 9:15 AM IST। ट्रेडिंग 9:15 AM से 3:30 PM।", "Pre-open 9:00 ਤੋਂ 9:15 AM IST। Trading 9:15 AM ਤੋਂ 3:30 PM।"),
("प्री-ओपन सेशन चल रहा है", "Pre-open session ਚੱਲ ਰਿਹਾ ਹੈ"), ("सामान्य ट्रेडिंग 9:15 AM IST से शुरू होगी।", "ਆਮ trading 9:15 AM IST ਤੋਂ ਸ਼ੁਰੂ ਹੋਵੇਗੀ।"),
("मार्केट अभी खुला है", "Market ਹੁਣ ਖੁੱਲ੍ਹਾ ਹੈ"), ("आज ट्रेडिंग का समय: 9:15 AM से 3:30 PM IST।", "ਅੱਜ trading ਦਾ ਸਮਾਂ: 9:15 AM ਤੋਂ 3:30 PM IST।"),
("आज का मार्केट बंद हो गया", "ਅੱਜ ਦਾ market ਬੰਦ ਹੋ ਗਿਆ"), ("3:30 PM IST पर बंद हुआ।", "3:30 PM IST 'ਤੇ ਬੰਦ ਹੋਇਆ।"), (" से खिसकी (छुट्टी)", " ਤੋਂ ਬਦਲੀ (ਛੁੱਟੀ)"),
('"आज" : "Today"', '"ਅੱਜ" : "Today"'), ('"कल" : "Tomorrow"', '"ਕੱਲ੍ਹ" : "Tomorrow"'), ('" दिन में"', '" ਦਿਨਾਂ ਵਿੱਚ"'),
("अगली NIFTY वीकली एक्सपायरी", "ਅਗਲੀ NIFTY weekly expiry"), ("अगली NSE मंथली एक्सपायरी", "ਅਗਲੀ NSE monthly expiry"), ("अगली SENSEX वीकली एक्सपायरी", "ਅਗਲੀ SENSEX weekly expiry"), ("अगली BSE मंथली एक्सपायरी", "ਅਗਲੀ BSE monthly expiry"),
("अभी हमारी लिस्ट में कोई आने वाली छुट्टी नहीं है।", "ਹੁਣ ਸਾਡੀ list ਵਿੱਚ ਕੋਈ ਆਉਣ ਵਾਲੀ ਛੁੱਟੀ ਨਹੀਂ ਹੈ।"),
(' की तारीख़ें</b> NSE की आधिकारिक छुट्टियों की लिस्ट (22 दिसंबर 2026 का सर्कुलर) के हिसाब से हैं। ', ' ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ</b> NSE ਦੀ official ਛੁੱਟੀਆਂ ਦੀ list (22 ਦਸੰਬਰ 2026 ਦਾ circular) ਦੇ ਹਿਸਾਬ ਨਾਲ ਹਨ। '),
(' की तारीख़ें सिर्फ़ हफ़्ते के दिन के नियम से हैं और नई लिस्ट आने पर बदल सकती हैं।', ' ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਸਿਰਫ਼ ਹਫ਼ਤੇ ਦੇ ਦਿਨ ਦੇ ਨਿਯਮ ਨਾਲ ਹਨ ਤੇ ਨਵੀਂ list ਆਉਣ \'ਤੇ ਬਦਲ ਸਕਦੀਆਂ ਹਨ।'),
('const HI = document.documentElement.lang === "hi", LOC = HI ? "hi-IN" : "en-IN"', 'const HI = true, LOC = "en-IN"'),
# browsers often have no Punjabi dates, so the names are here
("const dstr = (d, o) => d.toLocaleDateString(LOC, o);", """const PN = { Jan: "ਜਨਵਰੀ", Feb: "ਫ਼ਰਵਰੀ", Mar: "ਮਾਰਚ", Apr: "ਅਪ੍ਰੈਲ", May: "ਮਈ", Jun: "ਜੂਨ", Jul: "ਜੁਲਾਈ", Aug: "ਅਗਸਤ", Sep: "ਸਤੰਬਰ", Oct: "ਅਕਤੂਬਰ", Nov: "ਨਵੰਬਰ", Dec: "ਦਸੰਬਰ", Mon: "ਸੋਮਵਾਰ", Tue: "ਮੰਗਲਵਾਰ", Wed: "ਬੁੱਧਵਾਰ", Thu: "ਵੀਰਵਾਰ", Fri: "ਸ਼ੁੱਕਰਵਾਰ", Sat: "ਸ਼ਨੀਵਾਰ", Sun: "ਐਤਵਾਰ" };
  const dstr = (d, o) => d.toLocaleDateString(LOC, o).replace(/[A-Z][a-z]+/g, w => PN[w.slice(0, 3)] || w);"""),
]
_h = holidays_hi
for _a, _b in sorted(HOL_PA, key=lambda x: -len(x[0])):
    assert _a in _h, f"HOL_PA: not on the Hindi page any more: {_a[:60]}"
    _h = _h.replace(_a, _b)
page("holidays.html", "Share Market ਦੀਆਂ ਛੁੱਟੀਆਂ 2027 ਤੇ F&O Expiry Calendar – ajj market khulla hai? | Stock Market Guru Ji",
     "ਕੀ ਅੱਜ share market ਖੁੱਲ੍ਹਾ ਹੈ? NSE ਤੇ BSE ਦੀਆਂ 2027 ਦੀਆਂ ਛੁੱਟੀਆਂ ਤੇ ਹਰ NIFTY weekly, SENSEX weekly ਤੇ monthly F&O expiry ਦੀ ਤਾਰੀਖ਼ ਪੰਜਾਬੀ ਵਿੱਚ।",
     _h, "Trading Tools", lang="pa")
