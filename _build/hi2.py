# Hindi pages, part 2: courses, SIP, journal, learn, community, contact, game, policies.
# Run from build_site.py (after hi.py) with exec(), so the helpers defined there are available.

def hfaq(q, a): return f"<details><summary>{q}</summary><p>{a}</p></details>"

# ---------------- COURSES (hi) ----------------
courses_hi = phead("कोर्स", "ऐसे कोर्स जो असली स्किल बनाएँ", "आसान हिंदी में कदम-दर-कदम कोर्स, पहले ट्रेड से लेकर ऑप्शन और रिस्क मैनेजमेंट तक। सिर्फ़ शिक्षा के लिए।", "कोर्स", hi=True) + f'''
<section style="padding-bottom:0">
  <div class="wrap">
    <div class="card launchbox">
      <div class="kicker">लॉन्च की स्थिति</div>
      <h2>अभी कोई कोर्स बिक्री पर नहीं है</h2>
      <p><b>Options Trading Foundations</b> सबसे पहले खुलेगा। इसकी लॉन्च तारीख़ <b>अभी तय नहीं</b> है; वेटलिस्ट वालों को सबसे पहले पता चलेगा। बाकी तीन कोर्स इसके बाद आएँगे।</p>
      <ol class="lsteps">
        <li><b>वेटलिस्ट में जुड़ें।</b> नीचे किसी कोर्स पर <b>वेटलिस्ट में जुड़ें</b> दबाएँ और छोटा-सा फ़ॉर्म भरें। यह फ्री है।</li>
        <li><b>हम आपसे संपर्क करेंगे</b> और एनरोलमेंट खुलने से पहले लॉन्च तारीख़, फ़ाइनल कीमत और कोर्स में क्या-क्या है, यह बताएँगे।</li>
        <li><b>फ़ैसला तब आप करें।</b> हम अभी कोई पेमेंट नहीं लेते, और वेटलिस्ट में जुड़ने से खरीदना ज़रूरी नहीं होता।</li>
      </ol>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="courses" data-courses="full"></div>
  </div>
</section>
<section class="soft" id="waitlist" style="scroll-margin-top:80px">
  <div class="wrap" style="max-width:620px">
    <form class="form card" id="wlForm" data-inbox data-topic="Course waitlist" data-ok="✓ आप वेटलिस्ट में जुड़ गए हैं। एनरोलमेंट खुलने से पहले हम आपको लॉन्च तारीख़ और कीमत बताएँगे।">
      <div class="kicker">फ्री वेटलिस्ट</div><h3 style="margin:0;color:var(--navy)">कोर्स की वेटलिस्ट में जुड़ें</h3>
      <p style="margin:0;color:var(--muted);font-size:14px">बताइए आपको कौन-सा कोर्स चाहिए। एनरोलमेंट खुलने से पहले हम लॉन्च तारीख़ और कीमत के साथ आपसे संपर्क करेंगे। अभी कोई पेमेंट नहीं।</p>
      <label>कोर्स<select name="course"></select></label>
      <label>आपका नाम<input name="name" required autocomplete="name"></label>
      <label>WhatsApp नंबर<input name="phone" type="tel" inputmode="tel" autocomplete="tel" pattern="[+0-9 ()-]{{10,16}}" placeholder="ईमेल दें तो यह ज़रूरी नहीं"></label>
      <label>ईमेल<input name="email" type="email" autocomplete="email" placeholder="WhatsApp नंबर दें तो यह ज़रूरी नहीं"></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn go" type="submit" style="justify-content:center;cursor:pointer">वेटलिस्ट में जुड़ें</button>
      <p class="cf-status" role="status"></p>
      <small>ये जानकारी हम सिर्फ़ इस कोर्स के लॉन्च के बारे में बताने के लिए इस्तेमाल करेंगे (<a href="policies.html#privacy">प्राइवेसी पॉलिसी</a>)। जुड़ना फ्री है और इससे खरीदना ज़रूरी नहीं होता।</small>
    </form>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">हर कोर्स में मिलेगा</div><h2>सीखने के लिए बना, टिप्स के लिए नहीं</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">{I["cap"]}</div><h3>वीडियो लेसन</h3><p>रिकॉर्ड किए हुए, लेसन-वार चैप्टर, जिन्हें आप अपनी रफ़्तार से देख सकें।</p></div>
      <div class="card"><div class="ico g">{I["book"]}</div><h3>नोट्स और रिसोर्स</h3><p>मुख्य बातें दोहराने के लिए PDF नोट्स और चीट शीट।</p></div>
      <div class="card"><div class="ico a">{I["target"]}</div><h3>अभ्यास और क्विज़</h3><p>हर मॉड्यूल के बाद छोटे क्विज़ और पेपर-ट्रेडिंग अभ्यास।</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap faq">
    <div class="sh c"><div class="kicker">सवाल</div><h2>हमारे कोर्स के बारे में</h2></div>
    {hfaq("कोर्स कब खुलेंगे?", "Options Trading Foundations सबसे पहले खुलेगा। इसकी तारीख़ अभी तय नहीं है, इसलिए हम कोई तारीख़ नहीं दिखाते। वेटलिस्ट में जुड़ें; एनरोलमेंट खुलने से पहले हम तारीख़ और फ़ाइनल कीमत बताएँगे। बाकी कोर्स इसके बाद आएँगे।")}
    {hfaq("क्या मुझे अभी कुछ पेमेंट करना है?", "नहीं। वेटलिस्ट में जुड़ना फ्री है और कोर्स खुलने तक हम कोई पेमेंट नहीं लेते।")}
    {hfaq("क्या पहले से कोई अनुभव चाहिए?", "नहीं। Stock Market for Beginners बिल्कुल शुरुआत से है। ऑप्शन कोर्स भी आगे बढ़ने से पहले बेसिक समझाता है।")}
    {hfaq("क्या आप बताएँगे कि कौन-सा शेयर खरीदें?", "नहीं। हम कॉन्सेप्ट, रिस्क मैनेजमेंट और अपना प्लान बनाना सिखाते हैं। हम खरीदने या बेचने की सलाह नहीं देते।")}
  </div>
</section>'''
page("courses.html", "शेयर मार्केट कोर्स हिंदी में – Option trading course in Hindi | Stock Market Guru Ji",
     "आसान हिंदी में शेयर मार्केट, ऑप्शन ट्रेडिंग, टेक्निकल एनालिसिस और रिस्क मैनेजमेंट कोर्स। फ्री वेटलिस्ट। सिर्फ़ शिक्षा के लिए।", courses_hi, "Courses", lang="hi")

# ---------------- SIP (hi) ----------------
sip_hi = phead("SIP कैलकुलेटर", "SIP, Lump Sum और Step-up SIP कैलकुलेटर", "देखें कि मासिक SIP, एक बार का निवेश या हर साल बढ़ने वाली SIP समय के साथ कितनी बढ़ सकती है। फ्री, कोई साइन-अप नहीं।", "SIP कैलकुलेटर", hi=True) + SIPCALC_HI + f"""
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">तीन कैलकुलेटर</div><h2>मुझे कौन-सा इस्तेमाल करना चाहिए?</h2></div>
    <div class="grid3">
      {card("grow","","SIP","आप हर महीने एक जैसी रकम लगाते हैं, जैसे ₹5,000। मासिक कमाई से निवेश की आदत बनाने के लिए अच्छा।",J+"#sip","पूरा SIP कैलकुलेटर")}
      {card("grow","a","Lump sum (एकमुश्त)","आप एक बार में एक रकम लगाते हैं, जैसे ₹1,00,000, और उसे बढ़ने देते हैं। यह भी दिखाता है कि पैसा कितने साल में दोगुना होगा।",J+"#lump","पूरा lump sum कैलकुलेटर")}
      {card("grow","g","Step-up SIP","आपकी SIP हर साल बढ़ती है, जैसे सैलरी बढ़ने पर 10%। आमतौर पर यह तय SIP से काफ़ी ज़्यादा बनाती है।",J+"#step","पूरा step-up कैलकुलेटर")}
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">काम की बातें</div><h2>इन कैलकुलेटर के बारे में सवाल (SIP kaise calculate kare)</h2></div>
    <div class="faq">
      {hfaq("वैल्यू कैसे निकाली जाती है?", "हर मासिक SIP महीने की शुरुआत में जुड़ती है और उस मासिक दर से बढ़ती है जो आपके सालाना रिटर्न के बराबर है। जैसे, 12% सालाना लगभग 0.95% मासिक है। कुछ कैलकुलेटर सीधे 12 से भाग देते हैं (1% मासिक), इसलिए वो थोड़े ज़्यादा नंबर दिखाते हैं।")}
      {hfaq("क्या रिटर्न की गारंटी है?", "नहीं। आप जो रिटर्न डालते हैं, वो सिर्फ़ एक अनुमान है। मार्केट का असली रिटर्न हर साल बदलता है और नेगेटिव भी हो सकता है। नतीजे को compounding समझने के लिए इस्तेमाल करें, वादे की तरह नहीं। यह निवेश की सलाह नहीं है।")}
      {hfaq("मुझे कितना रिटर्न डालना चाहिए?", "यह इस पर निर्भर है कि आप कहाँ निवेश करते हैं। कम नंबर डालकर भी देखना और तुलना करना ज़्यादा सुरक्षित है। हमारे ऐप का पूरा कैलकुलेटर आधे रिटर्न पर नतीजा भी दिखाता है।")}
      {hfaq("क्या टैक्स और चार्ज जोड़े गए हैं?", "नहीं। फ़ंड के खर्च, ब्रोकरेज और टैक्स शामिल नहीं हैं, इसलिए असल में मिलने वाली रकम कम होगी।")}
    </div>
  </div>
</section>"""
page("sip.html", "SIP कैलकुलेटर हिंदी में – SIP calculator, Lump sum, Step-up SIP | Stock Market Guru Ji",
     "फ्री SIP, lump sum और step-up SIP कैलकुलेटर हिंदी में: स्लाइडर, चार्ट और साल-दर-साल बढ़त। सिर्फ़ उदाहरण, निवेश सलाह नहीं।", sip_hi, "SIP Calculator", lang="hi")

# ---------------- JOURNAL (hi) ----------------
journal_hi = phead("ट्रेडिंग जर्नल · Premium", "आपका ट्रेडिंग जर्नल, आपके फ़ोन पर", "हर ट्रेड लिखें और अपने ही नंबरों से सीखें: P&amp;L, win rate, equity curve, कैलेंडर और वो गलतियाँ जो सबसे महँगी पड़ीं।", "ट्रेडिंग जर्नल", hi=True) + f"""
<section>
  <div class="wrap">
    <div class="two" style="align-items:center">
      <div>
        <div class="kicker">आपको क्या मिलेगा</div><h2>जानिए असल में क्या काम कर रहा है</h2>
        <ul class="ticks">
          <li>{TICK}<span>सेकंडों में ट्रेड जोड़ें: symbol, quantity, entry, exit, stop loss और charges</span></li>
          <li>{TICK}<span>अपना setup और mindset टैग करें, और नोट्स लिखें</span></li>
          <li>{TICK}<span>रिपोर्ट: net P&amp;L, win rate, profit factor, average R और equity curve</span></li>
          <li>{TICK}<span>मासिक P&amp;L कैलेंडर, और setup व mindset के हिसाब से P&amp;L</span></li>
          <li>{TICK}<span>बिना इंटरनेट चलता है और ऐप की तरह इंस्टॉल होता है</span></li>
          <li>{TICK}<span>आपके ट्रेड आपके अपने अकाउंट में सेव होते हैं, जो आपके Google ईमेल से जुड़ा है। उसी ईमेल से फ़ोन या कंप्यूटर पर लॉगिन करें और वे वहाँ खुल जाएँगे</span></li>
          <li>{TICK}<span>PIN लॉक (अगर चाहें), ताकि कोई और आपका जर्नल न खोल सके</span></li>
          <li>{TICK}<span>अपने ट्रेड Excel फ़ाइल में डाउनलोड करें, P&amp;L और टोटल के साथ, या CSV बैकअप लें</span></li>
        </ul>
      </div>
      <div class="card price-card">
        <div class="kicker">Premium</div>
        <div class="price"><b>₹49</b> <span>/ महीना</span></div>
        <p>सारी रिपोर्ट के साथ पूरा ट्रेडिंग जर्नल। कैलकुलेटर सबके लिए फ्री रहेंगे।</p>
        <a class="btn go" href="#pay">एक्सेस लें · ₹49/महीना</a>
        <p class="member-link">पहले से मेंबर हैं? <a href="{J}#add">जर्नल खोलें →</a></p>
      </div>
    </div>
  </div>
</section>
<section class="soft" id="your-data">
  <div class="wrap">
    <div class="sh"><div class="kicker">आपका डेटा</div><h2>आपके ट्रेड, आपके सभी डिवाइस पर</h2>
      <p>आपके ट्रेड आपके अपने अकाउंट में सेव होते हैं, जो आपके Google ईमेल से जुड़ा है। उसी ईमेल से फ़ोन या कंप्यूटर पर लॉगिन करें (2 डिवाइस तक) और वही जर्नल वहाँ खुल जाएगा। किसी दूसरे सदस्य के लॉगिन से यह नहीं खुलता। आप इसे कभी भी बंद कर सकते हैं और ट्रेड सिर्फ़ एक डिवाइस पर रख सकते हैं।</p></div>
    <div class="grid3">
      <div class="card"><div class="ico">🔒</div><h3>प्राइवेट</h3><p>हम आपके ट्रेड सिर्फ़ इसलिए रखते हैं कि वे आपके डिवाइस पर खुलें। हम इन्हें न बेचते हैं, न शेयर करते हैं, और जब तक आप मदद न माँगें, इन्हें खोलकर नहीं देखते।</p></div>
      <div class="card"><div class="ico g">📶</div><h3>बिना इंटरनेट भी</h3><p>कमज़ोर नेटवर्क या बिना इंटरनेट के भी ट्रेड जोड़ें और देखें।</p></div>
      <div class="card"><div class="ico a">⚡</div><h3>तेज़ और आसान</h3><p>कोई पासवर्ड याद नहीं रखना। चाहें तो PIN लॉक लगाएँ।</p></div>
    </div>
    <div class="backup-box">
      <h3>⚠️ अपने ट्रेड का बैकअप रखें</h3>
      <p>सिर्फ़ access code से चलाने पर, या अकाउंट में सेव करना बंद करने पर, आपके ट्रेड सिर्फ़ आपके फ़ोन में रहते हैं। ये खो सकते हैं अगर आप:</p>
      <ul>
        <li>ब्राउज़र का डेटा या "site data" साफ़ कर दें</li>
        <li>ऐप या ब्राउज़र अनइंस्टॉल कर दें</li>
        <li>फ़ोन बदल लें</li>
        <li>जर्नल किसी दूसरे ब्राउज़र में खोलें (वहाँ यह खाली दिखेगा)</li>
      </ul>
      <p><b>आसान उपाय:</b> जर्नल में हफ़्ते में एक बार <b>Download backup (CSV)</b> दबाएँ। फ़ाइल आपके फ़ोन में सेव होती है; चाहें तो उसकी कॉपी Google Drive या WhatsApp पर भी रख लें।</p>
      <p><b>नया फ़ोन?</b> पुराने फ़ोन पर बैकअप डाउनलोड करें, हमसे अपना कोड नए फ़ोन पर शिफ़्ट करवाएँ, फिर नए फ़ोन पर <b>Restore backup</b> दबाएँ। आपके सारे ट्रेड वापस आ जाएँगे। अगर आप Google से लॉगिन करते हैं और ट्रेड आपके अकाउंट में सेव हैं, तो नए फ़ोन पर बस लॉगिन करें।</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">यह कैसे काम करता है</div><h2>तीन आसान कदम</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">1</div><h3>₹49 पे करें</h3><p>नीचे दिया हमारा UPI QR GPay, PhonePe, Paytm या किसी भी UPI ऐप से स्कैन करें।</p></div>
      <div class="card"><div class="ico g">2</div><h3>फ़ॉर्म भेजें</h3><p>अपना नाम, WhatsApp नंबर और UPI ऐप से 12 अंकों का UTR (ट्रांज़ैक्शन) नंबर भरें।</p></div>
      <div class="card"><div class="ico a">3</div><h3>अनलॉक करें</h3><p>हम पेमेंट चेक करके WhatsApp पर आपका access code भेजते हैं, आमतौर पर 24 घंटे में। उसे जर्नल में डालें और शुरू करें।</p></div>
    </div>
  </div>

  <div class="wrap" data-smg-login hidden><div class="smgpay"><p><b>नया: कोड की ज़रूरत नहीं।</b> Google से लॉगिन करें, पेमेंट करें और अपने अकाउंट में UTR डालें। पेमेंट की जाँच के बाद Premium अपने आप खुल जाता है।</p><a class="btn primary" href="account.html">लॉगिन करके Premium लें</a></div></div>
  <div class="wrap paygrid" id="pay">
    <div class="card qrcard">
      <div class="kicker">कदम 1 · ₹49 पे करें</div>
      <img src="../img/upi-qr.jpg" width="537" height="546" alt="Stock Market Guru Ji को पेमेंट के लिए UPI QR कोड">
      <div class="apps" aria-label="किसी भी UPI ऐप से पे करें"><img src="../img/pay/gpay.svg" alt="Google Pay"><img src="../img/pay/phonepe.svg" alt="PhonePe"><img src="../img/pay/paytm.svg" alt="Paytm"><img src="../img/pay/upi.svg" alt="UPI"></div><div class="apps-sub">और कोई भी दूसरा UPI ऐप</div>
      <a class="btn ghost" href="../img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">QR डाउनलोड करें</a>
    </div>
    <div class="payhow">
      <h3>पेमेंट कैसे करें</h3>
      <ol>
        <li><b>कंप्यूटर पर:</b> यह QR अपने फ़ोन के UPI ऐप से स्कैन करें।</li>
        <li><b>फ़ोन पर:</b> <b>QR डाउनलोड करें</b> दबाएँ, UPI ऐप खोलें, <b>Scan</b> दबाएँ और गैलरी से QR चुनें।</li>
        <li>अपने प्लान की रकम डालें (एक महीने के लिए ₹49) और पे करें।</li>
        <li>पे करने से पहले देख लें कि UPI ऐप में हमारा ही नाम दिख रहा है।</li>
        <li>पेमेंट डिटेल से <b>12 अंकों का UTR / ट्रांज़ैक्शन नंबर</b> कॉपी करें, फिर नीचे फ़ॉर्म भरें।</li>
      </ol>
      <p class="paynote">सिर्फ़ इसी QR से पे करें। हम कभी आपका UPI PIN, OTP या कार्ड की जानकारी नहीं माँगेंगे।</p>
    </div>
  </div>
  <div class="wrap" style="max-width:820px;margin-top:40px">
    <div class="card beforepay" id="before-you-pay">
      <div class="kicker">पे करने से पहले पढ़ें</div>
      <h3>आपको क्या मिलेगा, और हमें क्या चाहिए</h3>
      <dl>
        <div><dt>कीमत</dt><dd>1 महीने के लिए ₹49 (3 / 6 / 12 महीने के लिए ₹147 / ₹294 / ₹588), ऊपर दिए हमारे QR पर UPI से। कोई कार्ड पेमेंट या पेमेंट गेटवे नहीं है।</dd></div>
        <div><dt>एक्सेस कब मिलेगा</dt><dd>हम आपका UTR अपने बैंक स्टेटमेंट से मिलाते हैं और WhatsApp पर access code भेजते हैं, आमतौर पर 24 घंटे में (सोमवार से शनिवार, सुबह 10 से शाम 6 बजे IST)।</dd></div>
        <div><dt>एक फ़ोन</dt><dd>हर कोड एक फ़ोन पर चलता है। फ़ोन बदल रहे हैं? हमसे संपर्क करें, हम कोड शिफ़्ट कर देंगे।</dd></div>
        <div><dt>रिफंड</dt><dd><b>नॉन-रिफंडेबल।</b> कुछ भी अपने आप रिन्यू नहीं होता, इसलिए कैंसिल करने को कुछ नहीं है। अगर हमारी तरफ़ की किसी दिक्कत से कोड न चले, तो हम ठीक करेंगे।</dd></div>
        <div><dt>हम क्या जानकारी लेते हैं</dt><dd>आपका नाम, WhatsApp नंबर और UTR (ईमेल अपनी मर्ज़ी से)। इन्हें सिर्फ़ पेमेंट चेक करने, कोड भेजने और मदद के लिए इस्तेमाल करते हैं। हम कभी UPI PIN, OTP या बैंक डिटेल नहीं माँगते।</dd></div>
        <div><dt>सहायता</dt><dd><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a> पर ईमेल करें या <a href="contact.html">संपर्क फ़ॉर्म</a> भरें। हम 48 घंटे में जवाब देते हैं।</dd></div>
      </dl>
      <p class="bp-links"><a href="policies.html#refund">रिफंड पॉलिसी</a> · <a href="policies.html#privacy">प्राइवेसी पॉलिसी</a></p>
    </div>
  </div>
  <div class="wrap" id="get" style="max-width:620px;margin-top:28px;scroll-margin-top:90px">
    <form class="form card" id="accessForm" data-inbox data-wa data-topic="Trading Journal access (₹49/month)">
      <div class="kicker">कदम 2 · फ़ॉर्म भेजें</div><h3 style="margin:0;color:var(--navy)">अपना access code माँगें</h3>
      <label>आपका नाम<input name="name" required autocomplete="name"></label>
      <label>WhatsApp नंबर<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="[+0-9 ()-]{{10,16}}" placeholder="इसी नंबर पर WhatsApp पर कोड भेजेंगे"></label>
      <label>आपका ईमेल (अपनी मर्ज़ी से)<input name="email" type="email" autocomplete="email"></label>
      <label>UTR / ट्रांज़ैक्शन नंबर<input name="utr" inputmode="numeric" maxlength="22" placeholder="UPI ऐप से 12 अंकों का नंबर"></label>
      <label>प्लान<select name="plan"><option value="1 month · ₹49">1 महीना · ₹49</option><option value="3 months · ₹147">3 महीने · ₹147</option><option value="6 months · ₹294">6 महीने · ₹294</option><option value="12 months · ₹588">12 महीने · ₹588</option></select></label>
      <label>कुछ और? (अपनी मर्ज़ी से)<textarea name="message" rows="3" placeholder="जैसे: मेरा कोड रिन्यू करना है"></textarea></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn go" type="submit" style="justify-content:center;cursor:pointer">रिक्वेस्ट भेजें</button>
      <p class="cf-status" role="status"></p>
      <small>यह फ़ॉर्म भेजकर आप मानते हैं कि पेमेंट नॉन-रिफंडेबल है (<a href="policies.html#refund">रिफंड पॉलिसी</a>) और हम ये जानकारी सिर्फ़ आपका कोड भेजने के लिए इस्तेमाल करेंगे (<a href="policies.html#privacy">प्राइवेसी पॉलिसी</a>)। अभी पे नहीं किया? फिर भी फ़ॉर्म भेज सकते हैं, हम मदद करेंगे।</small>
    </form>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">सवाल</div><h2>सब्सक्राइब करने से पहले</h2></div>
    <div class="faq">
      {hfaq("मेरे ट्रेड कहाँ सेव होते हैं?", "आपके अपने डिवाइस पर और, Google से लॉगिन करने पर, हमारे सर्वर पर आपके अकाउंट में भी, ताकि वे आपके दूसरे डिवाइस पर खुलें। Backup &amp; settings में आप अकाउंट में सेव करना बंद कर सकते हैं; तब हमारे सर्वर की कॉपी डिलीट हो जाती है। सिर्फ़ access code से चलाने पर ट्रेड उसी एक फ़ोन में रहते हैं, इसलिए फ़ोन बदलने से पहले बैकअप (CSV) डाउनलोड कर लें।")}
      {hfaq("एक महीने बाद क्या होगा?", "रिन्यू करने तक जर्नल फिर से लॉक हो जाता है। आपके ट्रेड डिलीट नहीं होते: वो आपके फ़ोन में ही रहते हैं और आप उनका बैकअप डाउनलोड कर सकते हैं। रिन्यू करते ही कोड फिर चलने लगता है।")}
      {hfaq("क्या एक कोड दो डिवाइस पर चल सकता है?", "नहीं। हर कोड सिर्फ़ एक फ़ोन पर चलता है, और उसके ट्रेड उसी फ़ोन में रहते हैं। दो डिवाइस पर वही ट्रेड देखने के लिए Google से लॉगिन करें और अपना कोड अपने अकाउंट में जोड़ें।")}
      {hfaq("क्या कैलकुलेटर फ्री हैं?", "हाँ। Position size, risk : reward, option P&amp;L और SIP कैलकुलेटर सबके लिए फ्री हैं।")}
      {hfaq("क्या जर्नल पर PIN लॉक लगा सकते हैं?", "हाँ। जर्नल में Backup &amp; settings खोलें और 4 से 6 अंकों का PIN सेट करें। फिर हर बार खोलने पर यह PIN माँगेगा। PIN भूल गए? Forgot PIN दबाएँ और अपना access code डालकर PIN हटाएँ; आपके ट्रेड सुरक्षित रहते हैं। फ्री कैलकुलेटर के लिए कभी PIN नहीं चाहिए।")}
      {hfaq("क्या रिफंड मिल सकता है?", 'नहीं। Trading Journal Premium का पेमेंट नॉन-रिफंडेबल है, इसलिए पे करने से पहले ऊपर के फ़ीचर ध्यान से पढ़ें। रिन्यू न करें तो एक्सेस अपनी आख़िरी तारीख़ पर खत्म हो जाता है; कुछ भी अपने आप रिन्यू नहीं होता। अगर हमारी तरफ़ की दिक्कत से कोड न चले, तो हमसे संपर्क करें, हम ठीक करेंगे। देखें हमारी <a href="policies.html#refund">रिफंड पॉलिसी</a>।')}
      {hfaq("क्या जर्नल बताता है कि क्या ट्रेड करूँ?", "नहीं। यह सिर्फ़ रिकॉर्ड रखने और अपने ट्रेड की समीक्षा का टूल है। यह कोई टिप या ट्रेड की सलाह नहीं देता।")}
    </div>
  </div>
</section>"""
page("journal.html", "ट्रेडिंग जर्नल हिंदी में (Premium) – Trading journal app | Stock Market Guru Ji",
     "फ़ोन पर ट्रेडिंग जर्नल: ट्रेड लिखें, P&L, win rate, equity curve और गलतियों की रिपोर्ट देखें। Premium ₹49 महीना।", journal_hi, "Trading Journal", lang="hi")

# ---------------- LEARN (hi) ----------------
LH = []
LH.append(('<div class="cat">मार्केट की बुनियाद</div>', [
 lesson("market", 1, "शेयर मार्केट क्या है? (share market kya hai)", "3 मिनट",
  "<p>शेयर मार्केट वो जगह है जहाँ लिस्टेड कंपनियों के शेयर खरीदे और बेचे जाते हैं। भारत में दो मुख्य एक्सचेंज हैं, <b>NSE</b> और <b>BSE</b>, और मार्केट को <b>SEBI</b> रेगुलेट करता है।</p><p>ट्रेड करने के लिए आपको किसी ब्रोकर के पास ट्रेडिंग अकाउंट और एक Demat अकाउंट चाहिए, जिसमें आपके शेयर इलेक्ट्रॉनिक रूप में रहते हैं। जब आप एक शेयर खरीदते हैं, तो आप उस कंपनी के एक छोटे हिस्से के मालिक बन जाते हैं।</p><p>भाव माँग और आपूर्ति से चलते हैं: ख़बरें, नतीजे, अर्थव्यवस्था और ट्रेडर्स का मूड, सबका असर होता है।</p>"),
 lesson("orders", 2, "ऑर्डर के प्रकार: market, limit और stop loss", "4 मिनट",
  "<ul><li><b>Market ऑर्डर:</b> उसी समय सबसे अच्छे उपलब्ध भाव पर खरीदता या बेचता है। तेज़ है, पर भाव की गारंटी नहीं।</li><li><b>Limit ऑर्डर:</b> सिर्फ़ आपके भाव या उससे बेहतर पर खरीदता या बेचता है। भाव आपके हाथ में है, पर ऑर्डर शायद पूरा न हो।</li><li><b>Stop-loss ऑर्डर:</b> भाव आपके trigger लेवल पर पहुँचते ही चालू होता है और नुकसान सीमित करने के लिए इस्तेमाल होता है।</li></ul><div class=\"ex\">उदाहरण: आपने ₹200 पर खरीदा और ₹190 पर stop loss लगाया। अगर भाव ₹190 तक गिरता है, तो आपका ऑर्डर ट्रेड से बाहर निकलकर नुकसान को वहीं रोक देता है।</div><p>ट्रेड में घुसने से <i>पहले</i> हमेशा जानें कि आपका stop loss कहाँ है।</p>"),
 lesson("candles", 3, "कैंडलस्टिक कैसे पढ़ें", "3 मिनट",
  "<p>हर कैंडल एक समय के चार भाव दिखाती है: <b>open, high, low और close</b>।</p><ul><li><b>हरी</b> (bullish) कैंडल वहाँ से ऊपर बंद होती है जहाँ खुली थी।</li><li><b>लाल</b> (bearish) कैंडल वहाँ से नीचे बंद होती है जहाँ खुली थी।</li><li>मोटा हिस्सा <b>body</b> है (open से close)। पतली लाइनें <b>wick</b> हैं (high और low)।</li></ul><p>लंबी wick बताती है कि भाव वहाँ गया पर वापस धकेल दिया गया। अकेली कैंडल का ज़्यादा मतलब नहीं: कैंडल को ट्रेंड और मुख्य लेवल के साथ पढ़ें।</p>"),
 lesson("sr", 4, "Support और resistance", "3 मिनट",
  "<p><b>Support</b> वो भाव का इलाका है जहाँ पहले खरीदारी ने भाव को गिरने से रोका था। <b>Resistance</b> वो इलाका है जहाँ बिकवाली ने भाव को बढ़ने से रोका था।</p><p>ये ज़ोन होते हैं, बिल्कुल सटीक लाइन नहीं। जब कोई लेवल साफ़ टूटता है, तो पुराना resistance अक्सर नया support बन जाता है, और उल्टा भी।</p><div class=\"ex\">सुझाव: डेली चार्ट पर सिर्फ़ सबसे साफ़ दिखने वाले लेवल मार्क करें। बहुत सारी लाइनें उलझन पैदा करती हैं।</div>"),
]))
LH.append(('<div class="cat">ऑप्शन</div>', [
 lesson("options", 5, "Call और put ऑप्शन, आसान भाषा में (option trading kya hai)", "4 मिनट",
  "<p>ऑप्शन एक कॉन्ट्रैक्ट है जो खरीदार को एक तय भाव (<b>strike</b>) पर एक्सपायरी तक कुछ खरीदने या बेचने का <b>अधिकार देता है, पर ज़िम्मेदारी नहीं</b>।</p><ul><li><b>Call</b> की वैल्यू तब बढ़ती है जब underlying का भाव ऊपर जाता है।</li><li><b>Put</b> की वैल्यू तब बढ़ती है जब भाव नीचे जाता है।</li></ul><p>खरीदार <b>प्रीमियम</b> देता है। ऑप्शन खरीदार का ज़्यादा से ज़्यादा नुकसान वही प्रीमियम है। बेचने वाले को प्रीमियम मिलता है, पर उसे कहीं बड़ा नुकसान हो सकता है, इसलिए ऑप्शन बेचने में ज़्यादा पूँजी और सख़्त रिस्क कंट्रोल चाहिए।</p><p>एक्सपायरी पास आने पर ऑप्शन की time value घटती जाती है। इसे <b>time decay</b> कहते हैं, और यह खरीदार के ख़िलाफ़ काम करता है।</p>"),
 lesson("lots", 6, "Lot size, प्रीमियम और आपका असली रिस्क", "3 मिनट",
  "<p>इंडेक्स और स्टॉक ऑप्शन एक्सचेंज के तय <b>lot</b> में ट्रेड होते हैं, और lot size समय के साथ बदल सकता है। ट्रेड से पहले हमेशा मौजूदा lot size देखें।</p><div class=\"ex\">उदाहरण: अगर lot size 65 है (लिखते समय NIFTY का) और आप एक lot ₹120 प्रीमियम पर खरीदते हैं, तो आप 65 × 120 = ₹7,800 देते हैं। अगर प्रीमियम ₹90 हो जाए, तो नुकसान 65 × 30 = ₹1,950, साथ में चार्ज।</div><p>पॉइंट में नहीं, रुपये में सोचें। प्रीमियम की छोटी चाल भी आपके अकाउंट में बड़ी चाल हो सकती है।</p>"),
]))
LH.append(('<div class="cat">रिस्क और साइकोलॉजी</div>', [
 lesson("sizing", 7, "Position sizing: 1% नियम", "3 मिनट",
  "<p>कई ट्रेडर एक ट्रेड पर अपनी <b>पूँजी का 1%</b> से ज़्यादा रिस्क नहीं लेते। इससे लगातार नुकसान चुभता तो है, पर आपकी ट्रेडिंग खत्म नहीं करता।</p><div class=\"ex\">पूँजी ₹1,00,000 → 1% रिस्क = ₹1,000।<br>Entry ₹500, stop loss ₹480 → प्रति शेयर रिस्क ₹20।<br>Quantity = ₹1,000 ÷ ₹20 = <b>50 शेयर</b>।</div><p>हमारा फ्री <a href=\"tools.html\" style=\"color:var(--blue)\">Position Size कैलकुलेटर</a> यह हिसाब आपके लिए करता है।</p>"),
 lesson("rr", 8, "Risk : reward और win rate", "3 मिनट",
  "<p>Risk : reward बताता है कि आप कितना खो सकते हैं और कितना कमाने का लक्ष्य है। ₹20 कमाने के लिए ₹10 का रिस्क <b>1 : 2</b> है।</p><p>1 : 2 पर, ब्रेक-ईवन के लिए (चार्ज से पहले) आपको बस <b>3 में से 1 से थोड़ा ज़्यादा</b> ट्रेड सही चाहिए। 1 : 1 पर आधे से ज़्यादा बार सही होना पड़ता है।</p><p>अच्छे ट्रेड अच्छे setup, साफ़ stop और सही target से आते हैं, उम्मीद से नहीं।</p>"),
 lesson("psych", 9, "ट्रेडिंग साइकोलॉजी: डर, लालच और बदला", "4 मिनट",
  "<ul><li><b>FOMO:</b> चाल शुरू हो जाने के बाद देर से कूद पड़ना।</li><li><b>लालच:</b> बिना प्लान के target खिसकाना या quantity बढ़ाना।</li><li><b>Revenge trading:</b> नुकसान वापस पाने के लिए जल्दी-जल्दी फिर ट्रेड करना।</li><li><b>डर:</b> अच्छे ट्रेड से जल्दी निकल जाना या अपना setup छोड़ देना।</li></ul><p>इलाज उबाऊ है पर काम करता है: लिखे हुए नियम, हर ट्रेड पर तय रिस्क, रोज़ की नुकसान सीमा और एक जर्नल। हमारा <a href=\"https://journal.stockmarketguruji.co.in/\" style=\"color:var(--blue)\">ट्रेडिंग जर्नल</a> दिखाता है कि हर mindset ने आपको कितना नुकसान कराया।</p>"),
]))
lessons_hi = "".join(cat + '<div class="lessons">' + "".join(ls) + "</div>" for cat, ls in LH)
learn_hi = phead("फ्री लर्निंग", "बेसिक सीखें, फ्री में", "हर ट्रेडर को जो बातें पता होनी चाहिए, उन पर छोटे और आसान लेसन। हर लेसन के अंत में तीन छोटे सवाल हैं।", "फ्री लर्निंग", hi=True) + f'''
<section style="padding-top:40px">
  <div class="wrap">
    <p style="margin:0 0 18px"><a class="btn ghost" href="glossary.html">📖 शेयर मार्केट शब्दकोश A–Z (100+ शब्द) →</a></p>
    <div class="wls" style="margin:0 0 22px"><div><h2>21 दिन का डिसिप्लिन चैलेंज</h2><p>रोज़ एक छोटा काम, करीब 10 मिनट। ट्रेड करना ज़रूरी नहीं।</p></div><a class="btn primary" href="discipline-challenge.html">पहला दिन शुरू करें</a></div>
    {PROG(True)}{lessons_hi}
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">देखें और सीखें</div><h2>हर हफ़्ते फ्री वीडियो</h2><p>हमारे चैनलों पर कॉन्सेप्ट, चार्ट स्टडी और मार्केट की शिक्षा।</p></div>
    <div class="soc" data-social></div>
  </div>
</section>'''
page("learn.html", "शेयर मार्केट फ्री लेसन हिंदी में – Share market kya hai, option trading kaise sikhe | Stock Market Guru Ji",
     "हिंदी में फ्री लेसन: शेयर मार्केट क्या है, कैंडलस्टिक, call और put ऑप्शन, position sizing, risk reward और ट्रेडिंग साइकोलॉजी।", learn_hi + '<script src="../assets/lessons.js?v=2"></script>', "Free Learning", lang="hi")

# ---------------- COMMUNITY (hi) ----------------
community_hi = phead("Guru Ji कम्युनिटी", "साथ सीखें. खुलकर चर्चा करें. ज़िम्मेदारी से आगे बढ़ें.", "हिंदी और पंजाबी में हमारे फ्री YouTube और Instagram चैनल फ़ॉलो करें।", "कम्युनिटी", hi=True) + f'''
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">फ्री कम्युनिटी</div><h2>रोज़ सीखने के लिए हमें फ़ॉलो करें</h2><p>मार्केट कॉन्सेप्ट, चार्ट स्टडी और रिस्क मैनेजमेंट पर नए वीडियो और पोस्ट।</p></div>
    <div class="vids" data-videos></div>
    <div class="soc" data-social></div>
  </div>
</section>
<section class="soft">
  <div class="wrap two">
    <div>
      <div class="kicker">कम्युनिटी के नियम</div><h2>मददगार और सुरक्षित माहौल</h2>
      <p style="color:var(--body)">हमारी कम्युनिटी सीखने की जगह है। इसे ऐसा बनाए रखने के लिए सबसे कुछ आसान नियम मानने को कहते हैं।</p>
    </div>
    <div class="rules">
      <div><b>सिर्फ़ शिक्षा</b><span>खरीदने-बेचने की टिप्स, कॉल या स्टॉक की सलाह नहीं।</span></div>
      <div><b>मुनाफ़े के दावे नहीं</b><span>रिटर्न का वादा करने वाले स्क्रीनशॉट या "पक्के" ट्रेड नहीं।</span></div>
      <div><b>इज़्ज़त से बात करें</b><span>किसी पर निजी हमला, गाली या स्पैम नहीं।</span></div>
      <div><b>सुरक्षित रहें</b><span>हमारे नाम से माँगने वाले किसी को भी पासवर्ड, OTP या पैसे न दें।</span></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap two">
    <div>
      <div class="kicker">बाद में आएगा</div><h2>इस वेबसाइट पर मेंबर्स एरिया</h2>
      <p style="color:var(--body)">हम एक मेंबर्स एरिया की योजना बना रहे हैं, जहाँ छात्र सवाल पूछ सकें और जो सीखा उस पर चर्चा कर सकें। तैयार होने पर हम अपने चैनलों पर बताएँगे।</p>
    </div>
    <ul class="plan-list">
      <li>{I["dot"]}ऑप्शन, चार्ट और रिस्क पर विषय-वार चर्चा</li>
      <li>{I["dot"]}कोर्स लेसन पर सवाल-जवाब</li>
      <li>{I["dot"]}नए लेसन और कोर्स की सूचनाएँ</li>
      <li>{I["dot"]}स्पैम और टिप्स रोकने के लिए मॉडरेशन</li>
    </ul>
  </div>
</section>'''
page("community.html", "कम्युनिटी | Stock Market Guru Ji हिंदी", "हिंदी और पंजाबी में YouTube और Instagram पर Stock Market Guru Ji की सीखने वाली कम्युनिटी से जुड़ें।", community_hi, "Community", lang="hi")

# ---------------- CONTACT (hi) ----------------
contact_hi = phead("संपर्क", "हमें आपसे बात करके ख़ुशी होगी", "किसी कोर्स, टूल्स या किसी और बारे में सवाल है? हमें मैसेज भेजें।", "संपर्क", hi=True) + f'''
<section>
  <div class="wrap two">
    <div>
      <h2 style="margin-top:0">हमसे जुड़ें</h2>
      <div class="info">
        <div><span class="ico g">{I["mail"]}</span><span><b>ईमेल</b><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a></span></div>
        <div><span class="ico">{I["users"]}</span><span><b>बिज़नेस</b>Sachin Grover, CMS Tech Services</span></div>
        <div><span class="ico a">{I["pin"]}</span><span><b>पता</b>मोहाली, पंजाब 160059, भारत</span></div>
        <div><span class="ico g">{I["clock"]}</span><span><b>सहायता का समय</b>सोमवार से शनिवार, सुबह 10 से शाम 6 बजे IST। हम 48 घंटे में जवाब देते हैं।</span></div>
      </div>
      <p style="color:var(--muted);font-size:14px;margin-top:24px">{I["shield"].replace('class="i"','class="i" style="width:16px;height:16px;vertical-align:-3px;stroke:var(--green)"')} हम कभी आपका पासवर्ड, OTP या ट्रेडिंग अकाउंट का एक्सेस नहीं माँगेंगे।</p>
    </div>
    <form class="form card" id="contactForm" data-inbox>
      <h3 style="margin:0;color:var(--navy)">मैसेज भेजें</h3>
      <label>आपका नाम<input name="name" required autocomplete="name"></label>
      <label>आपका ईमेल<input name="email" type="email" autocomplete="email" placeholder="ताकि हम जवाब दे सकें"></label>
      <label>फ़ोन (अपनी मर्ज़ी से)<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <label>विषय<select name="topic"><option value="Course question">कोर्स से जुड़ा सवाल</option><option value="Course waitlist">कोर्स वेटलिस्ट</option><option value="Trading tools">ट्रेडिंग टूल्स</option><option value="Business enquiry">बिज़नेस पूछताछ</option><option value="Other">अन्य</option></select></label>
      <label>मैसेज<textarea name="message" rows="5" required></textarea></label>
      <button class="btn primary" type="submit" style="justify-content:center;cursor:pointer">मैसेज भेजें</button>
      <p class="cf-status" role="status"></p>
      <small id="cfNote">आपका मैसेज सीधे हमारी टीम तक पहुँचता है।</small>
    </form>
  </div>
</section>'''
page("contact.html", "संपर्क करें | Stock Market Guru Ji", "Stock Market Guru Ji (CMS Tech Services, मोहाली) से ईमेल या मैसेज फ़ॉर्म से संपर्क करें।", contact_hi, "Contact", lang="hi")

# ---------------- GAME (hi) ----------------
game_hi = phead("Market Bubble Pop", "सही बबल फोड़ें", "मार्केट के शब्द सीखने का 60 सेकंड का गेम। सिर्फ़ वही बबल फोड़ें जो target से मिलें: INDEX, STOCKS, CALL (CE) या PUT (PE)।", "बबल गेम", hi=True) + f"""
{GAME_CSS}
<section style="padding-top:28px">
  <div class="wrap bg-wrap">
    <div class="bg-bar">
      <div class="bg-target" id="bgTarget">सिर्फ़ ये फोड़ें: <b>…</b></div>
      <div class="bg-stats">
        <div class="bg-stat"><small>स्कोर</small><span id="bgPts">0</span></div>
        <div class="bg-stat"><small>समय</small><span id="bgTime">60s</span></div>
        <div class="bg-stat"><small>बेस्ट</small><span id="bgBest">0</span></div>
        <button class="bg-mute" id="bgMute" type="button" aria-label="आवाज़ चालू या बंद">🔊</button>
      </div>
    </div>
    <div class="bg-stage" id="bgStage">
      <div class="bg-over" id="bgStart"><div class="bg-card">
        <h2>🎈 Market Bubble Pop</h2>
        <ol class="bg-rules">
          <li>बबल ऊपर तैरते हैं, जिन पर नाम लिखे होते हैं जैसे <b>NIFTY 50</b>, <b>RELIANCE</b>, <b>NIFTY 25800 CE</b> या <b>BANKNIFTY 56000 PE</b>।</li>
          <li>सिर्फ़ वो बबल टैप करें जो ऊपर दिखाए <b>target</b> से मिलते हों। Target हर 15 सेकंड में बदलता है।</li>
          <li>सही बबल +10, गलत बबल −5। समय के साथ बबल तेज़ होते जाते हैं।</li>
        </ol>
        <button class="btn primary" id="bgPlay" type="button" style="justify-content:center;cursor:pointer;width:100%">▶ गेम शुरू करें</button>
      </div></div>
      <div class="bg-over" id="bgEnd" hidden><div class="bg-card">
        <h2>समय खत्म!</h2><p>आपका स्कोर</p><div class="big" id="bgScore">0</div>
        <div class="bg-res"><div><small>सही</small><span id="bgEndOk">0</span></div><div><small>गलत</small><span id="bgEndBad">0</span></div><div><small>सटीकता</small><span id="bgEndAcc">0%</span></div></div>
        <p id="bgEndMsg" style="font-weight:800;color:var(--navy)"></p><p id="bgEndTip"></p>
        <button class="btn primary" id="bgAgain" type="button" style="justify-content:center;cursor:pointer;width:100%;margin-top:10px">↻ फिर से खेलें</button>
      </div></div>
      <div class="bg-hud"><i id="bgBar"></i></div>
    </div>
    <div class="bg-bar low" style="margin-top:12px;justify-content:center">
      <div class="bg-stat"><small>✅ सही</small><span id="bgOk">0</span></div>
      <div class="bg-stat"><small>❌ गलत</small><span id="bgBad">0</span></div>
      <div class="bg-stat"><small>🎯 सटीक</small><span id="bgAcc">–</span></div>
      <div class="bg-stat"><small>🔥 स्ट्रीक</small><span id="bgStreak">0</span></div>
    </div>
    <p style="color:var(--muted);font-size:14px;text-align:center;margin:18px 0 0">सिर्फ़ मज़े और मार्केट के शब्द सीखने के लिए। नाम और स्ट्राइक रैंडम हैं, ये ट्रेड के आइडिया नहीं हैं। <a href="learn.html">फ्री लर्निंग →</a></p>
  </div>
</section>
{GAME_JS}"""
page("game.html", "Market Bubble Pop गेम हिंदी में | Stock Market Guru Ji", "फ्री 60 सेकंड का बबल गेम: INDEX, STOCK, CALL (CE) या PUT (PE) बबल फोड़ें और मार्केट के शब्द सीखें। साथ में बोनस क्विज़।", game_hi, "Bubble Game", lang="hi")

# ---------------- POLICIES (hi) ----------------
POL_CSS = """<style>
.pol{max-width:860px}.pol .note{background:#fef3c7;color:#92400e;border-radius:12px;padding:12px 16px;font-size:14.5px;margin:0 0 6px}
.pol .toc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.pol .toc a{font-size:14px;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--navy);text-decoration:none;font-weight:600}
.pol .card{margin-top:18px;scroll-margin-top:90px}.pol h2{font-size:21px;margin:0 0 10px}.pol h3{font-size:17px;color:var(--navy);margin:16px 0 8px}
.pol li{margin-bottom:8px;color:var(--body)}.pol ul{padding-left:20px;margin:0}
</style>"""
policies_hi = phead("नीतियाँ", "नीतियाँ (Policies)", "डिस्क्लेमर, उपयोग की शर्तें, प्राइवेसी और रिफंड पॉलिसी।", "नीतियाँ", hi=True) + POL_CSS + f'''
<section style="padding-top:30px">
  <div class="wrap pol">
    <p class="note">यह हमारी नीतियों का हिंदी अनुवाद है, आपकी सुविधा के लिए। किसी भी फ़र्क या विवाद की स्थिति में <a href="../policies.html">अंग्रेज़ी वाला पेज</a> ही मान्य होगा।</p>
    <div class="toc"><a href="#disclaimer">डिस्क्लेमर</a><a href="#terms">उपयोग की शर्तें</a><a href="#privacy">प्राइवेसी</a><a href="#refund">रिफंड</a><a href="#contact">संपर्क</a></div>

    <div class="card" id="disclaimer"><h2>डिस्क्लेमर</h2>
      <p>Stock Market Guru Ji एक शिक्षा प्लेटफ़ॉर्म है। हम Securities and Exchange Board of India (SEBI) में investment adviser या research analyst के रूप में रजिस्टर्ड <b>नहीं</b> हैं। इस वेबसाइट, हमारे कोर्स, या हमारे YouTube और Instagram चैनलों पर कुछ भी किसी शेयर को खरीदने, बेचने या रखने की सलाह नहीं है।</p>
      <p>शेयर और डेरिवेटिव (F&amp;O) ट्रेडिंग में नुकसान का बड़ा जोखिम है, आपकी पूरी पूँजी भी जा सकती है। पिछला प्रदर्शन भविष्य के नतीजों की गारंटी नहीं है। कोई भी निवेश फ़ैसला लेने से पहले किसी SEBI-रजिस्टर्ड सलाहकार से सलाह लें। अपने ट्रेडिंग फ़ैसलों और उनके नतीजों के लिए सिर्फ़ आप ज़िम्मेदार हैं।</p>
    </div>

    <div class="card" id="terms"><h2>उपयोग की शर्तें</h2>
      <ul>
        <li>कोर्स का कंटेंट सिर्फ़ आपके निजी इस्तेमाल के लिए है। वीडियो, PDF या ग्रुप कंटेंट शेयर करना, दोबारा बेचना या कॉपी करना मना है, और ऐसा करने पर बिना रिफंड के एक्सेस बंद किया जा सकता है।</li>
        <li>एक खरीद पर एक ही यूज़र को एक्सेस मिलता है।</li>
        <li><b>ऑनलाइन किताबें:</b> हर किताब सिर्फ़ इसी वेबसाइट पर, खरीदने वाले लॉगिन से, ज़्यादा से ज़्यादा 2 डिवाइस पर खुलती है। लॉगिन शेयर करना, या चैप्टर कॉपी करना या दोबारा बेचना मना है। ऐसा करने पर बिना रिफंड एक्सेस बंद हो सकता है।</li>
        <li>हम कभी भी कोर्स के कंटेंट को अपडेट, बेहतर या उसमें कुछ जोड़ सकते हैं।</li>
        <li>स्टूडेंट ग्रुप में ट्रेडिंग टिप्स माँगना या देना, प्रचार, गाली या स्पैम की अनुमति नहीं है।</li>
        <li>ये शर्तें भारत के कानूनों के तहत हैं। किसी भी विवाद पर मोहाली, पंजाब की अदालतों का अधिकार क्षेत्र होगा।</li>
      </ul>
    </div>

    <div class="card" id="privacy"><h2>प्राइवेसी पॉलिसी</h2>
      <ul>
        <li><b>Trading Journal Premium:</b> आप ₹49 महीना (या लंबा प्लान) UPI से सीधे हमारे UPI QR कोड पर देते हैं। हम कोई पेमेंट गेटवे इस्तेमाल नहीं करते और कार्ड पेमेंट नहीं लेते। एक्सेस देने के लिए रिक्वेस्ट फ़ॉर्म आपका नाम, WhatsApp नंबर, UTR (ट्रांज़ैक्शन) नंबर और, अगर आप चाहें, आपका ईमेल लेता है। इन्हें हम सिर्फ़ आपका पेमेंट मिलाने, WhatsApp पर access code भेजने और आपकी मदद के लिए इस्तेमाल करते हैं।</li>
        <li>हम कभी आपका UPI PIN, OTP, कार्ड या बैंक लॉगिन की जानकारी न माँगते हैं, न देखते हैं। हम सिर्फ़ वही देखते हैं जो बैंक आए हुए पेमेंट के लिए दिखाता है (रकम, UTR और पे करने वाले का नाम)।</li>
        <li><b>ऑनलाइन किताबें (हर एक ₹99 से ₹199, एक बार):</b> आप उसी UPI QR कोड पर पेमेंट करते हैं। हम आपका UTR नंबर, किताब खुलने की तारीख और किताब वाले डिवाइस के नाम आपके अकाउंट में रखते हैं। आप जो पन्ने पढ़ते हैं उन पर आपका ईमेल हल्का सा दिखता है। किताब में आप जो लिखते या टिक करते हैं, वह आपके ही डिवाइस पर रहता है।</li>
        <li><b>कोर्स:</b> अभी कोई कोर्स बिक्री पर नहीं है। अगर आप वेटलिस्ट में जुड़ते हैं, तो हम सिर्फ़ आपका नाम और आपका दिया WhatsApp नंबर या ईमेल रखते हैं, ताकि कोर्स खुलने पर बता सकें। कोर्स के पेमेंट कैसे होंगे, यह शुरू होने से पहले यहाँ लिखा जाएगा।</li>
        <li>कैलकुलेटर में डाली गई हर चीज़ सिर्फ़ आपके अपने डिवाइस में सेव होती है। ये कभी हमें नहीं भेजी जातीं।</li>
        <li><b>ट्रेडिंग जर्नल:</b> आपके ट्रेड आपके अपने डिवाइस में सेव होते हैं। Google से लॉगिन करके जर्नल चलाने पर उनकी एक कॉपी (आपके नोट्स के साथ) आपके अपने अकाउंट में भी रहती है, जो आपके Google ईमेल से जुड़ा है और Cloudflare पर हमारे सर्वर में है। उसी ईमेल से अपने दूसरे डिवाइस पर लॉगिन करने पर वही ट्रेड वहाँ खुलते हैं; किसी दूसरे सदस्य के लॉगिन से नहीं। जो ट्रेड पहले से किसी डिवाइस पर हैं, वे आपके "Yes" दबाने के बाद ही भेजे जाते हैं। हम इन्हें सिर्फ़ इसी काम के लिए रखते हैं और जब तक आप मदद न माँगें, खोलकर नहीं देखते। जर्नल की Backup &amp; settings में आप सेव करना बंद कर सकते हैं: तब सर्वर की कॉपी डिलीट हो जाती है। अकाउंट डिलीट होने पर भी यह डिलीट हो जाती है। सिर्फ़ access code से चलाने पर ट्रेड कभी हमें नहीं भेजे जाते।</li>
        <li><b>विज़िटर आँकड़े:</b> हम पेज विज़िट गिनने के लिए Cloudflare Web Analytics इस्तेमाल करते हैं (जैसे, कौन-से पेज पढ़े गए और किस देश से)। यह कोई cookie इस्तेमाल नहीं करता और आपकी निजी पहचान नहीं करता। हम यह भी गिनते हैं कि कुछ कदम रोज़ कितनी बार हुए, जैसे लेसन खुला, लॉगिन बॉक्स दिखा या पेमेंट भेजा गया। सिर्फ़ रोज़ का कुल नंबर रखा जाता है, आपका नाम, ईमेल या IP पता नहीं। लेसन की प्रोग्रेस और क्विज़ के जवाब आपके अपने डिवाइस पर रहते हैं।</li>
        <li><b>विज्ञापन:</b> हम Google AdSense इस्तेमाल करते हैं, जो हमारी वेबसाइट पर विज्ञापन दिखा सकता है। Google और दूसरी थर्ड-पार्टी कंपनियाँ cookies के ज़रिए, इस और दूसरी वेबसाइटों पर आपकी विज़िट के आधार पर विज्ञापन दिखाती हैं। आप <a href="https://adssettings.google.com" target="_blank" rel="noopener">Google Ads Settings</a> या <a href="https://www.aboutads.info" target="_blank" rel="noopener">aboutads.info</a> पर पर्सनलाइज़्ड विज्ञापन बंद कर सकते हैं। पढ़ें: <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">Google हमारी जैसी साइटों का डेटा कैसे इस्तेमाल करता है</a>। साइट पर दिखा विज्ञापन हमारी सलाह नहीं है।</li>
      <li><b>Google लॉगिन (सिर्फ़ Premium और ख़रीदी हुई किताबों के लिए ज़रूरी):</b> लॉगिन करने पर Google हमें आपका नाम, ईमेल और एक अकाउंट नंबर देता है, पासवर्ड कभी नहीं। हम आपका WhatsApp नंबर और 18 साल या उससे ज़्यादा उम्र की पुष्टि भी माँगते हैं। यह जानकारी, आपका Premium, पेमेंट के UTR नंबर और जर्नल वाले डिवाइस के नाम Cloudflare पर हमारे सर्वर में रहते हैं; नए सदस्य और पेमेंट की सूचना हमें Telegram पर मिलती है। लॉगिन याद रखने के लिए आपके ब्राउज़र में एक key सेव होती है। यह एक cookie (<code>smg_login</code>, ज़्यादा से ज़्यादा 180 दिन) में भी रहती है, जो सिर्फ़ stockmarketguruji.co.in और उसके अपने पतों पर इस्तेमाल होती है, ताकि एक ही लॉगिन वेबसाइट और ट्रेडिंग जर्नल दोनों में चले। अकाउंट डिलीट करवाने के लिए अपने अकाउंट वाले ईमेल से हमें <a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a> पर लिखें; पेमेंट के UTR नंबर, बिना नाम के, 400 दिन तक रखे जाते हैं ताकि एक ही पेमेंट दो बार इस्तेमाल न हो। इन जानकारियों की एक निजी बैकअप कॉपी हम अपने कंप्यूटर पर भी रखते हैं, ताकि सर्वर में दिक्कत आने पर आपकी किताबें और Premium न खोएँ। यह हमारे Telegram बॉट से हम तक आती है। इसमें आपके जर्नल के ट्रेड कभी नहीं होते, और नई कॉपी बनाने पर पुरानी हटा दी जाती है।</li>
      <li><b>पेपर ट्रेडिंग पेज (31 दिसंबर 2026 से बंद):</b> यह पेज बंद है और इससे अब कुछ नया सेव नहीं होता। पहले सेव हुई प्रैक्टिस नीचे लिखे तरीके से रखी हुई है। इसे इस्तेमाल करने के लिए Google से लॉगिन करना ज़रूरी था (ऊपर देखें), और आपकी लॉगिन जानकारी से हम जानते थे कि पेज कौन इस्तेमाल करता है। 23 दिसंबर 2026 तक यह पेज नाम, WhatsApp नंबर और, चाहें तो, सीखने का विषय पूछता था, जो हमारी Cloudflare फ़ॉर्म सेवा और Telegram के ज़रिए हम तक पहुँचता था। WhatsApp पर सीखने की चीज़ें और वेबसाइट की खबर तभी भेजते हैं जब आप उस डिब्बे पर टिक करें। पेज खुला रहने तक आपके प्रैक्टिस ट्रेड आपके अकाउंट में सेव होते थे, और हमारी टीम आपको सिखाने के लिए इन्हें देख सकती है। आपके प्रैक्टिस ट्रेड, वर्चुअल बैलेंस, प्रैक्टिस अकाउंट की सेटिंग और प्रैक्टिस के दिन की एक कॉपी Cloudflare पर हमारे सर्वर में रहती है; हमारी टीम इसे हमारे Telegram bot से भी पढ़ सकती है। अगर आप यह नहीं चाहते, तो नीचे दिए ईमेल पर हमें लिखें: हम कॉपी डिलीट कर देंगे। अकाउंट डिलीट होने पर भी यह डिलीट हो जाती है। आप कभी भी मैसेज बंद करवा सकते हैं या अपनी जानकारी हटवा सकते हैं।</li>
      <li><b>लाइव चैट:</b> वेबसाइट पर चैट Tawk.to के ज़रिए चलती है। चैट में आप जो लिखते हैं, वो हमारी टीम तक पहुँचता है ताकि हम जवाब दे सकें।</li>
        <li>हम आपकी निजी जानकारी नहीं बेचते। हम इसे सिर्फ़ तब शेयर करते हैं जब कानूनन ज़रूरी हो।</li>
        <li>अपना डेटा डिलीट करवाने के लिए नीचे दिए संपर्क पर हमें लिखें।</li>
      </ul>
    </div>

    <div class="card" id="refund"><h2>रिफंड और कैंसिलेशन पॉलिसी</h2>
      <h3>Trading Journal (Premium)</h3>
      <ul>
        <li>Trading Journal Premium का पेमेंट <b>नॉन-रिफंडेबल</b> है। पे करने से पहले Trading Journal पेज पर फ़ीचर ध्यान से पढ़ें।</li>
        <li>एक्सेस उतने ही समय के लिए है जितने का आपने पेमेंट किया। यह अपने आप रिन्यू नहीं होता, इसलिए कैंसिल करने को कुछ नहीं है; रिन्यू न करें तो यह आख़िरी तारीख़ पर खत्म हो जाता है।</li>
        <li>हर access code एक फ़ोन पर चलता है। फ़ोन बदलें तो हमसे संपर्क करें, हम कोड शिफ़्ट कर देंगे।</li>
        <li>UPI पेमेंट मिल जाने के बाद आपका access code आमतौर पर 24 घंटे में WhatsApp पर भेजा जाता है (सोमवार से शनिवार, सुबह 10 से शाम 6 बजे IST)।</li>
        <li>अगर हमारी तरफ़ की किसी दिक्कत से आपका कोड न चले, तो हमसे संपर्क करें, हम ठीक करेंगे।</li>
      </ul>
      <h3>ऑनलाइन किताबें</h3>
      <ul>
        <li>हर किताब की अपनी कीमत है, जो उसके पेज पर लिखी है (₹99 से ₹199), एक बार का पेमेंट। कॉम्बो में <span class="ny0">₹799</span><span class="ny1">₹599 (न्यू ईयर सेल, 1 जनवरी 2027 तक)</span> के एक पेमेंट से सभी 8 किताबें खुलती हैं। पेमेंट <b>नॉन-रिफंडेबल</b> है, क्योंकि पूरी किताब एक साथ खुल जाती है। हर किताब का चैप्टर 1 फ्री है: पे करने से पहले उसे पढ़ लें।</li>
        <li><b>लाइफ़टाइम एक्सेस:</b> खरीदी हुई किताब की कोई आखिरी तारीख नहीं है और कोई मासिक फ़ीस नहीं है। जब तक यह वेबसाइट चलती है, आप उसे अपने अकाउंट में पढ़ सकते हैं।</li>
        <li>UPI पेमेंट मिल जाने पर किताब आम तौर पर 24 घंटे में आपके अकाउंट में खुल जाती है (सोमवार से शनिवार, सुबह 10 से शाम 6 बजे)।</li>
        <li>दो बार पेमेंट हो गया हो, या हमारी तरफ़ की दिक्कत से किताब न खुले, तो UTR नंबर के साथ संपर्क करें। हम उसे ठीक करेंगे या ज़्यादा आया पेमेंट लौटाएँगे।</li>
      </ul>
      <h3>कोर्स (खुलने के बाद)</h3>
      <ul>
        <li>अभी कोई कोर्स बिक्री पर नहीं है, इसलिए कोर्स का कोई पेमेंट नहीं लिया जा रहा। नीचे की शर्तें एनरोलमेंट खुलने पर लागू होंगी।</li>
        <li>पेमेंट के <b>7 दिन</b> के अंदर पूरा रिफंड माँग सकते हैं, बशर्ते आपने आधे से कम लेसन देखे हों।</li>
        <li>रिफंड के लिए अपने पेमेंट रेफ़रेंस (UTR या payment ID) के साथ हमसे संपर्क करें।</li>
        <li>मंज़ूर रिफंड <b>7 कार्यदिवस</b> में उसी पेमेंट तरीके में वापस आ जाता है।</li>
        <li>7 दिन बाद या आधे से ज़्यादा कोर्स देख लेने पर रिफंड नहीं मिलेगा।</li>
      </ul>
    </div>

    <div class="card" id="contact"><h2>संपर्क करें</h2>
      <p>नाम: Sachin Grover<br>
      बिज़नेस का नाम: CMS Tech Services<br>
      पता: मोहाली, पंजाब 160059, भारत<br>
      ईमेल: <a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a><br>
      सहायता का समय: सोमवार से शनिवार, सुबह 10 से शाम 6 बजे IST। हम ईमेल का जवाब 48 घंटे में देते हैं।</p>
    </div>
  </div>
</section>'''
page("policies.html", "नीतियाँ (Policies) हिंदी में | Stock Market Guru Ji", "Stock Market Guru Ji का डिस्क्लेमर, उपयोग की शर्तें, प्राइवेसी पॉलिसी और रिफंड पॉलिसी, हिंदी में।", policies_hi, "", lang="hi")
