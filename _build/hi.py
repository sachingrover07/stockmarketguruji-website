# Hindi pages (/hi/). Run from build_site.py with exec(), so every name defined there is available here.
# Text is simple Hindi in Devanagari; trading words (NIFTY, CE, PE, SL, Target) stay in English.
# Titles and descriptions also carry the Hinglish words people type into Google.

def _one_script(body):
    assert body.count("<script>") == 1, "expected one script"
    return body[body.index("<script>"):]

def _sub(s, pairs):
    for a, b in pairs:
        assert a in s, a
        s = s.replace(a, b)
    return s

def card_hi(icon, cls, h, p, link, label, badge=""):
    return card(icon, cls, h, p, hil(link), label, badge)

def faq_hi(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"

# ---------------- HOME (hi) ----------------
SIPCALC_HI = _sub(SIPCALC, [
    ("Free SIP calculators", "फ्री SIP कैलकुलेटर"),
    ("See how small savings can grow", "देखें, छोटी बचत कैसे बढ़ सकती है"),
    ("Monthly SIP, one-time lump sum or a step-up SIP that grows every year. Move the sliders and watch it change.",
     "मासिक SIP, एक बार का निवेश (lump sum) या हर साल बढ़ने वाली step-up SIP। स्लाइडर खिसकाएँ और बदलाव देखें।"),
    (">Lump sum</button>", ">एकमुश्त (Lump sum)</button>"),
    ("Monthly investment", "हर महीने निवेश"), ("Step-up every year", "हर साल बढ़ोतरी"),
    ("Expected return a year", "अनुमानित सालाना रिटर्न"), ("Time period", "समय अवधि"), ("<span> yrs</span>", "<span> साल</span>"),
    ("Estimated value", "अनुमानित वैल्यू"), ("</i>Invested<b", "</i>निवेश<b"), ("</i>Est. returns<b", "</i>अनुमानित रिटर्न<b"),
    ("<div>Total value<b", "<div>कुल वैल्यू<b"), ("<span>Year 1</span><span>Year 10</span>", "<span>साल 1</span><span>साल 10</span>"),
    ('aria-label="Value at the end of each year"', 'aria-label="हर साल के अंत में वैल्यू"'),
    ("Illustration only. Returns are assumed, not promised; real market returns go up and down and can be negative. Not investment advice.",
     "सिर्फ़ उदाहरण के लिए। रिटर्न मान कर लिया गया है, इसकी कोई गारंटी नहीं; मार्केट का असली रिटर्न ऊपर-नीचे होता है और नेगेटिव भी हो सकता है। निवेश की सलाह नहीं।"),
    ("Open full calculator with yearly table →", "सालाना टेबल के साथ पूरा कैलकुलेटर खोलें →"),
])

_home_style = home[:home.index('<header class="hero dark"')]
home_hi = _home_style + f'''
<header class="hero dark" style="position:relative;overflow:hidden">
  <span class="bgblob" style="background:#2563eb;top:-260px;right:-160px;opacity:.25"></span><span class="bgblob" style="background:#22c55e;bottom:-300px;left:-200px;animation-delay:-6s;opacity:.18"></span>
  <div class="wrap" style="position:relative">
    <div class="intro">
      <span class="tag">STOCK MARKET GURU JI</span>
      <h1>सीखें. समझें.<br>जुड़ें. <em>आगे बढ़ें.</em></h1>
      <p class="lead">आसान कोर्स, काम के टूल्स और सीखने वालों की कम्युनिटी के साथ शेयर मार्केट की समझ बनाइए। पहले शिक्षा: कोई टिप्स नहीं, कोई शॉर्टकट नहीं।</p>
      <div class="ctas"><a class="btn go" href="learn.html">नए हैं? फ्री लेसन से शुरू करें</a><a class="btn line" href="tools.html">टूल्स देखें</a></div>
      <div class="points"><span>{TICK}नए लोगों के लिए आसान</span><span>{TICK}पहले रिस्क, फिर ट्रेड</span><span>{TICK}हिंदी और पंजाबी</span></div>
    </div>
    <div class="panel gpanel">
      <span class="gsticker">🔥 खेलकर देखें!</span>
      <div class="ph"><b><i>🎈</i> Market Bubble Pop</b><span class="gfree">नया · फ्री</span></div>
      <div class="bg-target" id="bgTarget">सिर्फ़ ये फोड़ें: <b>CALL (CE)</b></div>
      <div class="bg-stats gtop">
        <div class="bg-stat"><small>स्कोर</small><span id="bgPts">0</span></div>
        <div class="bg-stat"><small>समय</small><span id="bgTime">60s</span></div>
        <div class="bg-stat"><small>बेस्ट</small><span id="bgBest">0</span></div>
        <button class="bg-mute" id="bgMute" type="button" aria-label="आवाज़ चालू या बंद">🔊</button>
      </div>
      <div class="bg-stage mini" id="bgStage">
        <div class="bg-over" id="bgStart">
          <div class="gdemo" aria-hidden="true"><b style="left:4%;--c:#2563eb;animation-delay:0s">NIFTY 50</b><b style="left:26%;--c:#16a34a;animation-delay:-3s">NIFTY 25800 CE</b><b style="left:50%;--c:#7c3aed;animation-delay:-6s">RELIANCE</b><b style="left:72%;--c:#dc2626;animation-delay:-1.5s">BANKNIFTY 56000 PE</b><b style="left:38%;--c:#ea580c;animation-delay:-4.5s">SENSEX</b><b style="left:84%;--c:#0891b2;animation-delay:-7.5s">TCS</b></div>
          <div class="bg-card">
            <h2>क्या आप <span>सही बबल</span> फोड़ पाएँगे?</h2>
            <p>ऊपर जो लिखा हो, सिर्फ़ वही फोड़ें: <b>INDEX</b>, <b>STOCKS</b>, <b>CE</b> या <b>PE</b>।</p>
            <button class="gplay" id="bgPlay" type="button">▶ अभी खेलें</button>
            <div class="gmeta"><span>⏱ 60 सेकंड</span><span class="p">सही +10</span><span class="m">गलत −5</span></div>
          </div>
        </div>
        <div class="bg-over" id="bgEnd" hidden><div class="bg-card">
          <h2>समय खत्म!</h2><div class="big" id="bgScore">0</div>
          <div class="bg-res"><div><small>सही</small><span id="bgEndOk">0</span></div><div><small>गलत</small><span id="bgEndBad">0</span></div><div><small>सटीकता</small><span id="bgEndAcc">0%</span></div></div>
          <p id="bgEndMsg" style="font-weight:800;color:var(--navy)"></p><p id="bgEndTip" style="font-size:13px"></p>
          <button class="btn primary" id="bgAgain" type="button" style="justify-content:center;cursor:pointer;width:100%;margin-top:6px">↻ फिर से खेलें</button>
        </div></div>
        <div class="bg-hud"><i id="bgBar"></i></div>
      </div>
      <div class="bg-bar low">
        <div class="bg-stat"><small>✅ सही</small><span id="bgOk">0</span></div>
        <div class="bg-stat"><small>❌ गलत</small><span id="bgBad">0</span></div>
        <div class="bg-stat"><small>🎯 सटीक</small><span id="bgAcc">–</span></div>
        <div class="bg-stat"><small>🔥 स्ट्रीक</small><span id="bgStreak">0</span></div>
      </div>
      <div class="note"><a href="game.html">⛶ फुल स्क्रीन में खेलें</a> · सिर्फ़ मज़े के लिए, ट्रेड का आइडिया नहीं</div>
    </div>
  </div>
</header>
{GAME_JS}

<section class="starthere">
  <div class="wrap">
    <div class="sh c"><div class="kicker">मार्केट में नए हैं?</div><h2>यहाँ से शुरू करें, एक-एक कदम</h2><p>इस पेज की हर चीज़ अभी ज़रूरी नहीं। बस ये तीन कदम क्रम से करें।</p></div>
    <div class="grid3">
      <a class="card sh-step first" href="learn.html"><div class="ico">1</div><h3>फ्री लेसन पढ़ें</h3><p>मार्केट कैसे चलता है, कैंडलस्टिक, ऑप्शन और रिस्क पर छोटे लेसन। फ्री, कोई साइन-अप नहीं।</p><span class="go-l">पहला लेसन शुरू करें →</span></a>
      <a class="card sh-step" href="tools.html"><div class="ico g">2</div><h3>फ्री टूल्स से अभ्यास करें</h3><p>Position size और risk : reward कैलकुलेटर से असली पैसा लगाने से पहले कागज़ पर ट्रेड प्लान करें।</p><span class="go-l">टूल्स खोलें →</span></a>
      <a class="card sh-step" href="courses.html"><div class="ico a">3</div><h3>बाद में और गहराई से</h3><p>जब बेसिक आसान लगने लगे, तो एक पूरे कोर्स के लिए वेटलिस्ट में नाम लिखवाएँ।</p><span class="go-l">कोर्स देखें →</span></a>
    </div>
  </div>
</section>

{SIPCALC_HI}

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">सीखने के लिए सब कुछ</div><h2>मार्केट सीखने के लिए जो चाहिए, सब एक जगह</h2><p>फ्री में शुरू करें, कदम-दर-कदम सीखें और साथ सीखने वालों के साथ आगे बढ़ें।</p></div>
    <div class="eco">
      <a href="courses.html"><div class="card"><div class="ico">{I["cap"]}</div><h3>कोर्स</h3><p>बेसिक से लेकर ऑप्शन और रिस्क मैनेजमेंट तक, क्रम से लेसन।</p><span class="go-l">स्किल सीखें →</span></div></a>
      <a href="tools.html"><div class="card"><div class="ico g">{I["tool"]}</div><h3>ट्रेडिंग टूल्स</h3><p>हर ट्रेड से पहले प्लान करने के लिए फ्री कैलकुलेटर और जर्नल।</p><span class="go-l">ट्रेड प्लान करें →</span></div></a>
      <a href="learn.html"><div class="card"><div class="ico a">{I["book"]}</div><h3>फ्री लर्निंग</h3><p>हर ट्रेडर को पता होनी चाहिए, ऐसी बातों पर छोटे और आसान लेसन।</p><span class="go-l">पढ़ना शुरू करें →</span></div></a>
      <a href="community.html"><div class="card"><div class="ico">{I["users"]}</div><h3>कम्युनिटी</h3><p>हिंदी और पंजाबी में रोज़ सीखने वाले वीडियो और पोस्ट।</p><span class="go-l">जुड़ें →</span></div></a>
    </div>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">कोर्स</div><h2>क्रम से, सही तरीके से सीखें</h2><p>अभी कोई कोर्स बिक्री पर नहीं है। पहला कोर्स (Options Trading Foundations) जल्द खुलेगा; तारीख़ अभी तय नहीं। फ्री वेटलिस्ट में नाम लिखवाएँ, तारीख़ और कीमत सबसे पहले आपको बताएँगे।</p></div>
    <p style="margin:0"><a class="btn primary" href="courses.html#waitlist">वेटलिस्ट में नाम लिखवाएँ</a> <a class="btn ghost" href="courses.html">सभी कोर्स देखें →</a></p>
  </div>
</section>

<section id="tools">
  <div class="wrap">
    <div class="sh"><div class="kicker">लोकप्रिय ट्रेडिंग टूल्स</div><h2>हर ट्रेड लेने से पहले उसका प्लान बनाएँ</h2><p>फ्री कैलकुलेटर, स्टॉक स्क्रीनर और एनालिसिस टूल्स, बिना साइन-अप। साथ में एक Premium जर्नल।</p></div>
    <div class="grid3">
      {card_hi("grow","g","पेपर ट्रेडिंग टर्मिनल","NSE के पुराने भाव पर वर्चुअल पैसे से शेयर और ऑप्शन की प्रैक्टिस करें: चार्ट, option chain, stop loss, target और margin।","paper-trading.html","प्रैक्टिस शुरू करें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("journal","g","ट्रेडिंग जर्नल","हर ट्रेड लिखें और देखें अपना P&amp;L, win rate, equity curve और वो गलतियाँ जो सबसे महँगी पड़ीं।","journal.html","प्लान देखें",'<span class="badge prem">PREMIUM · ₹49/महीना</span>')}
      {card_hi("target","","Position Size कैलकुलेटर","अपनी पूँजी और stop loss डालें और सही quantity जानें, ताकि एक ट्रेड में तय से ज़्यादा रिस्क न हो।",J+"#pos","कैलकुलेटर खोलें",'<span class="badge">फ्री</span>')}
      {card_hi("scale","a","Risk : Reward और Option P&amp;L","ट्रेड लेने से पहले ही देखें कि target और stop पर कितना मिल सकता है या जा सकता है।",J+"#rr","कैलकुलेटर खोलें",'<span class="badge">फ्री</span>')}
      {card_hi("search","g","स्टॉक स्क्रीनर","52-week high के पास, 20-दिन ब्रेकआउट, वॉल्यूम स्पाइक, RSI वाले NSE स्टॉक खोजें। End-of-day डेटा।",J+"#scr","स्क्रीनर खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("target","a","Pivot Points और CPR","कल के भाव से आज के support, resistance और Central Pivot Range, एक टैप में।",J+"#piv","टूल खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("chart","g","Put Call Ratio (PCR)","NIFTY और BANKNIFTY का PCR, ट्रेंड चार्ट, स्ट्राइक के हिसाब से OI और max pain। End-of-day डेटा।",J+"#pcr","PCR टूल खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("scale","g","IV और Greeks कैलकुलेटर","प्रीमियम से ऑप्शन का implied volatility निकालें, साथ में delta, theta, vega और IV बढ़ने-घटने का असर।","iv-calculator.html","कैलकुलेटर खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("rupee","","ब्रोकरेज और चार्ज","किसी भी ट्रेड पर ब्रोकरेज, STT, एक्सचेंज फ़ीस, GST, स्टांप ड्यूटी और सारे चार्ज के बाद असली मुनाफ़ा।","brokerage.html","कैलकुलेटर खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("chart","","डेली मार्केट रिकैप","आज NIFTY और BANKNIFTY कैसे बंद हुए, टॉप गेनर और लूज़र, मार्केट ब्रेड्थ और PCR। हर कार्यदिवस की शाम अपडेट।","market-recap.html","आज का रिकैप देखें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("book","g","शब्दकोश A–Z","OI, IV, theta, circuit, STT और 100 से ज़्यादा मार्केट शब्द आसान भाषा में।","glossary.html","शब्दकोश खोलें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("cal","a","छुट्टियाँ और एक्सपायरी कैलेंडर","क्या आज मार्केट खुला है? NSE की छुट्टियाँ और अगली NIFTY, SENSEX और मंथली एक्सपायरी।","holidays.html","कैलेंडर देखें",'<span class="badge">फ्री · नया</span>')}
      {card_hi("target","g","Market Bubble Pop","60 सेकंड का गेम: INDEX, STOCK, CE या PE वाले बबल फोड़ें और अपना बेस्ट स्कोर तोड़ें।","game.html","अभी खेलें",'<span class="badge">फ्री गेम</span>')}
    </div>
    <p style="margin:26px 0 0"><a class="btn ghost" href="tools.html">सभी टूल्स देखें →</a></p>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">फ्री लर्निंग</div><h2>नए लेसन</h2><p>कुछ ही मिनट में पढ़े जा सकने वाले छोटे लेसन।</p></div>
    <div class="grid3">
      {card_hi("cap","","Call और Put ऑप्शन, आसान भाषा में","ऑप्शन असल में क्या है, प्रीमियम कौन देता है और रिस्क कहाँ है।","learn.html#l-options","लेसन पढ़ें")}
      {card_hi("target","g","Position sizing: 1% नियम","Quantity कैसे तय करें, ताकि एक खराब ट्रेड आपका अकाउंट न बिगाड़े।","learn.html#l-sizing","लेसन पढ़ें")}
      {card_hi("chart","a","कैंडलस्टिक कैसे पढ़ें","Open, high, low और close, और कैंडल की body और wick क्या बताती है।","learn.html#l-candles","लेसन पढ़ें")}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">शुरुआत कैसे करें</div><h2>नए ट्रेडर्स के लिए आसान रास्ता</h2></div>
    <div class="steps">
      <div><h3>बेसिक सीखें</h3><p>फ्री लेसन और YouTube व Instagram के रोज़ के वीडियो से शुरुआत करें।</p></div>
      <div><h3>नींव मज़बूत करें</h3><p>कोर्स को एक-एक मॉड्यूल करके पूरा करें।</p></div>
      <div><h3>कागज़ पर अभ्यास</h3><p>पहले पेपर-ट्रेड करें और हर ट्रेड जर्नल में लिखें।</p></div>
      <div><h3>छोटे से शुरू करें</h3><p>कम पूँजी, तय रिस्क और अपने लिखे हुए नियमों के साथ लाइव जाएँ।</p></div>
    </div>
  </div>
</section>

<section id="community" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">हमारी कम्युनिटी से जुड़ें</div><h2>हर दिन हमारे साथ सीखें</h2><p>हिंदी और पंजाबी में फ्री कॉन्सेप्ट, चार्ट स्टडी और मार्केट की शिक्षा।</p></div>
    <div class="vids" data-videos></div>
    <div class="soc" data-social></div>
  </div>
</section>

<section id="about">
  <div class="wrap about">
    <div class="badge-wrap"><img class="badge-img" src="../img/guruji-badge.jpg" width="1536" height="1024" alt="Stock Market Guru Ji: Learn, Trade, Grow." loading="lazy" decoding="async"></div>
    <div>
      <div class="kicker">हमारे बारे में</div>
      <h2>ट्रेडिंग एक स्किल है। इसे साफ़ समझ, अनुशासन और भरोसे के साथ सीखें।</h2>
      <p>Stock Market Guru Ji एक शेयर मार्केट शिक्षा प्लेटफ़ॉर्म है, जो नए लोगों और ट्रेडर्स को फ़ाइनेंशियल मार्केट समझने में मदद करता है।</p>
      <p>हम ऑप्शन ट्रेडिंग, टेक्निकल एनालिसिस, चार्ट पढ़ना और रिस्क मैनेजमेंट जैसे मुश्किल विषयों को आसान और काम आने वाले लेसन में बदलते हैं।</p>
      <p>हमारा मकसद आपको ट्रेडिंग कॉल्स पर निर्भर बनाना नहीं है। मकसद है कि आप वो ज्ञान, अनुशासन और भरोसा बनाएँ जिससे अपने फ़ैसले खुद सोच-समझकर ले सकें।</p>
      <h3 class="ab-h">हम क्या मानते हैं</h3>
      <div class="vals">
        <div><b>साफ़ समझ</b><span>मार्केट की मुश्किल बातें आसान भाषा में।</span></div>
        <div><b>अनुशासन</b><span>अच्छी ट्रेडिंग आदतें, सही नियम और रिस्क मैनेजमेंट सबसे पहले।</span></div>
        <div><b>ईमानदारी</b><span>सच्ची शिक्षा, सही उम्मीदें और पक्के मुनाफ़े का कोई दावा नहीं।</span></div>
      </div>
      <div class="mission"><span>हमारा मिशन</span>शेयर मार्केट की शिक्षा को आसान, काम की और सबके लिए उपलब्ध बनाना, ताकि हर सीखने वाला मार्केट को बेहतर समझ सके।</div>
      <p class="motto">मार्केट सीखें। रिस्क का सम्मान करें। अनुशासन से ट्रेड करें।</p>
    </div>
  </div>
</section>

<section id="faq" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">FAQ</div><h2>अक्सर पूछे जाने वाले सवाल</h2></div>
    {faq_hi([
      ("क्या आप स्टॉक टिप्स या ट्रेडिंग कॉल देते हैं?", "नहीं। हमारे कोर्स, लेसन और टूल्स सिर्फ़ शिक्षा के लिए हैं। हम किसी भी शेयर को खरीदने या बेचने की सलाह नहीं देते।"),
      ("मैं बिल्कुल नया हूँ। क्या यह मेरे लिए है?", "हाँ। फ्री लेसन और टूल्स से शुरू करें, फिर जब तैयार हों तो कोर्स पर जाएँ।"),
      ("क्या टूल्स सच में फ्री हैं?", "हाँ। कोई फ़ीस नहीं, और कैलकुलेटर व स्क्रीनर में कोई साइन-अप नहीं। पेपर ट्रेडिंग भी फ्री है, पर एक बार आपका नाम और WhatsApp नंबर पूछती है। टूल्स में आप जो डालते हैं, वो सिर्फ़ आपके अपने डिवाइस पर रहता है। लॉगिन करने पर आपकी पेपर ट्रेडिंग आपके अकाउंट में भी सेव होती है, और हमारी टीम आपको सिखाने के लिए इसे देख सकती है।"),
      ("कोर्स कब शुरू होंगे?", "Options Trading Foundations सबसे पहले खुलेगा। तारीख़ अभी तय नहीं है। कोर्स पेज पर फ्री वेटलिस्ट में नाम लिखवाएँ; एनरोलमेंट खुलने से पहले हम तारीख़ और फ़ाइनल कीमत बताएँगे।"),
      ("लेसन किस भाषा में हैं?", "आसान हिंदी, साथ में ट्रेडिंग के अंग्रेज़ी शब्द। हम पंजाबी में भी कंटेंट शेयर करते हैं।"),
      ("क्या रिफंड मिल सकता है?", 'Trading Journal Premium (₹49, UPI से) नॉन-रिफंडेबल है। कोर्स खुलने के बाद, हमारी <a href="policies.html#refund" style="color:var(--blue)">Refund Policy</a> की शर्तों के अनुसार 7 दिन में रिफंड हो सकता है।'),
    ])}
  </div>
</section>

<section style="padding-bottom:40px">
  <div class="wrap"><div class="cta">
    <h2>सही तरीके से सीखना शुरू करें</h2>
    <p>नींव मज़बूत करें, अपनी पूँजी बचाएँ और प्लान के साथ ट्रेड करें।</p>
    <div class="ctas" style="justify-content:center"><a class="btn primary" href="learn.html">फ्री लेसन शुरू करें</a><a class="btn ghost" href="courses.html">कोर्स देखें</a></div>
  </div></div>
</section>'''
page("index.html", "Stock Market Guru Ji | शेयर मार्केट सीखें हिंदी में – Share market kaise sikhe",
     "शेयर मार्केट और ऑप्शन ट्रेडिंग आसान हिंदी में सीखें: फ्री लेसन, फ्री ट्रेडिंग टूल्स और कैलकुलेटर। Share market kya hai, option trading kaise kare. सिर्फ़ शिक्षा, निवेश सलाह नहीं।",
     home_hi, "Home", lang="hi")

# ---------------- TOOLS (hi) ----------------
def tool_hi(icon, cls, name, desc, link, steps, chip='<span class="chip free">फ्री</span>'):
    return tool(icon, cls, name, desc, hil(link) if link else link, steps, chip, hi=True)
tools_hi = phead("ट्रेडिंग टूल्स सेंटर", "हर ट्रेड प्लान करने के लिए फ्री टूल्स", "कैलकुलेटर, फ्री स्टॉक स्क्रीनर, pivot points, Fibonacci, expected move और ATR stop loss। फ़ोन पर चलते हैं, कोई साइन-अप नहीं।", "ट्रेडिंग टूल्स", hi=True) + f'''
<section>
  <div class="wrap">
    <div class="tgroup"><h2>प्रैक्टिस</h2><p>असली पैसा गँवाए बिना गलतियों से सीखें।</p>
      <div class="grid3">
        {tool_hi("grow","g","पेपर ट्रेडिंग टर्मिनल","NIFTY 50 शेयर और इंडेक्स ऑप्शन की प्रैक्टिस वर्चुअल पैसे से। मार्केट NSE के पुराने भाव (कम से कम 30 दिन पुराने) पर दिन-ब-दिन चलता है।","paper-trading.html",["शेयर चुनें, या option chain के लिए F&amp;O खोलें।","मात्रा डालें, stop loss और target लगाएँ और ऑर्डर दें।","अगला दिन या चलाएँ दबाएँ और अपना P&amp;L देखें।"])}
      </div></div>
    <div class="tgroup"><h2>कैलकुलेटर</h2><p>ट्रेड में घुसने से पहले अपना रिस्क जानें।</p>
      <div class="grid3">
        {tool_hi("target","","Position Size कैलकुलेटर","सही quantity जानें, ताकि एक ट्रेड में कभी तय से ज़्यादा रिस्क न हो।",J+"#pos",["अपनी पूँजी और कितने % रिस्क लेना है, डालें (जैसे 1%)।","Entry price और stop loss डालें।","इंडेक्स चुनें (NIFTY, BANKNIFTY, SENSEX...), lot size अपने आप भर जाएगा। स्टॉक के लिए Stock / other चुनें। टूल quantity, lots और stop लगने पर नुकसान दिखाएगा।"])}
        {tool_hi("scale","a","Risk : Reward कैलकुलेटर","ट्रेड से पहले संभावित नुकसान, फ़ायदा और risk : reward ratio देखें।",J+"#rr",["इंडेक्स और lots चुनें (शेयर के लिए Stock / other)।","Entry, stop loss और target डालें।","Ratio और रुपये में रिस्क व रिवॉर्ड देखें। कई ट्रेडर 1 : 1.5 से कम वाले ट्रेड नहीं लेते।"])}
        {tool_hi("chart","g","Option P&amp;L कैलकुलेटर","किसी exit प्रीमियम पर ऑप्शन पोज़िशन का मुनाफ़ा या नुकसान देखें।",J+"#opt",["इंडेक्स चुनें या lot size डालें।","Lots, खरीद प्रीमियम और exit प्रीमियम डालें।","पूरी पोज़िशन का P&amp;L देखें।"])}
        {tool_hi("scale","g","IV और Greeks कैलकुलेटर","प्रीमियम से किसी भी ऑप्शन का implied volatility (IV) निकालें, साथ में delta, gamma, theta, vega और IV बदलाव टेबल।","iv-calculator.html",["CALL या PUT और इंडेक्स चुनें (lot size अपने आप भरेगा)।","Spot, strike, प्रीमियम और एक्सपायरी तक के दिन डालें।","IV, प्रति lot Greeks और IV ±2 या ±5 बदलने पर प्रीमियम देखें।"],'<span class="chip free">फ्री · नया</span>')}
        {tool_hi("rupee","","ब्रोकरेज और चार्ज कैलकुलेटर","ट्रेड का हर चार्ज (ब्रोकरेज, STT, एक्सचेंज फ़ीस, GST, स्टांप ड्यूटी) और असली शुद्ध मुनाफ़ा देखें।","brokerage.html",["Intraday, delivery, futures या options चुनें।","खरीद भाव, बिक्री भाव और quantity (या lots) डालें।","हर चार्ज, कुल चार्ज, शुद्ध P&amp;L और ब्रेक-ईवन पॉइंट देखें।"],'<span class="chip free">फ्री · नया</span>')}
      </div>
    </div>
    <div class="tgroup"><h2>और टूल्स</h2><p>निवेश की प्लानिंग कर रहे हैं, या अपने ट्रेड का हिसाब देख रहे हैं?</p>
      <div class="grid3">
        {tool_hi("chart","","डेली मार्केट रिकैप","आज मार्केट कैसे बंद हुआ: NIFTY और BANKNIFTY, NIFTY 50 के टॉप गेनर और लूज़र, मार्केट ब्रेड्थ, 52-week high/low और PCR।","market-recap.html",["कार्यदिवस पर 7:30 PM IST के बाद पेज खोलें।","इंडेक्स का close और सबसे ज़्यादा चलने वाले स्टॉक देखें।","दिन समझने के लिए ब्रेड्थ और PCR देखें।"],'<span class="chip free">फ्री · नया</span>')}
        {tool_hi("book","g","शब्दकोश A–Z","शेयर मार्केट और ऑप्शन के 100 से ज़्यादा शब्द आसान हिंदी में, साथ में अंग्रेज़ी मतलब।","glossary.html",["सर्च बॉक्स में शब्द लिखें, या कोई अक्षर दबाएँ।","हिंदी और अंग्रेज़ी में मतलब पढ़ें।","किसी एक शब्द का लिंक दोस्त को भेजें।"],'<span class="chip free">फ्री · नया</span>')}
        {tool_hi("cal","a","मार्केट छुट्टियाँ और एक्सपायरी कैलेंडर","क्या आज मार्केट खुला है? NSE की आने वाली छुट्टियाँ और हर NIFTY, SENSEX और मंथली F&amp;O एक्सपायरी।","holidays.html",["देखें कि आज मार्केट खुला है या नहीं, और अगला ट्रेडिंग दिन।","अगली वीकली और मंथली एक्सपायरी देखें।","महीने-दर-महीने एक्सपायरी टेबल देखें।"],'<span class="chip free">फ्री · नया</span>')}
        {tool_hi("grow","g","SIP, Lump Sum और Step-up SIP","स्लाइडर, चार्ट और साल-दर-साल टेबल वाले तीन निवेश कैलकुलेटर।","sip.html",["SIP Calculator पेज खोलें।","SIP, Lump sum या Step-up SIP चुनें।","स्लाइडर खिसकाकर देखें कि पैसा कैसे बढ़ सकता है।"])}
        {tool_hi("journal","a","ट्रेडिंग जर्नल","हर ट्रेड लिखें और अपना P&amp;L, win rate, equity curve, कैलेंडर और गलतियों की रिपोर्ट देखें।","journal.html",["Trading Journal पेज पर प्लान देखें।","अपना access code लें।","फ़ोन पर जर्नल अनलॉक करें।"],'<span class="chip prem">Premium · ₹49/महीना</span>')}
        {tool_hi("target","g","Market Bubble Pop (गेम)","60 सेकंड का मज़ेदार गेम। सिर्फ़ INDEX, STOCK, CALL (CE) या PUT (PE) वाले बबल फोड़ें और बेस्ट स्कोर तोड़ें।","game.html",["गेम शुरू करें।","ऊपर का target देखें, जैसे CALL (CE)।","सिर्फ़ मिलते-जुलते बबल फोड़ें। सही +10, गलत −5।"],'<span class="chip free">फ्री गेम</span>')}
      </div>
    </div>
    <div class="tgroup"><h2>स्क्रीनर और एनालिसिस</h2><p>End-of-day डेटा और जाने-माने लेवल से मार्केट को समझें।</p>
      <div class="grid3">
        {tool_hi("search","g","स्टॉक स्क्रीनर","NSE स्टॉक छाँटें: 52-week high के पास, 20-दिन ब्रेकआउट, वॉल्यूम स्पाइक, RSI, 200 DMA और भी। End-of-day डेटा, हर कार्यदिवस की शाम अपडेट।",J+"#scr",["NIFTY 50, NIFTY 500 या सभी NSE स्टॉक चुनें।","तैयार स्कैन चुनें, जैसे 'Near 52-week high' या 'Volume 2x average'।","किसी स्टॉक पर टैप करके उसकी 52-week range, DMA, ATR और delivery % देखें।"])}
        {tool_hi("target","a","Pivot Points और CPR","कल के high, low और close से आज के support, resistance और Central Pivot Range। Classic, Fibonacci और Camarilla।",J+"#piv",["स्टॉक का नाम लिखें ताकि कल के भाव भर जाएँ, या खुद डालें।","तरीका चुनें।","R1–R3, S1–S3 और CPR देखें, साथ में CPR की चौड़ाई पर नोट।"])}
        {tool_hi("chart","","Fibonacci लेवल","किसी भी swing के retracement (23.6% से 78.6%) और extension लेवल।",J+"#fib",["Swing high और swing low डालें।","ऊपर की चाल या नीचे की चाल चुनें।","लेवल देखें; 50% और 61.8% सबसे ज़्यादा देखे जाते हैं।"])}
        {tool_hi("grow","g","Expected Move","Implied volatility (IV) से एक्सपायरी तक स्टॉक या इंडेक्स की संभावित रेंज।",J+"#em",["भाव, IV % और एक्सपायरी तक के दिन डालें।","लेवल गोल करने के लिए strike step डालें (NIFTY के लिए 50)।","1 SD (लगभग 68%) और 2 SD (लगभग 95%) की रेंज देखें।"])}
        {tool_hi("scale","a","ATR Stop Loss","Average True Range से volatility के हिसाब से stop loss और quantity।",J+"#atr",["स्टॉक का नाम लिखें ताकि भाव और ATR भर जाएँ, या खुद डालें।","ATR multiple (आमतौर पर 1.5) और अपना रिस्क % चुनें।","Stop loss, 1 : 2 target और quantity देखें।"])}
        {tool_hi("chart","g","Put Call Ratio (PCR)","NIFTY, BANKNIFTY, FINNIFTY और MIDCPNIFTY का PCR, ट्रेंड चार्ट, स्ट्राइक के हिसाब से OI और max pain। साथ में किसी भी option chain के लिए PCR कैलकुलेटर।",J+"#pcr",["इंडेक्स चुनें और उसका end-of-day PCR और उसका आम मतलब देखें।","PCR ट्रेंड और सबसे ज़्यादा put व call OI वाली स्ट्राइक देखें।","या कैलकुलेटर खोलकर कुल put OI और call OI खुद डालें।"])}
      </div>
    </div>
    <p style="color:var(--muted);font-size:14px;margin:0">ये टूल्स सिर्फ़ सीखने और प्लानिंग के लिए हैं। ये किसी ट्रेड की सलाह नहीं देते। कैलकुलेटर का नतीजा आपके डाले गए नंबरों पर निर्भर है। स्क्रीनर और PCR का डेटा NSE की सार्वजनिक daily files से end of day है, लाइव नहीं, और इसमें देरी या गलती हो सकती है। कुछ टूल्स (जैसे स्क्रीनर और जर्नल ऐप) अभी अंग्रेज़ी में हैं।</p>
  </div>
</section>'''
page("tools.html", "ट्रेडिंग टूल्स और कैलकुलेटर हिंदी में – Trading calculator, position size | Stock Market Guru Ji",
     "फ्री ट्रेडिंग टूल्स हिंदी में: position size, risk reward, option P&L, brokerage calculator, स्टॉक स्क्रीनर, pivot, PCR। कोई साइन-अप नहीं।",
     tools_hi, "Trading Tools", lang="hi")

# ---------------- HOLIDAYS (hi) ----------------
holidays_hi = phead("मार्केट कैलेंडर", "शेयर मार्केट छुट्टियाँ और F&amp;O एक्सपायरी कैलेंडर", "क्या आज मार्केट खुला है? NSE और BSE की आने वाली छुट्टियाँ और हर NIFTY, SENSEX और मंथली F&amp;O एक्सपायरी की तारीख़, एक ही जगह।", "छुट्टियाँ और एक्सपायरी", hi=True) + HOL_CSS + f"""
<section>
  <div class="wrap">
    <div class="card"><div class="mk-now"><i class="mk-dot" id="mkDot"></i><div><h2 id="mkHead">देख रहे हैं…</h2><p id="mkSub"></p></div></div></div>
    <div class="ex-cards" id="exCards"></div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">एक्सपायरी कैलेंडर</div><h2>F&amp;O एक्सपायरी की तारीख़ें, महीने-दर-महीने</h2>
      <p>NSE के कॉन्ट्रैक्ट <b>मंगलवार</b> को और BSE के <b>गुरुवार</b> को एक्सपायर होते हैं। अगर उस दिन छुट्टी हो, तो एक्सपायरी उससे पहले वाले ट्रेडिंग दिन पर खिसक जाती है (<span style="color:#b45309;font-weight:700">नारंगी</span> रंग में दिखाई गई)।</p></div>
    <div class="tblwrap"><table class="cal-tbl"><thead><tr><th>महीना</th><th>NIFTY वीकली (मंगल)</th><th>NSE मंथली (आख़िरी मंगल)<br><small style="font-weight:500">BANKNIFTY, FINNIFTY, MIDCPNIFTY, स्टॉक</small></th><th>SENSEX वीकली (गुरु)</th><th>BSE मंथली (आख़िरी गुरु)<br><small style="font-weight:500">BANKEX</small></th></tr></thead><tbody id="exTbl"></tbody></table></div>
    <div class="hol-note" id="calNote"></div>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">ट्रेडिंग छुट्टियाँ</div><h2>आने वाली मार्केट छुट्टियाँ</h2><p>हफ़्ते के वो दिन जब NSE और BSE में equity और F&amp;O बंद रहते हैं। शनिवार और रविवार हमेशा बंद।</p></div>
    <div class="tblwrap"><table class="cal-tbl"><thead><tr><th>तारीख़</th><th>दिन</th><th>छुट्टी</th></tr></thead><tbody id="holTbl"></tbody></table></div>
    <div style="margin-top:26px">{faq_hi([
      ("शेयर मार्केट का समय क्या है? (share market timing)", "Equity और F&amp;O में ट्रेडिंग सुबह 9:15 से दोपहर 3:30 बजे (IST) तक, सोमवार से शुक्रवार होती है। प्री-ओपन सेशन सुबह 9:00 से 9:15 बजे तक चलता है।"),
      ("अगर एक्सपायरी के दिन छुट्टी हो तो क्या होता है?", "कॉन्ट्रैक्ट उससे पहले वाले ट्रेडिंग दिन पर एक्सपायर होता है। जैसे, अगर मंगलवार को छुट्टी है, तो NIFTY उससे पहले वाले सोमवार को एक्सपायर होगा।"),
      ("किन इंडेक्स की वीकली एक्सपायरी होती है?", "सिर्फ़ NSE पर NIFTY 50 (हर मंगलवार) और BSE पर SENSEX (हर गुरुवार)। BANKNIFTY, FINNIFTY, MIDCPNIFTY, BANKEX और स्टॉक F&amp;O महीने में एक बार एक्सपायर होते हैं।"),
      ("मुहूर्त ट्रेडिंग क्या है?", "दिवाली (लक्ष्मी पूजन) पर एक घंटे का खास सेशन। एक्सचेंज इसका सही समय कुछ दिन पहले बताता है।"),
    ])}</div>
    <p style="color:var(--muted);font-size:13.5px;margin-top:18px">सिर्फ़ जानकारी के लिए। तारीख़ें एक्सचेंज के मौजूदा नियमों और छुट्टियों की लिस्ट पर आधारित हैं; एक्सचेंज इन्हें बदल सकते हैं। ट्रेड करने से पहले हमेशा NSE और BSE के आधिकारिक सर्कुलर से पक्का करें।</p>
  </div>
</section>
""" + _one_script(holidays_body)
page("holidays.html", "शेयर मार्केट छुट्टियाँ और एक्सपायरी कैलेंडर – Share market holiday, aaj market khula hai? | Stock Market Guru Ji",
     "क्या आज शेयर मार्केट खुला है? NSE और BSE की छुट्टियाँ (share market holiday list) और हर NIFTY वीकली, SENSEX वीकली और मंथली F&O एक्सपायरी की तारीख़।",
     holidays_hi, "Trading Tools", lang="hi")

# ---------------- BROKERAGE (hi) ----------------
brokerage_hi = phead("ब्रोकरेज कैलकुलेटर", "ब्रोकरेज और चार्ज कैलकुलेटर", "ट्रेड पर लगने वाला हर चार्ज देखें: ब्रोकरेज, STT, एक्सचेंज फ़ीस, GST और स्टांप ड्यूटी, और सारे खर्च के बाद असल में आपके पास क्या बचता है।", "ब्रोकरेज कैलकुलेटर", hi=True) + BRK_CSS + f"""
<section>
  <div class="wrap bk">
    <div class="card">
      <div class="bk-seg" id="bkSeg" role="tablist"><button data-s="intra" class="on">Intraday</button><button data-s="deliv">Delivery</button><button data-s="fut">Futures</button><button data-s="opt">Options</button></div>
      <div class="bk-row" id="bkLotRow" hidden>
        <div><label for="bkIdx">इंडेक्स / lot size</label><select id="bkIdx"><option value="65">NIFTY · 65</option><option value="30">BANKNIFTY · 30</option><option value="60">FINNIFTY · 60</option><option value="120">MIDCPNIFTY · 120</option><option value="20">SENSEX · 20</option><option value="30">BANKEX · 30</option><option value="0">Stock / अन्य</option></select></div>
        <div><label for="bkLots">Lots</label><input id="bkLots" inputmode="numeric" value="1"></div>
      </div>
      <div class="bk-row">
        <div><label for="bkBuy" id="bkBuyL">खरीद भाव ₹</label><input id="bkBuy" inputmode="decimal" value="1000"></div>
        <div><label for="bkSell" id="bkSellL">बिक्री भाव ₹</label><input id="bkSell" inputmode="decimal" value="1010"></div>
      </div>
      <div class="bk-row">
        <div><label for="bkQty">Quantity</label><input id="bkQty" inputmode="numeric" value="100"></div>
        <div><label for="bkBm">आपकी ब्रोकरेज</label><select id="bkBm"><option value="flat">हर ऑर्डर पर तय ₹</option><option value="pct">वैल्यू का % (अधिकतम सीमा के साथ)</option><option value="zero">ज़ीरो ब्रोकरेज</option></select></div>
      </div>
      <div class="bk-row" id="bkBrow">
        <div id="bkFlatBox"><label for="bkFlat">₹ हर ऑर्डर</label><input id="bkFlat" inputmode="decimal" value="20"></div>
        <div id="bkPctBox" hidden><label for="bkPct">ऑर्डर वैल्यू का %</label><input id="bkPct" inputmode="decimal" value="0.03"></div>
        <div id="bkCapBox" hidden><label for="bkCap">हर ऑर्डर पर अधिकतम ₹</label><input id="bkCap" inputmode="decimal" value="20"></div>
      </div>
      <div id="bkDpBox" hidden><label for="bkDp">बेचने पर DP चार्ज ₹ (हर स्टॉक, हर दिन)</label><input id="bkDp" inputmode="decimal" value="0">
        <p class="bk-hint" style="margin-top:6px">जब आप Demat से शेयर बेचते हैं, तो ब्रोकर और डिपॉज़िटरी यह लेते हैं। अक्सर ₹13 से ₹20 + GST। अपने ब्रोकर की चार्ज लिस्ट देखें।</p></div>
      <p class="bk-hint" id="bkSegHint"></p>
    </div>
    <div class="card" aria-live="polite">
      <div class="bk-net" id="bkNet"><small>सारे चार्ज के बाद शुद्ध मुनाफ़ा</small><b>₹0</b><span></span></div>
      <table class="bk-tbl"><tbody id="bkTbl"></tbody></table>
      <div class="bk-be" id="bkBe"></div>
    </div>
  </div>
  <div class="wrap" style="max-width:860px;margin-top:30px">
    {faq_hi([
      ("कौन-कौन से चार्ज जोड़े गए हैं? (brokerage kaise calculate kare)", "ब्रोकरेज (आपके ब्रोकर का रेट), Securities Transaction Tax (STT), एक्सचेंज ट्रांज़ैक्शन चार्ज (NSE रेट, investor protection fund चार्ज सहित), SEBI टर्नओवर फ़ीस (₹10 प्रति करोड़), खरीद पर स्टांप ड्यूटी, ब्रोकरेज + एक्सचेंज + SEBI चार्ज पर 18% GST, और delivery में बेचने पर DP चार्ज (अगर आप डालें)।"),
      ("यह कैलकुलेटर कौन-से रेट इस्तेमाल करता है?", "STT: intraday बिक्री पर 0.025%; delivery खरीद और बिक्री पर 0.1%; futures बिक्री पर 0.05%; options बिक्री प्रीमियम पर 0.15% (futures और options के रेट 1 अप्रैल 2026 से)। NSE एक्सचेंज चार्ज: equity 0.00307%, futures 0.00183%, options प्रीमियम का 0.03553%। खरीद पर स्टांप ड्यूटी: delivery 0.015%, intraday 0.003%, futures 0.002%, options 0.003%। रेट दिसंबर 2026 के अनुसार।"),
      ("मेरे contract note में थोड़ा फ़र्क क्यों है?", "ब्रोकर कुछ चार्ज राउंड करते हैं, कुछ अपनी छोटी फ़ीस जोड़ते हैं, और BSE (SENSEX, BANKEX) के एक्सचेंज चार्ज NSE से थोड़े अलग होते हैं। आपके ब्रोकर का contract note ही अंतिम माना जाता है।"),
      ("'ब्रेक-ईवन पॉइंट' का क्या मतलब है?", "सारे चार्ज निकालने के लिए भाव को आपके पक्ष में कितना चलना ज़रूरी है। इससे कम चाल पर, जीता हुआ ट्रेड भी नुकसान दे सकता है।"),
    ])}
    <p style="color:var(--muted);font-size:13.5px;margin-top:18px">सिर्फ़ सीखने और प्लानिंग के लिए। चार्ज प्रकाशित रेट पर आधारित अनुमान हैं, जो बदल सकते हैं। निवेश की सलाह नहीं।</p>
  </div>
</section>
""" + _one_script(brokerage_body)
page("brokerage.html", "ब्रोकरेज कैलकुलेटर हिंदी में – Brokerage kaise calculate kare, STT, GST सभी चार्ज | Stock Market Guru Ji",
     "फ्री ब्रोकरेज कैलकुलेटर: intraday, delivery, futures और options पर ब्रोकरेज, STT, एक्सचेंज चार्ज, GST, स्टांप ड्यूटी, शुद्ध मुनाफ़ा और ब्रेक-ईवन। 2026 के STT रेट।",
     brokerage_hi, "Trading Tools", lang="hi")
