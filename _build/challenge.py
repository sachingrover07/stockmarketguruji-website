# The 21-day discipline challenge, in English, Hindi and Punjabi. Run from build_site.py with exec(), after pa.py.
# One small task a day; the page works without any trade or market data. Ticks and notes stay in the visitor's browser (assets/challenge.js).
_J = "https://journal.stockmarketguruji.co.in/"
_TOP = {
 "en": ("Free challenge", "21-Day Trading Discipline Challenge", "One small task a day, about 10 minutes. No trade needed. At the end you have your own written trading plan.", "21-Day Challenge",
        "21-Day Trading Discipline Challenge: One Small Task a Day, Free | Stock Market Guru Ji", "A free 21-day trading discipline challenge: one 10-minute task a day on risk, stop loss, trading plan and habits. Tick each day and keep your notes. No sign-up."),
 "hi": ("फ्री चैलेंज", "21 दिन का ट्रेडिंग डिसिप्लिन चैलेंज", "रोज़ एक छोटा काम, करीब 10 मिनट। ट्रेड करना ज़रूरी नहीं। आख़िर में आपके पास अपना लिखा हुआ ट्रेडिंग प्लान होगा।", "21 दिन का चैलेंज",
        "21 दिन का ट्रेडिंग डिसिप्लिन चैलेंज – रोज़ एक छोटा काम, फ्री | Stock Market Guru Ji", "फ्री 21 दिन का trading discipline challenge: रिस्क, स्टॉप लॉस, ट्रेडिंग प्लान और आदतों पर रोज़ 10 मिनट का एक काम। हर दिन टिक करें और नोट लिखें। साइन अप नहीं चाहिए।"),
 "pa": ("ਫ੍ਰੀ challenge", "21 ਦਿਨਾਂ ਦਾ Trading Discipline Challenge", "ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ, ਕਰੀਬ 10 ਮਿੰਟ। Trade ਕਰਨਾ ਜ਼ਰੂਰੀ ਨਹੀਂ। ਅਖੀਰ ਵਿੱਚ ਤੁਹਾਡੇ ਕੋਲ ਆਪਣਾ ਲਿਖਿਆ ਹੋਇਆ trading plan ਹੋਵੇਗਾ।", "21 ਦਿਨਾਂ ਦਾ challenge",
        "21 ਦਿਨਾਂ ਦਾ Trading Discipline Challenge ਪੰਜਾਬੀ ਵਿੱਚ – ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ | Stock Market Guru Ji", "ਫ੍ਰੀ 21 ਦਿਨਾਂ ਦਾ trading discipline challenge: risk, stop loss, trading plan ਤੇ ਆਦਤਾਂ 'ਤੇ ਰੋਜ਼ 10 ਮਿੰਟ ਦਾ ਇੱਕ ਕੰਮ। ਹਰ ਦਿਨ tick ਕਰੋ ਤੇ note ਲਿਖੋ।"),
}
_UI = {
 "en": dict(day="Day", start="Day 1 is open. Start today.", note="My note (optional)", done="Done for today", saved="Your ticks and notes are saved on this device only. Nothing is sent to us.",
            miss="Missed a day? No problem. Carry on from the same day.", js="Please turn on JavaScript to tick the days. You can still read every task here.", reset="Start again from day 1",
            fin="You finished all 21 days!", fint="Your notes are now your trading plan. Read them once a week.", share="Share the challenge", nxt="Read the free lessons"),
 "hi": dict(day="दिन", start="पहला दिन खुला है। आज ही शुरू करें।", note="मेरा नोट (ज़रूरी नहीं)", done="आज का काम हो गया", saved="आपके टिक और नोट सिर्फ़ इसी डिवाइस पर सेव होते हैं। हमारे पास कुछ नहीं आता।",
            miss="कोई दिन छूट गया? कोई बात नहीं। वहीं से आगे बढ़ें।", js="दिन टिक करने के लिए JavaScript चालू करें। सारे काम यहाँ फिर भी पढ़ सकते हैं।", reset="पहले दिन से फिर शुरू करें",
            fin="आपने पूरे 21 दिन कर लिए!", fint="आपके लिखे नोट ही अब आपका ट्रेडिंग प्लान हैं। हफ़्ते में एक बार इन्हें पढ़ें।", share="चैलेंज शेयर करें", nxt="फ्री लेसन पढ़ें"),
 "pa": dict(day="ਦਿਨ", start="ਪਹਿਲਾ ਦਿਨ ਖੁੱਲ੍ਹਾ ਹੈ। ਅੱਜ ਹੀ ਸ਼ੁਰੂ ਕਰੋ।", note="ਮੇਰਾ note (ਜ਼ਰੂਰੀ ਨਹੀਂ)", done="ਅੱਜ ਦਾ ਕੰਮ ਹੋ ਗਿਆ", saved="ਤੁਹਾਡੇ tick ਤੇ notes ਸਿਰਫ਼ ਇਸੇ device 'ਤੇ save ਹੁੰਦੇ ਹਨ। ਸਾਡੇ ਕੋਲ ਕੁਝ ਨਹੀਂ ਆਉਂਦਾ।",
            miss="ਕੋਈ ਦਿਨ ਰਹਿ ਗਿਆ? ਕੋਈ ਗੱਲ ਨਹੀਂ। ਉੱਥੋਂ ਹੀ ਅੱਗੇ ਵਧੋ।", js="ਦਿਨ tick ਕਰਨ ਲਈ JavaScript ਚਾਲੂ ਕਰੋ। ਸਾਰੇ ਕੰਮ ਇੱਥੇ ਫਿਰ ਵੀ ਪੜ੍ਹ ਸਕਦੇ ਹੋ।", reset="ਪਹਿਲੇ ਦਿਨ ਤੋਂ ਫਿਰ ਸ਼ੁਰੂ ਕਰੋ",
            fin="ਤੁਸੀਂ ਪੂਰੇ 21 ਦਿਨ ਕਰ ਲਏ!", fint="ਤੁਹਾਡੇ ਲਿਖੇ notes ਹੀ ਹੁਣ ਤੁਹਾਡਾ trading plan ਹਨ। ਹਫ਼ਤੇ ਵਿੱਚ ਇੱਕ ਵਾਰ ਇਨ੍ਹਾਂ ਨੂੰ ਪੜ੍ਹੋ।", share="Challenge share ਕਰੋ", nxt="ਫ੍ਰੀ lessons ਪੜ੍ਹੋ"),
}
_WEEK = {"en": ("Week 1: Know yourself", "Week 2: Make your plan", "Week 3: Build the habit"),
         "hi": ("हफ़्ता 1: खुद को जानें", "हफ़्ता 2: अपना प्लान बनाएँ", "हफ़्ता 3: आदत बनाएँ"),
         "pa": ("ਹਫ਼ਤਾ 1: ਆਪਣੇ ਆਪ ਨੂੰ ਜਾਣੋ", "ਹਫ਼ਤਾ 2: ਆਪਣਾ plan ਬਣਾਓ", "ਹਫ਼ਤਾ 3: ਆਦਤ ਬਣਾਓ")}
_LINK = {  # day: page, link text
 3: ("position-sizing.html", "Lesson: the 1% rule", "लेसन: 1% नियम", "Lesson: 1% rule"),
 6: ("trading-psychology.html", "Lesson: trading psychology", "लेसन: ट्रेडिंग साइकोलॉजी", "Lesson: trading psychology"),
 8: ("support-resistance.html", "Lesson: support and resistance", "लेसन: सपोर्ट और रेजिस्टेंस", "Lesson: support ਤੇ resistance"),
 9: ("order-types.html", "Lesson: order types", "लेसन: ऑर्डर के प्रकार", "Lesson: order types"),
 10: ("risk-reward.html", "Lesson: risk : reward", "लेसन: रिस्क : रिवॉर्ड", "Lesson: risk : reward"),
 11: (_J + "#pos", "Open the position size calculator", "पोज़िशन साइज़ कैलकुलेटर खोलें", "Position size calculator ਖੋਲ੍ਹੋ"),
 12: ("brokerage.html", "Open the charges calculator", "चार्ज कैलकुलेटर खोलें", "Charges calculator ਖੋਲ੍ਹੋ (ਹਿੰਦੀ ਵਿੱਚ)"),
}
_DAYS = {
 "en": [
  ("Write why you want to trade", "Write one honest line: why do I want to trade? Keep it where you will see it every day."),
  ("Fix the amount you can afford to lose", "Write the amount you could lose without touching rent, fees, loan EMIs or savings. If it is zero, only learn for now."),
  ("Set your 1% limit", "Work out 1% of that amount. For ₹50,000 it is ₹500. This is the most you would risk in one trade."),
  ("Set a daily loss limit", "Write the loss at which you stop for the day, for example two full-risk trades. After that, the app stays closed."),
  ("Look back at your last 5 trades", "For each one, write why you entered and why you exited. No trades yet? Write what worries you most about trading."),
  ("Name your costliest mistake", "Pick one: no stop loss, late entry, too much quantity or a revenge trade. Write one rule that stops it."),
  ("A day without the market", "No charts, no tips, no market videos today. Only read your notes of the last six days once."),
  ("Write your entry rule", "In two lines, write what must be on the chart before you enter. If you cannot write it, you are guessing."),
  ("Stop loss before entry", "Open 3 old charts. On each one, mark the stop loss first and the entry after it."),
  ("Measure risk and reward", "On the same 3 charts, write how much you would risk and how much you could gain. Which ones were not worth it?"),
  ("Work out the quantity", "Take one of those charts and work out the quantity from your 1% limit. Never choose it by feeling."),
  ("Count your charges", "Work out all charges on one usual trade. See how much it must move before you earn anything."),
  ("Write a one-page plan", "Put it on one page: entry rule, stop loss, target, quantity and daily loss limit."),
  ("Leave one tips group", "Leave or mute one group that sends buy and sell calls. Write how that feels."),
  ("Wait 10 minutes", "Whenever you feel like entering today, write the reason and wait 10 minutes. Does the reason still hold?"),
  ("Make a stop loss promise", "Write it and sign it: I will never move my stop loss further away."),
  ("Fix your screen time", "Choose fixed times to look at the market, for example twice a day. The rest of the day the app stays closed."),
  ("Plan for a bad day", "Write what you will do right after a loss: a walk, water, a phone call. A new trade is not on the list."),
  ("Practise saying no", "Look at 5 old charts. Find at least 2 where your rule says no trade. Saying no is also a skill."),
  ("Write one journal page", "Write one old trade or one chart study: reason, plan, result and how you felt. A plain notebook is enough."),
  ("Read everything once", "Read all your notes. Keep the 3 rules that helped you most, and fix a date to read them again."),
 ],
 "hi": [
  ("लिखें कि ट्रेडिंग क्यों करनी है", "एक सच्ची लाइन लिखें: मुझे ट्रेडिंग क्यों करनी है? इसे वहाँ रखें जहाँ रोज़ नज़र पड़े।"),
  ("तय करें कि कितना पैसा खो सकते हैं", "वह रकम लिखें जो चली जाए तो भी किराया, फ़ीस, EMI और बचत पर असर न पड़े। अगर वह ज़ीरो है, तो अभी सिर्फ़ सीखें।"),
  ("अपनी 1% लिमिट निकालें", "उस रकम का 1% निकालें। ₹50,000 का 1% ₹500 होता है। एक ट्रेड में इससे ज़्यादा रिस्क नहीं।"),
  ("एक दिन के नुकसान की लिमिट", "लिखें कि कितने नुकसान पर उस दिन रुक जाएँगे, जैसे पूरे रिस्क वाले दो ट्रेड। उसके बाद ऐप बंद।"),
  ("अपने पिछले 5 ट्रेड देखें", "हर ट्रेड के लिए लिखें कि एंट्री क्यों ली और बाहर क्यों निकले। अभी तक ट्रेड नहीं किया? लिखें कि ट्रेडिंग में सबसे ज़्यादा डर किस बात का है।"),
  ("अपनी सबसे महँगी गलती पहचानें", "एक चुनें: स्टॉप लॉस नहीं लगाया, देर से एंट्री, ज़्यादा quantity या बदले वाला ट्रेड। उसे रोकने का एक नियम लिखें।"),
  ("एक दिन मार्केट के बिना", "आज चार्ट, टिप्स और मार्केट के वीडियो नहीं। बस पिछले छह दिन के नोट एक बार पढ़ें।"),
  ("अपना एंट्री का नियम लिखें", "दो लाइन में लिखें कि एंट्री से पहले चार्ट पर क्या दिखना चाहिए। अगर लिख नहीं पा रहे, तो वह अंदाज़ा है।"),
  ("पहले स्टॉप लॉस, फिर एंट्री", "3 पुराने चार्ट खोलें। हर चार्ट पर पहले स्टॉप लॉस लगाएँ, एंट्री उसके बाद।"),
  ("रिस्क और रिवॉर्ड नापें", "उन्हीं 3 चार्ट पर लिखें कि कितना रिस्क था और कितना मिल सकता था। कौन सा ट्रेड लेने लायक नहीं था?"),
  ("Quantity हिसाब से निकालें", "उनमें से एक चार्ट लें और अपनी 1% लिमिट से quantity निकालें। Quantity कभी मन से न चुनें।"),
  ("अपने चार्ज गिनें", "अपने एक आम ट्रेड के सारे चार्ज निकालें। देखें कि कमाई शुरू होने से पहले भाव कितना चलना चाहिए।"),
  ("एक पेज का प्लान लिखें", "एक ही पेज पर लिखें: एंट्री का नियम, स्टॉप लॉस, टारगेट, quantity और दिन के नुकसान की लिमिट।"),
  ("एक टिप्स वाला ग्रुप छोड़ें", "Buy और sell की कॉल देने वाला एक ग्रुप छोड़ें या म्यूट करें। लिखें कि कैसा लगा।"),
  ("10 मिनट रुकें", "आज जब भी एंट्री लेने का मन करे, कारण लिखें और 10 मिनट रुकें। क्या कारण अब भी सही लगता है?"),
  ("स्टॉप लॉस का वादा", "लिखें और नीचे साइन करें: मैं अपना स्टॉप लॉस कभी और दूर नहीं करूँगा या करूँगी।"),
  ("स्क्रीन देखने का समय तय करें", "मार्केट देखने का समय तय करें, जैसे दिन में दो बार। बाकी समय ऐप बंद रहे।"),
  ("बुरे दिन का प्लान", "लिखें कि नुकसान के तुरंत बाद क्या करेंगे: टहलना, पानी पीना, किसी से बात करना। नया ट्रेड इस लिस्ट में नहीं है।"),
  ("ना कहने की प्रैक्टिस", "5 पुराने चार्ट देखें। कम से कम 2 ऐसे ढूँढें जहाँ आपका नियम कहता है: ट्रेड नहीं। ना कहना भी एक स्किल है।"),
  ("जर्नल का एक पेज लिखें", "एक पुराना ट्रेड या एक चार्ट स्टडी लिखें: कारण, प्लान, नतीजा और कैसा लगा। साधारण कॉपी भी चलेगी।"),
  ("सब कुछ एक बार पढ़ें", "अपने सारे नोट पढ़ें। जो 3 नियम सबसे ज़्यादा काम आए, उन्हें रखें, और दोबारा पढ़ने की तारीख तय करें।"),
 ],
 "pa": [
  ("ਲਿਖੋ ਕਿ trading ਕਿਉਂ ਕਰਨੀ ਹੈ", "ਇੱਕ ਸੱਚੀ ਲਾਈਨ ਲਿਖੋ: ਮੈਂ trading ਕਿਉਂ ਕਰਨੀ ਹੈ? ਇਸ ਨੂੰ ਉੱਥੇ ਰੱਖੋ ਜਿੱਥੇ ਰੋਜ਼ ਨਜ਼ਰ ਪਵੇ।"),
  ("ਤੈਅ ਕਰੋ ਕਿ ਕਿੰਨਾ ਪੈਸਾ ਗੁਆ ਸਕਦੇ ਹੋ", "ਉਹ ਰਕਮ ਲਿਖੋ ਜੋ ਚਲੀ ਜਾਵੇ ਤਾਂ ਵੀ ਕਿਰਾਏ, ਫੀਸ, EMI ਤੇ ਬੱਚਤ 'ਤੇ ਅਸਰ ਨਾ ਪਵੇ। ਜੇ ਉਹ ਜ਼ੀਰੋ ਹੈ, ਤਾਂ ਹਾਲੇ ਸਿਰਫ਼ ਸਿੱਖੋ।"),
  ("ਆਪਣੀ 1% limit ਕੱਢੋ", "ਉਸ ਰਕਮ ਦਾ 1% ਕੱਢੋ। ₹50,000 ਦਾ 1% ₹500 ਹੁੰਦਾ ਹੈ। ਇੱਕ trade ਵਿੱਚ ਇਸ ਤੋਂ ਵੱਧ risk ਨਹੀਂ।"),
  ("ਇੱਕ ਦਿਨ ਦੇ ਨੁਕਸਾਨ ਦੀ limit", "ਲਿਖੋ ਕਿ ਕਿੰਨੇ ਨੁਕਸਾਨ 'ਤੇ ਉਸ ਦਿਨ ਰੁਕ ਜਾਓਗੇ, ਜਿਵੇਂ ਪੂਰੇ risk ਵਾਲੇ ਦੋ trade। ਉਸ ਤੋਂ ਬਾਅਦ app ਬੰਦ।"),
  ("ਆਪਣੇ ਪਿਛਲੇ 5 trade ਦੇਖੋ", "ਹਰ trade ਲਈ ਲਿਖੋ ਕਿ entry ਕਿਉਂ ਲਈ ਤੇ ਬਾਹਰ ਕਿਉਂ ਨਿਕਲੇ। ਹਾਲੇ trade ਨਹੀਂ ਕੀਤਾ? ਲਿਖੋ ਕਿ trading ਵਿੱਚ ਸਭ ਤੋਂ ਵੱਧ ਡਰ ਕਿਸ ਗੱਲ ਦਾ ਹੈ।"),
  ("ਆਪਣੀ ਸਭ ਤੋਂ ਮਹਿੰਗੀ ਗਲਤੀ ਪਛਾਣੋ", "ਇੱਕ ਚੁਣੋ: stop loss ਨਹੀਂ ਲਾਇਆ, ਦੇਰ ਨਾਲ entry, ਵੱਧ quantity ਜਾਂ ਬਦਲੇ ਵਾਲਾ trade। ਉਸ ਨੂੰ ਰੋਕਣ ਦਾ ਇੱਕ ਨਿਯਮ ਲਿਖੋ।"),
  ("ਇੱਕ ਦਿਨ market ਤੋਂ ਬਿਨਾਂ", "ਅੱਜ chart, tips ਤੇ market ਦੇ videos ਨਹੀਂ। ਬੱਸ ਪਿਛਲੇ ਛੇ ਦਿਨਾਂ ਦੇ notes ਇੱਕ ਵਾਰ ਪੜ੍ਹੋ।"),
  ("ਆਪਣਾ entry ਦਾ ਨਿਯਮ ਲਿਖੋ", "ਦੋ ਲਾਈਨਾਂ ਵਿੱਚ ਲਿਖੋ ਕਿ entry ਤੋਂ ਪਹਿਲਾਂ chart 'ਤੇ ਕੀ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇ ਲਿਖ ਨਹੀਂ ਪਾ ਰਹੇ, ਤਾਂ ਉਹ ਅੰਦਾਜ਼ਾ ਹੈ।"),
  ("ਪਹਿਲਾਂ stop loss, ਫਿਰ entry", "3 ਪੁਰਾਣੇ chart ਖੋਲ੍ਹੋ। ਹਰ chart 'ਤੇ ਪਹਿਲਾਂ stop loss ਲਾਓ, entry ਉਸ ਤੋਂ ਬਾਅਦ।"),
  ("Risk ਤੇ reward ਨਾਪੋ", "ਉਨ੍ਹਾਂ ਹੀ 3 charts 'ਤੇ ਲਿਖੋ ਕਿ ਕਿੰਨਾ risk ਸੀ ਤੇ ਕਿੰਨਾ ਮਿਲ ਸਕਦਾ ਸੀ। ਕਿਹੜਾ trade ਲੈਣ ਲਾਇਕ ਨਹੀਂ ਸੀ?"),
  ("Quantity ਹਿਸਾਬ ਨਾਲ ਕੱਢੋ", "ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਇੱਕ chart ਲਓ ਤੇ ਆਪਣੀ 1% limit ਤੋਂ quantity ਕੱਢੋ। Quantity ਕਦੇ ਮਨ ਨਾਲ ਨਾ ਚੁਣੋ।"),
  ("ਆਪਣੇ charges ਗਿਣੋ", "ਆਪਣੇ ਇੱਕ ਆਮ trade ਦੇ ਸਾਰੇ charges ਕੱਢੋ। ਦੇਖੋ ਕਿ ਕਮਾਈ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਭਾਅ ਕਿੰਨਾ ਚੱਲਣਾ ਚਾਹੀਦਾ ਹੈ।"),
  ("ਇੱਕ ਪੰਨੇ ਦਾ plan ਲਿਖੋ", "ਇੱਕੋ ਪੰਨੇ 'ਤੇ ਲਿਖੋ: entry ਦਾ ਨਿਯਮ, stop loss, target, quantity ਤੇ ਦਿਨ ਦੇ ਨੁਕਸਾਨ ਦੀ limit।"),
  ("Tips ਵਾਲਾ ਇੱਕ group ਛੱਡੋ", "Buy ਤੇ sell ਦੀ call ਦੇਣ ਵਾਲਾ ਇੱਕ group ਛੱਡੋ ਜਾਂ mute ਕਰੋ। ਲਿਖੋ ਕਿ ਕਿਵੇਂ ਲੱਗਿਆ।"),
  ("10 ਮਿੰਟ ਰੁਕੋ", "ਅੱਜ ਜਦੋਂ ਵੀ entry ਲੈਣ ਦਾ ਮਨ ਕਰੇ, ਕਾਰਨ ਲਿਖੋ ਤੇ 10 ਮਿੰਟ ਰੁਕੋ। ਕੀ ਕਾਰਨ ਹਾਲੇ ਵੀ ਸਹੀ ਲੱਗਦਾ ਹੈ?"),
  ("Stop loss ਦਾ ਵਾਅਦਾ", "ਲਿਖੋ ਤੇ ਹੇਠਾਂ sign ਕਰੋ: ਮੈਂ ਆਪਣਾ stop loss ਕਦੇ ਹੋਰ ਦੂਰ ਨਹੀਂ ਕਰਾਂਗਾ ਜਾਂ ਕਰਾਂਗੀ।"),
  ("Screen ਦੇਖਣ ਦਾ ਸਮਾਂ ਤੈਅ ਕਰੋ", "Market ਦੇਖਣ ਦਾ ਸਮਾਂ ਤੈਅ ਕਰੋ, ਜਿਵੇਂ ਦਿਨ ਵਿੱਚ ਦੋ ਵਾਰ। ਬਾਕੀ ਸਮਾਂ app ਬੰਦ ਰਹੇ।"),
  ("ਮਾੜੇ ਦਿਨ ਦਾ plan", "ਲਿਖੋ ਕਿ ਨੁਕਸਾਨ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਕੀ ਕਰੋਗੇ: ਸੈਰ, ਪਾਣੀ ਪੀਣਾ, ਕਿਸੇ ਨਾਲ ਗੱਲ। ਨਵਾਂ trade ਇਸ list ਵਿੱਚ ਨਹੀਂ ਹੈ।"),
  ("ਨਾਂਹ ਕਹਿਣ ਦੀ practice", "5 ਪੁਰਾਣੇ chart ਦੇਖੋ। ਘੱਟੋ-ਘੱਟ 2 ਅਜਿਹੇ ਲੱਭੋ ਜਿੱਥੇ ਤੁਹਾਡਾ ਨਿਯਮ ਕਹਿੰਦਾ ਹੈ: trade ਨਹੀਂ। ਨਾਂਹ ਕਹਿਣਾ ਵੀ ਇੱਕ skill ਹੈ।"),
  ("Journal ਦਾ ਇੱਕ ਪੰਨਾ ਲਿਖੋ", "ਇੱਕ ਪੁਰਾਣਾ trade ਜਾਂ ਇੱਕ chart study ਲਿਖੋ: ਕਾਰਨ, plan, ਨਤੀਜਾ ਤੇ ਕਿਵੇਂ ਲੱਗਿਆ। ਸਾਦੀ ਕਾਪੀ ਵੀ ਚੱਲੇਗੀ।"),
  ("ਸਭ ਕੁਝ ਇੱਕ ਵਾਰ ਪੜ੍ਹੋ", "ਆਪਣੇ ਸਾਰੇ notes ਪੜ੍ਹੋ। ਜਿਹੜੇ 3 ਨਿਯਮ ਸਭ ਤੋਂ ਵੱਧ ਕੰਮ ਆਏ, ਉਨ੍ਹਾਂ ਨੂੰ ਰੱਖੋ, ਤੇ ਦੁਬਾਰਾ ਪੜ੍ਹਨ ਦੀ ਤਾਰੀਖ਼ ਤੈਅ ਕਰੋ।"),
 ],
}
_CCSS = """<style>
.ch{max-width:820px;margin:0 auto}
.chp{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:var(--shadow);margin:0 0 26px}
.chp b{display:block;color:var(--navy);font-size:20px;line-height:1.3}.chp small{display:block;color:var(--muted);font-size:14px;margin-top:10px}
.chg{display:grid;grid-template-columns:repeat(21,1fr);gap:6px;margin:14px 0 0}
.chg a{display:grid;place-items:center;height:36px;border-radius:9px;background:#eef2f7;color:#475569;font-weight:700;font-size:13.5px;text-decoration:none;border:2px solid transparent}
.chg a.ok{background:#16a34a;color:#fff}.chg a.now{background:#fff;border-color:#16a34a;color:#166534}
.chw{font-size:19px;color:var(--navy);margin:28px 0 12px}
.chd{background:#fff;border:1px solid var(--line);border-radius:14px;margin:0 0 10px;scroll-margin-top:84px}
.chd summary{display:flex;gap:13px;align-items:center;padding:13px 16px;cursor:pointer;list-style:none}.chd summary::-webkit-details-marker{display:none}
.chd .n{flex:none;width:36px;height:36px;border-radius:10px;background:#eef2f7;color:#475569;font-weight:800;font-size:15px;display:grid;place-items:center}
.chd h3{margin:0;font-size:16.5px;line-height:1.35;color:var(--navy)}.chd summary svg{flex:none;width:18px;height:18px;margin-left:auto;stroke:var(--muted);fill:none;stroke-width:2;transition:transform .2s}.chd[open] summary svg{transform:rotate(180deg)}
.chd.ok .n{background:#16a34a;color:#fff}.chd.now{border:2px solid #22c55e;box-shadow:0 10px 28px rgba(22,163,74,.13)}.chd.now .n{background:var(--green-soft);color:#166534}
.chb{padding:0 16px 16px 65px}.chb p{margin:0 0 12px;color:var(--body);font-size:16.5px}.chb p a{color:var(--blue);font-weight:600}
.chb label{display:block;font-size:13.5px;font-weight:600;color:var(--muted);margin:0 0 5px}
.chb textarea{display:block;width:100%;min-height:74px;font:inherit;font-size:16px;color:var(--ink);background:#f8fafc;border:1.5px solid #cbd5e1;border-radius:12px;padding:10px 12px;resize:vertical;margin:0 0 12px}.chb textarea:focus{outline:0;border-color:#16a34a}
.chb button,.chx button{font-family:inherit;cursor:pointer;min-height:46px}.chb button:disabled{background:#eef2f7;color:#64748b;cursor:default;transform:none}.chb button:disabled::after{display:none}
.chf{background:#f0fdf4;border:1px solid #bbf7d0;border-radius:18px;padding:22px;margin:26px 0 0}.chf[hidden]{display:none}.chf h2{margin:0 0 6px;font-size:22px;color:#166534}.chf p{margin:0;color:var(--body)}
.chf ul{list-style:none;margin:14px 0 0;padding:0}.chf li{background:#fff;border-radius:12px;padding:11px 14px;margin:0 0 8px;white-space:pre-wrap;overflow-wrap:anywhere;color:var(--ink)}.chf li b{display:block;color:#166534;font-size:14px}
.chx{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0 0}.chx [hidden]{display:none}
@media (max-width:700px){.chg{grid-template-columns:repeat(7,1fr);gap:7px}.chg a{height:40px}.chb{padding-left:16px}}
</style>"""
_CV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'

def _challenge(lang):
    u, k = _UI[lang], {"en": 1, "hi": 2, "pa": 3}[lang]; days = _DAYS[lang]; assert len(days) == 21
    P = "" if lang == "en" else "../"; top = _TOP[lang]; rows = ""
    for i, (t, p) in enumerate(days, 1):
        if i % 7 == 1: rows += f'<h2 class="chw">{_WEEK[lang][i // 7]}</h2>'
        a = ""
        if i in _LINK:
            l = _LINK[i]; h = l[0] if lang == "en" else hil(l[0]); a = f' <a href="{h}">{l[k]} →</a>'
        rows += (f'<details class="chd" id="d{i}" data-day="{i}"{" open" if i == 1 else ""}><summary><span class="n">{i}</span><h3>{t}</h3>{_CV}</summary><div class="chb"><p>{p}{a}</p>'
                 f'<div class="chi" hidden><label for="n{i}">{u["note"]}</label><textarea id="n{i}" maxlength="1000"></textarea><button class="btn primary" type="button">{u["done"]}</button></div></div></details>')
    dots = "".join(f'<a href="#d{i}" aria-label="{u["day"]} {i}">{i}</a>' for i in range(1, 22))
    return phead(*top[:4], hi=lang != "en") + _CCSS + f'''
<section style="padding-top:36px"><div class="wrap"><div class="ch" id="ch">
  <div class="chp"><b id="chs" aria-live="polite">{u["start"]}</b><div class="chg">{dots}</div><small>{u["miss"]}<br>{u["saved"]}</small><noscript><small>{u["js"]}</small></noscript></div>
  {rows}
  <div class="chf" id="chf" hidden tabindex="-1"><h2>{u["fin"]}</h2><p>{u["fint"]}</p><ul id="chl"></ul></div>
  <div class="chx"><button class="btn primary" type="button" id="chshare" hidden>{u["share"]}</button><a class="btn ghost" href="learn.html">{u["nxt"]}</a><button class="btn ghost" type="button" id="chreset" hidden>{u["reset"]}</button></div>
</div></div></section>
<script src="{P}assets/challenge.js?v=1"></script>'''

for _l in ("en", "hi", "pa"):
    page("discipline-challenge.html", _TOP[_l][4], _TOP[_l][5], _challenge(_l), "Free Learning", _l)
