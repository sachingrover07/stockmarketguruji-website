# One page for each free lesson, English and Hindi. Run from build_site.py with exec(), after the lesson texts exist.
# The first part of a lesson is the text in L (build_site.py) and LH (hi2.py); LES adds the rest, the quiz and the page's name.
# Quiz: (question, [answers], number of the right answer, why). Education only: no tips, no "best strategy", no promised returns.

# id: file, tool link, then for each language: name, Google title, description, tool label, more text, quiz
LES = {
"market": ("what-is-stock-market.html", "holidays.html", {
 "en": ("What is the stock market?", "What Is the Stock Market? NSE, BSE, SEBI and Demat Explained for Beginners", "How the Indian stock market works in simple words: NSE, BSE, SEBI, broker, demat account, market hours, and why prices move.", "Is the market open today?",
  """<h2>Who does what</h2><ul><li><b>Exchange (NSE, BSE):</b> the place where buy and sell orders meet.</li><li><b>Broker:</b> your way into the exchange. Your order goes through the broker's app.</li><li><b>Depository (NSDL, CDSL):</b> keeps your shares in electronic form in your demat account.</li><li><b>SEBI:</b> makes the rules and protects investors.</li></ul>
<h2>Market hours</h2><p>Normal trading in shares runs from <b>9:15 am to 3:30 pm</b>, Monday to Friday, except on exchange holidays.</p>
<h2>What NIFTY and SENSEX mean</h2><p>An index is one number for a group of shares. <b>NIFTY 50</b> follows 50 large companies on the NSE, and <b>SENSEX</b> follows 30 on the BSE. When people say "the market is up", they usually mean one of these.</p>
<div class="ex">Common mistake: thinking a ₹50 share is "cheap" and a ₹5,000 share is "costly". The price of one share alone says nothing about the value of the company.</div>""",
  [("What do you own when you buy a share?", ["A loan to the company", "A small part of the company", "A fixed return every year"], 1, "A share is a small part of the company. No return is fixed."),
   ("Who regulates the stock market in India?", ["SEBI", "Your broker", "NIFTY"], 0, "SEBI is the regulator. A broker only carries your orders, and NIFTY is an index."),
   ("Where are your shares kept?", ["In your bank account", "In your demat account", "At the company's office"], 1, "The demat account holds your shares in electronic form.")]),
 "hi": ("शेयर मार्केट क्या है?", "शेयर मार्केट क्या है? NSE, BSE, SEBI, Demat आसान हिंदी में (Share market kya hai)", "शेयर मार्केट कैसे चलता है, आसान हिंदी में: NSE, BSE, SEBI, ब्रोकर, Demat अकाउंट, मार्केट का समय और भाव क्यों बदलते हैं।", "क्या आज मार्केट खुला है?",
  """<h2>कौन क्या करता है</h2><ul><li><b>एक्सचेंज (NSE, BSE):</b> जहाँ खरीदने और बेचने के ऑर्डर मिलते हैं।</li><li><b>ब्रोकर:</b> एक्सचेंज तक पहुँचने का रास्ता। आपका ऑर्डर ब्रोकर की ऐप से जाता है।</li><li><b>डिपॉज़िटरी (NSDL, CDSL):</b> आपके शेयर Demat अकाउंट में इलेक्ट्रॉनिक रूप में रखती है।</li><li><b>SEBI:</b> नियम बनाता है और निवेशकों की सुरक्षा करता है।</li></ul>
<h2>मार्केट का समय</h2><p>शेयरों की सामान्य ट्रेडिंग सोमवार से शुक्रवार <b>सुबह 9:15 से दोपहर 3:30</b> तक होती है, एक्सचेंज की छुट्टियों को छोड़कर।</p>
<h2>NIFTY और SENSEX का मतलब</h2><p>इंडेक्स कई शेयरों के समूह का एक नंबर है। <b>NIFTY 50</b> NSE की 50 बड़ी कंपनियों को और <b>SENSEX</b> BSE की 30 कंपनियों को दिखाता है। जब लोग कहते हैं "मार्केट ऊपर है", तो अक्सर इन्हीं की बात होती है।</p>
<div class="ex">आम गलती: ₹50 का शेयर "सस्ता" और ₹5,000 का शेयर "महँगा" मान लेना। सिर्फ़ एक शेयर का भाव कंपनी की असली वैल्यू नहीं बताता।</div>""",
  [("शेयर खरीदने पर आप किसके मालिक बनते हैं?", ["कंपनी को दिए गए लोन के", "कंपनी के एक छोटे हिस्से के", "हर साल तय रिटर्न के"], 1, "शेयर कंपनी का एक छोटा हिस्सा है। कोई रिटर्न तय नहीं होता।"),
   ("भारत में शेयर मार्केट को कौन रेगुलेट करता है?", ["SEBI", "आपका ब्रोकर", "NIFTY"], 0, "रेगुलेटर SEBI है। ब्रोकर सिर्फ़ ऑर्डर पहुँचाता है और NIFTY एक इंडेक्स है।"),
   ("आपके शेयर कहाँ रखे जाते हैं?", ["बैंक अकाउंट में", "Demat अकाउंट में", "कंपनी के दफ़्तर में"], 1, "Demat अकाउंट में शेयर इलेक्ट्रॉनिक रूप में रहते हैं।")])}),
"orders": ("order-types.html", "brokerage.html", {
 "en": ("Order types: market, limit and stop loss", "Market, Limit and Stop-Loss Orders Explained with Examples", "The difference between a market order, a limit order and a stop-loss order, with simple rupee examples and the mistakes beginners make.", "See the charges on an order",
  """<h2>Which order does what</h2><div class="tbl"><table><tr><th>Order</th><th>You control</th><th>You give up</th></tr><tr><td>Market</td><td>That it fills quickly</td><td>The exact price</td></tr><tr><td>Limit</td><td>The price</td><td>That it fills at all</td></tr><tr><td>Stop loss</td><td>Where you want to exit</td><td>The exact exit price in a fast move</td></tr></table></div>
<h2>A stop loss is not a guarantee</h2><p>If a share closes at ₹195 and opens the next day at ₹180, a stop at ₹190 cannot sell at ₹190: that price was never traded. This jump is called a <b>gap</b>. In thinly traded contracts the price you get can also be worse than you expect. This is <b>slippage</b>.</p>
<h2>Trigger price and limit price</h2><p>A stop-loss limit order has two prices. The <b>trigger</b> wakes the order up. The <b>limit</b> is the worst price you accept. If the price runs past your limit, the order can stay open and you are still in the trade.</p>""",
  [("You want to buy at ₹200 or lower, never higher. Which order?", ["Market order", "Limit order", "Stop-loss order"], 1, "A limit order controls the price, but it may not fill."),
   ("What is the weak point of a market order?", ["The price is not guaranteed", "It never fills", "It works only on Mondays"], 0, "It fills fast, at the best price available at that moment."),
   ("Your stop is ₹190 and the share opens at ₹180. What can happen?", ["You surely exit at ₹190", "You may exit near ₹180", "The trade is cancelled"], 1, "This is a gap. The stop can only sell at prices that are really available.")]),
 "hi": ("ऑर्डर के प्रकार: market, limit और stop loss", "Market, Limit और Stop Loss ऑर्डर क्या है? उदाहरण के साथ (Stop loss kya hota hai)", "Market, limit और stop-loss ऑर्डर में क्या फ़र्क है, रुपये के आसान उदाहरण और नए लोगों की आम गलतियाँ।", "ऑर्डर पर लगने वाले चार्ज देखें",
  """<h2>कौन सा ऑर्डर क्या करता है</h2><div class="tbl"><table><tr><th>ऑर्डर</th><th>आपके हाथ में</th><th>जो पक्का नहीं</th></tr><tr><td>Market</td><td>जल्दी पूरा होना</td><td>सटीक भाव</td></tr><tr><td>Limit</td><td>भाव</td><td>ऑर्डर पूरा होना</td></tr><tr><td>Stop loss</td><td>कहाँ निकलना चाहते हैं</td><td>तेज़ चाल में निकलने का सटीक भाव</td></tr></table></div>
<h2>Stop loss गारंटी नहीं है</h2><p>अगर शेयर ₹195 पर बंद हुआ और अगले दिन ₹180 पर खुला, तो ₹190 का stop ₹190 पर नहीं बेच सकता, क्योंकि उस भाव पर सौदा हुआ ही नहीं। इस छलाँग को <b>gap</b> कहते हैं। जिन कॉन्ट्रैक्ट में कम सौदे होते हैं, वहाँ भी भाव उम्मीद से ख़राब मिल सकता है। इसे <b>slippage</b> कहते हैं।</p>
<h2>Trigger price और limit price</h2><p>Stop-loss limit ऑर्डर में दो भाव होते हैं। <b>Trigger</b> ऑर्डर को चालू करता है। <b>Limit</b> वो सबसे ख़राब भाव है जो आपको मंज़ूर है। अगर भाव limit से आगे निकल जाए, तो ऑर्डर खुला रह सकता है और आप ट्रेड में ही रहते हैं।</p>""",
  [("आप ₹200 या उससे कम पर ही खरीदना चाहते हैं। कौन सा ऑर्डर?", ["Market ऑर्डर", "Limit ऑर्डर", "Stop-loss ऑर्डर"], 1, "Limit ऑर्डर में भाव आपके हाथ में है, पर ऑर्डर शायद पूरा न हो।"),
   ("Market ऑर्डर की कमज़ोरी क्या है?", ["भाव की गारंटी नहीं", "कभी पूरा नहीं होता", "सिर्फ़ सोमवार को चलता है"], 0, "यह जल्दी पूरा होता है, पर उस समय के उपलब्ध भाव पर।"),
   ("आपका stop ₹190 है और शेयर ₹180 पर खुलता है। क्या हो सकता है?", ["पक्का ₹190 पर निकलेंगे", "₹180 के आसपास निकल सकते हैं", "ट्रेड रद्द हो जाएगा"], 1, "इसे gap कहते हैं। Stop सिर्फ़ उसी भाव पर बेच सकता है जो सच में मिल रहा हो।")])}),
"candles": ("candlestick.html", "glossary.html", {
 "en": ("How to read a candlestick", "How to Read a Candlestick Chart: Open, High, Low, Close for Beginners", "Learn to read a candlestick: open, high, low, close, body and wicks, what a doji shows, and why one candle alone is not enough.", "Look up market words",
  """<h2>Read one candle, step by step</h2><div class="ex">Open ₹100, high ₹110, low ₹98, close ₹107.<br>The close is above the open → <b>green</b> candle.<br>Body: ₹100 to ₹107. Upper wick: ₹107 to ₹110. Lower wick: ₹98 to ₹100.</div>
<h2>What the shape tells you</h2><ul><li><b>Long body:</b> one side was in control for most of that time.</li><li><b>Small body, long wicks:</b> a fight with no clear winner. When open and close are almost equal, it is called a <b>doji</b>.</li><li><b>Long lower wick:</b> the price fell, then buyers brought it back up.</li><li><b>Long upper wick:</b> the price rose, then sellers pushed it down.</li></ul>
<h2>Time frame matters</h2><p>A daily candle holds a full day, a 5-minute candle only 5 minutes. The same share can show a red 5-minute candle inside a green daily candle. Look at the bigger time frame first.</p>
<p>A candle shows what <b>has happened</b>. It does not promise what comes next.</p>""",
  [("A candle opens at ₹100 and closes at ₹95. What colour is it usually?", ["Green", "Red", "Blue"], 1, "The close is below the open, so it is a red (bearish) candle."),
   ("What do the thin lines (wicks) show?", ["The high and the low", "The volume", "The open and the close"], 0, "Wicks reach to the high and the low. The body is from open to close."),
   ("A long lower wick shows that…", ["the price will surely rise", "the price fell and then came back up", "no trades took place"], 1, "It shows what happened, not what must happen next.")]),
 "hi": ("कैंडलस्टिक कैसे पढ़ें", "Candlestick Chart कैसे पढ़ें? Open, High, Low, Close आसान हिंदी में", "कैंडलस्टिक पढ़ना सीखें: open, high, low, close, body और wick, doji क्या है और अकेली कैंडल काफ़ी क्यों नहीं।", "मार्केट के शब्दों का मतलब देखें",
  """<h2>एक कैंडल पढ़ें, कदम-दर-कदम</h2><div class="ex">Open ₹100, high ₹110, low ₹98, close ₹107।<br>Close, open से ऊपर है → <b>हरी</b> कैंडल।<br>Body: ₹100 से ₹107। ऊपर की wick: ₹107 से ₹110। नीचे की wick: ₹98 से ₹100।</div>
<h2>आकार क्या बताता है</h2><ul><li><b>लंबी body:</b> उस समय ज़्यादातर एक ही पक्ष हावी रहा।</li><li><b>छोटी body, लंबी wick:</b> खींचतान रही, कोई साफ़ नहीं जीता। जब open और close लगभग बराबर हों, तो उसे <b>doji</b> कहते हैं।</li><li><b>नीचे लंबी wick:</b> भाव गिरा, फिर खरीदार उसे वापस ऊपर ले आए।</li><li><b>ऊपर लंबी wick:</b> भाव चढ़ा, फिर बेचने वालों ने नीचे धकेल दिया।</li></ul>
<h2>Time frame का फ़र्क</h2><p>डेली कैंडल में पूरा दिन होता है, 5-मिनट की कैंडल में सिर्फ़ 5 मिनट। एक ही शेयर में हरी डेली कैंडल के अंदर लाल 5-मिनट की कैंडल हो सकती है। पहले बड़ा time frame देखें।</p>
<p>कैंडल बताती है कि <b>क्या हो चुका है</b>। आगे क्या होगा, इसका वादा नहीं करती।</p>""",
  [("कैंडल ₹100 पर खुली और ₹95 पर बंद हुई। आम तौर पर रंग क्या होगा?", ["हरा", "लाल", "नीला"], 1, "Close, open से नीचे है, इसलिए कैंडल लाल (bearish) है।"),
   ("पतली लाइनें (wick) क्या दिखाती हैं?", ["High और low", "Volume", "Open और close"], 0, "Wick high और low तक जाती है। Body open से close तक होती है।"),
   ("नीचे लंबी wick बताती है कि…", ["भाव पक्का बढ़ेगा", "भाव गिरा और फिर वापस ऊपर आया", "कोई सौदा नहीं हुआ"], 1, "यह बताती है कि क्या हुआ, यह नहीं कि आगे क्या होगा।")])}),
"sr": ("support-resistance.html", "https://journal.stockmarketguruji.co.in/#piv", {
 "en": ("Support and resistance", "Support and Resistance Explained: How to Mark Levels on a Chart", "What support and resistance are, how to mark them on a chart as zones, what a false breakout is, and common beginner mistakes.", "Open the free pivot points tool",
  """<h2>How to mark a zone</h2><ol><li>Open a daily chart with a few months of candles.</li><li>Look for places where the price <b>turned more than once</b>.</li><li>Draw a narrow band over that area, not a single thin line.</li><li>Keep two or three clear zones and remove the rest.</li></ol>
<div class="ex">Example: a share turned up from ₹482, ₹480 and ₹484 in three different weeks. The support zone is about ₹480 to ₹484, not exactly ₹482.</div>
<h2>False breakouts</h2><p>Sometimes the price crosses a level for a short time and then comes back. This is a <b>false breakout</b>. It happens often, which is why traders plan their exit before they enter.</p>
<h2>Why levels work, and why they fail</h2><p>Many people watch the same price, so orders gather there. But a level is only an area of interest. News or a strong trend can break any level.</p>""",
  [("Support is an area where…", ["selling stopped a rise", "buying stopped a fall", "trading is closed"], 1, "At support, buying has stopped the price from falling before."),
   ("How is a level best drawn?", ["As a zone", "As one exact price", "As many lines as possible"], 0, "Prices turn around an area, not at one exact number."),
   ("The price crosses resistance and quickly falls back. This is called…", ["a false breakout", "a dividend", "time decay"], 0, "False breakouts are common, so plan the exit first.")]),
 "hi": ("Support और resistance", "Support और Resistance क्या है? चार्ट पर लेवल कैसे मार्क करें", "Support और resistance क्या होते हैं, चार्ट पर ज़ोन कैसे मार्क करें, false breakout क्या है और नए लोगों की आम गलतियाँ।", "फ्री pivot points टूल खोलें",
  """<h2>ज़ोन कैसे मार्क करें</h2><ol><li>कुछ महीनों का डेली चार्ट खोलें।</li><li>वो जगहें देखें जहाँ से भाव <b>एक से ज़्यादा बार मुड़ा</b>।</li><li>उस इलाके पर पतली पट्टी बनाएँ, एक अकेली लाइन नहीं।</li><li>दो-तीन साफ़ ज़ोन रखें, बाकी हटा दें।</li></ol>
<div class="ex">उदाहरण: एक शेयर तीन अलग हफ़्तों में ₹482, ₹480 और ₹484 से ऊपर मुड़ा। Support ज़ोन लगभग ₹480 से ₹484 है, ठीक ₹482 नहीं।</div>
<h2>False breakout</h2><p>कभी-कभी भाव थोड़ी देर के लिए लेवल पार करता है और फिर वापस आ जाता है। इसे <b>false breakout</b> कहते हैं। ऐसा अक्सर होता है, इसलिए ट्रेडर घुसने से पहले निकलने का प्लान बनाते हैं।</p>
<h2>लेवल क्यों चलते हैं और क्यों टूटते हैं</h2><p>बहुत से लोग एक ही भाव देख रहे होते हैं, इसलिए वहाँ ऑर्डर जमा हो जाते हैं। पर लेवल सिर्फ़ ध्यान देने वाला इलाका है। ख़बर या मज़बूत ट्रेंड किसी भी लेवल को तोड़ सकता है।</p>""",
  [("Support वो इलाका है जहाँ…", ["बिकवाली ने बढ़त रोकी", "खरीदारी ने गिरावट रोकी", "ट्रेडिंग बंद रहती है"], 1, "Support पर पहले खरीदारी ने भाव को गिरने से रोका है।"),
   ("लेवल कैसे बनाना बेहतर है?", ["ज़ोन की तरह", "एक सटीक भाव पर", "जितनी हो सकें उतनी लाइनें"], 0, "भाव एक इलाके के आसपास मुड़ता है, एक सटीक नंबर पर नहीं।"),
   ("भाव resistance पार करके जल्दी वापस आ गया। इसे कहते हैं…", ["False breakout", "Dividend", "Time decay"], 0, "False breakout आम हैं, इसलिए पहले निकलने का प्लान बनाएँ।")])}),
"options": ("call-put-options.html", "iv-calculator.html", {
 "en": ("Call and put options, simply explained", "Call and Put Options Explained Simply: Strike, Premium, Expiry with Examples", "What call and put options are, in simple words: strike, premium, expiry, break-even and time decay, with rupee examples and the real risks.", "Open the free IV and Greeks calculator",
  """<h2>A call, with numbers</h2><div class="ex">An index is at 25,000. You buy a 25,000 call at a premium of ₹100.<br>At expiry the index is at 25,250 → the call is worth ₹250. Gain: ₹150 a unit, before charges.<br>At expiry the index is at 25,000 or lower → the call is worth ₹0. Loss: the full ₹100.</div>
<h2>Break-even</h2><ul><li><b>Call at expiry:</b> strike + premium. Here 25,000 + 100 = 25,100.</li><li><b>Put at expiry:</b> strike − premium.</li></ul><p>So being right about the direction is not enough. The move must also be larger than the premium you paid.</p>
<h2>ITM, ATM, OTM</h2><ul><li><b>ITM (in the money):</b> already has value if it expired now.</li><li><b>ATM (at the money):</b> the strike is close to the current price.</li><li><b>OTM (out of the money):</b> has only time value. If nothing changes, it expires at zero.</li></ul>
<div class="ex">Know the risk: SEBI's published studies found that most individual traders in equity futures and options lost money. Learn first, before you think of real money.</div>""",
  [("You buy a call for ₹100. What is the most you can lose, before charges?", ["₹100 a unit", "Nothing", "There is no limit"], 0, "A buyer can lose the full premium, but not more than that."),
   ("Strike 25,000, premium ₹100. Break-even of the call at expiry?", ["24,900", "25,000", "25,100"], 2, "Strike + premium = 25,100."),
   ("Time decay works against…", ["the option buyer", "the option seller", "nobody"], 0, "Time value falls every day, and the buyer has paid for it.")]),
 "hi": ("Call और put ऑप्शन, आसान भाषा में", "Call और Put Option क्या है? आसान हिंदी में उदाहरण के साथ (Option trading kya hai)", "Call और put ऑप्शन आसान हिंदी में: strike, premium, expiry, break-even और time decay, रुपये के उदाहरण और असली रिस्क के साथ।", "फ्री IV और Greeks कैलकुलेटर खोलें",
  """<h2>Call, नंबरों के साथ</h2><div class="ex">इंडेक्स 25,000 पर है। आपने 25,000 का call ₹100 प्रीमियम पर खरीदा।<br>एक्सपायरी पर इंडेक्स 25,250 → call की वैल्यू ₹250। फ़ायदा: ₹150 प्रति यूनिट, चार्ज से पहले।<br>एक्सपायरी पर इंडेक्स 25,000 या नीचे → call की वैल्यू ₹0। नुकसान: पूरे ₹100।</div>
<h2>Break-even</h2><ul><li><b>Call, एक्सपायरी पर:</b> strike + premium। यहाँ 25,000 + 100 = 25,100।</li><li><b>Put, एक्सपायरी पर:</b> strike − premium।</li></ul><p>यानी सिर्फ़ दिशा सही होना काफ़ी नहीं। चाल आपके दिए हुए प्रीमियम से बड़ी भी होनी चाहिए।</p>
<h2>ITM, ATM, OTM</h2><ul><li><b>ITM (in the money):</b> अभी एक्सपायर हो तो भी इसकी वैल्यू है।</li><li><b>ATM (at the money):</b> strike मौजूदा भाव के पास है।</li><li><b>OTM (out of the money):</b> इसमें सिर्फ़ time value है। कुछ न बदले, तो यह ज़ीरो पर एक्सपायर होता है।</li></ul>
<div class="ex">रिस्क जानें: SEBI की प्रकाशित स्टडी में पाया गया कि इक्विटी F&amp;O में ज़्यादातर आम ट्रेडर्स को नुकसान हुआ। असली पैसे के बारे में सोचने से पहले सीखें।</div>""",
  [("आपने ₹100 में call खरीदा। चार्ज से पहले ज़्यादा से ज़्यादा नुकसान?", ["₹100 प्रति यूनिट", "कुछ नहीं", "कोई सीमा नहीं"], 0, "खरीदार का पूरा प्रीमियम जा सकता है, उससे ज़्यादा नहीं।"),
   ("Strike 25,000, प्रीमियम ₹100। एक्सपायरी पर call का break-even?", ["24,900", "25,000", "25,100"], 2, "Strike + premium = 25,100।"),
   ("Time decay किसके ख़िलाफ़ काम करता है?", ["ऑप्शन खरीदार के", "ऑप्शन बेचने वाले के", "किसी के नहीं"], 0, "Time value रोज़ घटती है, और खरीदार ने उसी के पैसे दिए हैं।")])}),
"lots": ("lot-size-premium.html", "brokerage.html", {
 "en": ("Lot size, premium and your real risk", "Option Lot Size and Premium: How to Work Out Your Real Risk in Rupees", "How lot size turns a small premium into a large amount, how to work out your option risk in rupees, and why charges matter.", "Work out the charges on a trade",
  """<h2>Three numbers to write down first</h2><ol><li><b>What you pay:</b> premium × lot size × number of lots.</li><li><b>What you lose at your stop:</b> (entry premium − stop premium) × lot size × lots.</li><li><b>The worst case:</b> the full premium, if the option goes to zero.</li></ol>
<h2>Does one lot fit your capital?</h2><div class="ex">Capital ₹50,000, risk limit 1% = ₹500.<br>One lot of 65, premium ₹120, stop at ₹105 → risk 15 × 65 = ₹975.<br>That is almost <b>double</b> the limit. The honest answer here is "no trade", not "a tighter stop just to make it fit".</div>
<h2>Cheap options are not low risk</h2><p>An option at ₹5 looks cheap, but five lots of 65 cost ₹1,625, and far strikes often end at zero. Many small losses add up.</p>
<p>Each order also has brokerage, STT, exchange fees, GST and stamp duty. With small targets, charges can take a large part of a gain.</p>""",
  [("Lot size 65, premium ₹100. What do you pay for one lot, before charges?", ["₹100", "₹6,500", "₹650"], 1, "65 × 100 = ₹6,500."),
   ("The premium falls from ₹120 to ₹100 on one lot of 65. Your loss?", ["₹20", "₹1,300", "₹120"], 1, "20 × 65 = ₹1,300, plus charges."),
   ("One lot risks more than your limit. What fits the plan?", ["Skip the trade", "Remove the stop loss", "Buy two lots"], 0, "If one lot is too big for your rule, that trade is not for your capital.")]),
 "hi": ("Lot size, प्रीमियम और आपका असली रिस्क", "Option Lot Size और Premium: असली रिस्क रुपये में कैसे निकालें (Lot size kya hai)", "Lot size छोटे प्रीमियम को बड़ी रकम कैसे बनाता है, ऑप्शन का रिस्क रुपये में कैसे निकालें और चार्ज क्यों ज़रूरी हैं।", "ट्रेड पर लगने वाले चार्ज निकालें",
  """<h2>पहले ये तीन नंबर लिखें</h2><ol><li><b>आप कितना देंगे:</b> प्रीमियम × lot size × lot की संख्या।</li><li><b>Stop पर कितना जाएगा:</b> (entry प्रीमियम − stop प्रीमियम) × lot size × lot।</li><li><b>सबसे ख़राब हालत:</b> ऑप्शन ज़ीरो हो जाए तो पूरा प्रीमियम।</li></ol>
<h2>क्या एक lot आपकी पूँजी में बैठता है?</h2><div class="ex">पूँजी ₹50,000, रिस्क सीमा 1% = ₹500।<br>65 का एक lot, प्रीमियम ₹120, stop ₹105 → रिस्क 15 × 65 = ₹975।<br>यह सीमा से लगभग <b>दोगुना</b> है। यहाँ ईमानदार जवाब "ट्रेड नहीं" है, "फिट करने के लिए stop पास कर दो" नहीं।</div>
<h2>सस्ता ऑप्शन मतलब कम रिस्क नहीं</h2><p>₹5 का ऑप्शन सस्ता लगता है, पर 65 के पाँच lot ₹1,625 के होते हैं, और दूर के strike अक्सर ज़ीरो पर खत्म होते हैं। छोटे-छोटे नुकसान जुड़कर बड़े हो जाते हैं।</p>
<p>हर ऑर्डर पर ब्रोकरेज, STT, एक्सचेंज फ़ीस, GST और स्टांप ड्यूटी भी लगती है। छोटे target में चार्ज फ़ायदे का बड़ा हिस्सा ले सकते हैं।</p>""",
  [("Lot size 65, प्रीमियम ₹100। चार्ज से पहले एक lot के कितने पैसे?", ["₹100", "₹6,500", "₹650"], 1, "65 × 100 = ₹6,500।"),
   ("65 के एक lot पर प्रीमियम ₹120 से ₹100 हो गया। नुकसान?", ["₹20", "₹1,300", "₹120"], 1, "20 × 65 = ₹1,300, साथ में चार्ज।"),
   ("एक lot का रिस्क आपकी सीमा से ज़्यादा है। प्लान के हिसाब से क्या सही है?", ["ट्रेड छोड़ दें", "Stop loss हटा दें", "दो lot खरीद लें"], 0, "अगर एक lot भी नियम से बड़ा है, तो वो ट्रेड आपकी पूँजी के लिए नहीं है।")])}),
"sizing": ("position-sizing.html", "https://journal.stockmarketguruji.co.in/#pos", {
 "en": ("Position sizing: the 1% rule", "Position Sizing and the 1% Rule: How Many Shares Should You Buy?", "Work out the right quantity with the 1% rule: the formula, a worked example in rupees, and why a losing streak hurts less.", "Open the free position size calculator",
  """<h2>The formula</h2><div class="ex"><b>Quantity = (capital × risk %) ÷ (entry − stop loss)</b><br>Always round <b>down</b>, never up.</div>
<h2>Why small risk helps</h2><div class="tbl"><table><tr><th>10 losses in a row</th><th>Capital left from ₹1,00,000</th></tr><tr><td>1% risk each time</td><td>about ₹90,400</td></tr><tr><td>5% risk each time</td><td>about ₹59,900</td></tr><tr><td>10% risk each time</td><td>about ₹34,900</td></tr></table></div><p>From ₹90,400 you need a gain of about 11% to get back. From ₹34,900 you need about 187%.</p>
<h2>Mistakes to avoid</h2><ul><li>Choosing the quantity first and then placing the stop where the loss "looks fine".</li><li>Forgetting that several trades in the same sector can lose together.</li><li>Doubling the quantity after a loss.</li></ul>
<p>1% is a common starting rule, not a law. The point is to decide the loss <b>before</b> the trade.</p>""",
  [("Capital ₹2,00,000, risk 1%. What is the most this trade should lose?", ["₹200", "₹2,000", "₹20,000"], 1, "1% of ₹2,00,000 is ₹2,000."),
   ("Risk ₹1,000, entry ₹250, stop ₹240. Quantity?", ["100", "25", "1,000"], 0, "₹1,000 ÷ ₹10 = 100 shares."),
   ("What comes first?", ["The quantity", "The stop loss and the risk in rupees", "The target"], 1, "The stop and your risk decide the quantity, not the other way round.")]),
 "hi": ("Position sizing: 1% नियम", "Position Sizing और 1% नियम: कितने शेयर खरीदें? आसान हिंदी में", "1% नियम से सही quantity निकालें: फ़ॉर्मूला, रुपये में उदाहरण और लगातार नुकसान कम क्यों चुभता है।", "फ्री position size कैलकुलेटर खोलें",
  """<h2>फ़ॉर्मूला</h2><div class="ex"><b>Quantity = (पूँजी × रिस्क %) ÷ (entry − stop loss)</b><br>हमेशा <b>नीचे</b> की तरफ़ राउंड करें, ऊपर नहीं।</div>
<h2>कम रिस्क क्यों काम आता है</h2><div class="tbl"><table><tr><th>लगातार 10 नुकसान</th><th>₹1,00,000 में से बची पूँजी</th></tr><tr><td>हर बार 1% रिस्क</td><td>लगभग ₹90,400</td></tr><tr><td>हर बार 5% रिस्क</td><td>लगभग ₹59,900</td></tr><tr><td>हर बार 10% रिस्क</td><td>लगभग ₹34,900</td></tr></table></div><p>₹90,400 से वापस आने के लिए लगभग 11% बढ़त चाहिए। ₹34,900 से लगभग 187%।</p>
<h2>इन गलतियों से बचें</h2><ul><li>पहले quantity चुनना और फिर stop वहाँ रखना जहाँ नुकसान "ठीक लगे"।</li><li>यह भूल जाना कि एक ही सेक्टर के कई ट्रेड साथ में नुकसान दे सकते हैं।</li><li>नुकसान के बाद quantity दोगुनी कर देना।</li></ul>
<p>1% शुरुआत के लिए एक आम नियम है, कानून नहीं। असली बात यह है कि नुकसान ट्रेड से <b>पहले</b> तय हो।</p>""",
  [("पूँजी ₹2,00,000, रिस्क 1%। इस ट्रेड में ज़्यादा से ज़्यादा कितना जाना चाहिए?", ["₹200", "₹2,000", "₹20,000"], 1, "₹2,00,000 का 1% = ₹2,000।"),
   ("रिस्क ₹1,000, entry ₹250, stop ₹240। Quantity?", ["100", "25", "1,000"], 0, "₹1,000 ÷ ₹10 = 100 शेयर।"),
   ("सबसे पहले क्या तय होता है?", ["Quantity", "Stop loss और रुपये में रिस्क", "Target"], 1, "Stop और रिस्क से quantity निकलती है, उल्टा नहीं।")])}),
"rr": ("risk-reward.html", "https://journal.stockmarketguruji.co.in/#rr", {
 "en": ("Risk : reward and win rate", "Risk Reward Ratio and Win Rate: Break-even Table with Examples", "What risk : reward means, the win rate you need to break even at 1:1, 1:2 and 1:3, and why a high win rate can still lose money.", "Open the free risk : reward calculator",
  """<h2>Win rate needed to break even</h2><div class="tbl"><table><tr><th>Risk : reward</th><th>Win rate needed, before charges</th></tr><tr><td>1 : 1</td><td>50%</td></tr><tr><td>1 : 1.5</td><td>40%</td></tr><tr><td>1 : 2</td><td>33.3%</td></tr><tr><td>1 : 3</td><td>25%</td></tr></table></div><p>The formula is <b>risk ÷ (risk + reward)</b>. Charges push the needed win rate a little higher.</p>
<h2>A high win rate can still lose</h2><div class="ex">Trader A wins 8 of 10 trades: +₹500 each time, but loses ₹2,500 on the other two.<br>8 × 500 − 2 × 2,500 = <b>−₹1,000</b>.<br>Trader B wins 4 of 10 trades: +₹2,000 each time, −₹1,000 on the others.<br>4 × 2,000 − 6 × 1,000 = <b>+₹2,000</b>.</div>
<h2>Do not force the ratio</h2><p>Moving the target far away just to write "1 : 5" does not make a trade better, because the price may never get there. Your target should come from the chart, and the ratio from the target.</p>""",
  [("You risk ₹10 to make ₹20. The ratio is…", ["2 : 1", "1 : 2", "1 : 1"], 1, "Risk comes first: 10 to 20 is 1 : 2."),
   ("Which win rate breaks even at 1 : 3, before charges?", ["25%", "50%", "75%"], 0, "1 ÷ (1 + 3) = 25%."),
   ("Someone wins 8 of 10 trades. Are they surely in profit?", ["Yes", "No, it depends on the size of wins and losses"], 1, "Two big losses can wipe out eight small wins.")]),
 "hi": ("Risk : reward और win rate", "Risk Reward Ratio और Win Rate क्या है? Break-even टेबल के साथ", "Risk : reward का मतलब, 1:1, 1:2 और 1:3 पर break-even के लिए कितना win rate चाहिए, और ज़्यादा win rate में भी नुकसान क्यों हो सकता है।", "फ्री risk : reward कैलकुलेटर खोलें",
  """<h2>Break-even के लिए कितना win rate</h2><div class="tbl"><table><tr><th>Risk : reward</th><th>ज़रूरी win rate, चार्ज से पहले</th></tr><tr><td>1 : 1</td><td>50%</td></tr><tr><td>1 : 1.5</td><td>40%</td></tr><tr><td>1 : 2</td><td>33.3%</td></tr><tr><td>1 : 3</td><td>25%</td></tr></table></div><p>फ़ॉर्मूला है <b>risk ÷ (risk + reward)</b>। चार्ज की वजह से असल में थोड़ा ज़्यादा win rate चाहिए।</p>
<h2>ज़्यादा win rate में भी नुकसान</h2><div class="ex">ट्रेडर A 10 में से 8 ट्रेड जीतता है: हर बार +₹500, पर बाकी दो में ₹2,500 का नुकसान।<br>8 × 500 − 2 × 2,500 = <b>−₹1,000</b>।<br>ट्रेडर B 10 में से 4 ट्रेड जीतता है: हर बार +₹2,000, बाकी में −₹1,000।<br>4 × 2,000 − 6 × 1,000 = <b>+₹2,000</b>।</div>
<h2>Ratio ज़बरदस्ती न बनाएँ</h2><p>सिर्फ़ "1 : 5" लिखने के लिए target दूर रख देने से ट्रेड बेहतर नहीं होता, क्योंकि भाव वहाँ शायद पहुँचे ही नहीं। Target चार्ट से आना चाहिए, और ratio target से।</p>""",
  [("₹20 कमाने के लिए ₹10 का रिस्क। Ratio क्या है?", ["2 : 1", "1 : 2", "1 : 1"], 1, "पहले रिस्क आता है: 10 और 20 यानी 1 : 2।"),
   ("1 : 3 पर, चार्ज से पहले, break-even के लिए कितना win rate चाहिए?", ["25%", "50%", "75%"], 0, "1 ÷ (1 + 3) = 25%।"),
   ("कोई 10 में से 8 ट्रेड जीतता है। क्या वो पक्का फ़ायदे में है?", ["हाँ", "नहीं, यह जीत और हार की रकम पर निर्भर है"], 1, "दो बड़े नुकसान आठ छोटी जीत मिटा सकते हैं।")])}),
"psych": ("trading-psychology.html", "journal.html", {
 "en": ("Trading psychology: fear, greed and revenge", "Trading Psychology: How to Handle FOMO, Greed and Revenge Trading", "Why traders break their own rules, how to spot FOMO, greed and revenge trading, and a simple written routine that helps.", "See the trading journal",
  """<h2>Spot it early</h2><div class="tbl"><table><tr><th>What you say to yourself</th><th>What it is</th></tr><tr><td>"It is running without me!"</td><td>FOMO</td></tr><tr><td>"Just a little more, then I exit."</td><td>Greed</td></tr><tr><td>"I must win this back today."</td><td>Revenge trading</td></tr><tr><td>"It will come back, I will remove the stop."</td><td>Hope</td></tr></table></div>
<h2>A simple written routine</h2><ol><li><b>Before:</b> write entry, stop, target and the loss in rupees. If you cannot write it, do not take it.</li><li><b>During:</b> do not move the stop further away.</li><li><b>After a loss:</b> leave the screen for 15 minutes.</li><li><b>Daily limit:</b> stop for the day after two losses, or after a fixed loss in rupees.</li><li><b>Evening:</b> write one line on what you did well and one on what you broke.</li></ol>
<h2>A good trade can lose</h2><p>If you followed your plan and lost, it was still a good trade. If you broke your rules and won, it was a bad trade with luck. Judge the decision, not only the result.</p>
<p>If trading causes stress, debt or trouble at home, stop and talk to someone you trust.</p>""",
  [("Trading again quickly to win back a loss is called…", ["position sizing", "revenge trading", "a limit order"], 1, "Revenge trading usually makes a bad day worse."),
   ("You followed the plan and the trade lost. It was…", ["a good decision with a losing result", "proof that plans are useless", "a reason to double the size"], 0, "Any single trade can lose. Judge whether you followed your rules."),
   ("What helps most after a loss?", ["A break and the daily loss limit", "A bigger trade at once", "Removing the stop loss"], 0, "A break and a fixed limit protect both your mind and your capital.")]),
 "hi": ("ट्रेडिंग साइकोलॉजी: डर, लालच और बदला", "Trading Psychology हिंदी में: FOMO, लालच और Revenge Trading से कैसे बचें", "ट्रेडर अपने ही नियम क्यों तोड़ते हैं, FOMO, लालच और revenge trading को कैसे पहचानें, और काम आने वाली एक आसान लिखी हुई दिनचर्या।", "ट्रेडिंग जर्नल देखें",
  """<h2>जल्दी पहचानें</h2><div class="tbl"><table><tr><th>आप ख़ुद से क्या कहते हैं</th><th>यह क्या है</th></tr><tr><td>"मेरे बिना भाग रहा है!"</td><td>FOMO</td></tr><tr><td>"बस थोड़ा और, फिर निकलता हूँ।"</td><td>लालच</td></tr><tr><td>"आज ही वापस कमाना है।"</td><td>Revenge trading</td></tr><tr><td>"वापस आ जाएगा, stop हटा देता हूँ।"</td><td>उम्मीद</td></tr></table></div>
<h2>एक आसान लिखी हुई दिनचर्या</h2><ol><li><b>पहले:</b> entry, stop, target और रुपये में नुकसान लिखें। लिख नहीं सकते, तो ट्रेड न लें।</li><li><b>ट्रेड के दौरान:</b> stop को और दूर न खिसकाएँ।</li><li><b>नुकसान के बाद:</b> 15 मिनट स्क्रीन से दूर रहें।</li><li><b>रोज़ की सीमा:</b> दो नुकसान या तय रकम के नुकसान के बाद उस दिन रुक जाएँ।</li><li><b>शाम को:</b> एक लाइन लिखें कि क्या अच्छा किया, और एक कि कौन सा नियम तोड़ा।</li></ol>
<h2>अच्छा ट्रेड भी नुकसान दे सकता है</h2><p>प्लान के हिसाब से चले और नुकसान हुआ, तो भी वो अच्छा ट्रेड था। नियम तोड़कर फ़ायदा हुआ, तो वो किस्मत वाला ख़राब ट्रेड था। सिर्फ़ नतीजा नहीं, फ़ैसला देखें।</p>
<p>अगर ट्रेडिंग से तनाव, कर्ज़ या घर में परेशानी हो रही है, तो रुकें और किसी भरोसेमंद व्यक्ति से बात करें।</p>""",
  [("नुकसान वापस पाने के लिए जल्दी-जल्दी फिर ट्रेड करना क्या कहलाता है?", ["Position sizing", "Revenge trading", "Limit ऑर्डर"], 1, "Revenge trading अक्सर ख़राब दिन को और ख़राब करता है।"),
   ("आप प्लान पर चले और ट्रेड में नुकसान हुआ। यह था…", ["सही फ़ैसला, बस नतीजा नुकसान का", "सबूत कि प्लान बेकार है", "Quantity दोगुनी करने की वजह"], 0, "कोई भी एक ट्रेड नुकसान दे सकता है। देखें कि नियम माने या नहीं।"),
   ("नुकसान के बाद सबसे ज़्यादा क्या काम आता है?", ["थोड़ा रुकना और रोज़ की नुकसान सीमा", "तुरंत बड़ा ट्रेड", "Stop loss हटाना"], 0, "रुकना और तय सीमा आपके मन और पूँजी, दोनों को बचाते हैं।")])}),
}

import more as _more  # the longer part of each lesson: _build/more/
MORE = {}
for _l in ("en", "hi", "pa"):
    if os.path.exists(os.path.join(_more._dir, _l + ".txt")): _more.check([_l]); MORE[_l] = {k: _more.html(v) for k, v in _more.load(_l).items()}

_LANGS = ("en", "hi", "pa")  # the order of LREG
LES_JS = '<script src="{r}assets/lessons.js?v=2"></script>'

# The book shown at the end of each lesson: one that goes further than the free lesson. Only what is really in the book, never a promise of profit.
LES_BOOK = {
    "market": (1, "Next come trend, breakouts and a trading plan you write yourself.", "इसके आगे: ट्रेंड, ब्रेकआउट और अपना लिखा हुआ ट्रेडिंग प्लान।", "ਇਸ ਤੋਂ ਅੱਗੇ: trend, breakout ਤੇ ਆਪਣਾ ਲਿਖਿਆ ਹੋਇਆ trading plan।"),
    "orders": (5, "See a full intraday day: morning routine, gaps, VWAP and a daily loss limit.", "इंट्राडे का पूरा दिन देखें: सुबह का रूटीन, gap, VWAP और दिन की loss limit।", "Intraday ਦਾ ਪੂਰਾ ਦਿਨ ਦੇਖੋ: ਸਵੇਰ ਦਾ routine, gap, VWAP ਤੇ ਦਿਨ ਦੀ loss limit।"),
    "candles": (2, "Read candles together with volume, RSI, MACD and chart patterns.", "कैंडल को volume, RSI, MACD और चार्ट पैटर्न के साथ पढ़ना सीखें।", "Candle ਨੂੰ volume, RSI, MACD ਤੇ chart pattern ਦੇ ਨਾਲ ਪੜ੍ਹਨਾ ਸਿੱਖੋ।"),
    "sr": (8, "Practise on 100 charts and see the answer and the reason at once.", "100 चार्ट पर अभ्यास करें, जवाब और वजह तुरंत देखें।", "100 chart 'ਤੇ ਅਭਿਆਸ ਕਰੋ, ਜਵਾਬ ਤੇ ਕਾਰਨ ਤੁਰੰਤ ਦੇਖੋ।"),
    "options": (4, "Go further: option chain, OI, IV, Greeks and spreads, step by step.", "आगे सीखें: option chain, OI, IV, Greeks और spreads, एक-एक कदम करके।", "ਅੱਗੇ ਸਿੱਖੋ: option chain, OI, IV, Greeks ਤੇ spreads, ਇੱਕ-ਇੱਕ ਕਦਮ ਕਰਕੇ।"),
    "lots": (4, "Why a premium falls with time, and how spreads limit the loss.", "समय के साथ प्रीमियम क्यों गिरता है, और spreads नुकसान को कैसे सीमित करते हैं।", "ਸਮੇਂ ਨਾਲ premium ਕਿਉਂ ਡਿੱਗਦਾ ਹੈ, ਤੇ spreads ਨੁਕਸਾਨ ਨੂੰ ਕਿਵੇਂ ਸੀਮਤ ਕਰਦੇ ਹਨ।"),
    "sizing": (5, "Use position size in a real trading day, with time rules and a daily loss limit.", "Position size को ट्रेडिंग के दिन में लगाना सीखें, समय के नियम और दिन की loss limit के साथ।", "Position size ਨੂੰ trading ਦੇ ਦਿਨ ਵਿੱਚ ਲਾਉਣਾ ਸਿੱਖੋ, ਸਮੇਂ ਦੇ ਨਿਯਮ ਤੇ ਦਿਨ ਦੀ loss limit ਨਾਲ।"),
    "rr": (6, "Pullbacks, breakouts, company results, portfolio and tax for longer trades.", "लंबे ट्रेड के लिए pullback, breakout, कंपनी के नतीजे, portfolio और टैक्स।", "ਲੰਬੇ trade ਲਈ pullback, breakout, company ਦੇ ਨਤੀਜੇ, portfolio ਤੇ tax।"),
    "psych": (7, "A full book on fear, greed and FOMO, with a 30-day discipline plan.", "डर, लालच और FOMO पर पूरी किताब, 30 दिन के डिसिप्लिन प्लान के साथ।", "ਡਰ, ਲਾਲਚ ਤੇ FOMO 'ਤੇ ਪੂਰੀ ਕਿਤਾਬ, 30 ਦਿਨਾਂ ਦੇ discipline plan ਨਾਲ।"),
}
assert list(LES_BOOK) == list(LES), "a lesson has no book"

def book_box(lang, lid):
    k = _LANGS.index(lang); n, line = LES_BOOK[lid][0], LES_BOOK[lid][1 + k]
    b = next(x for x in _shop if x["n"] == n); P = "" if lang == "en" else "../"
    url = f'{P}book{"-" + str(n) if n > 1 else ""}.html'
    top = ("Want to go further?", "और आगे सीखना है?", "ਹੋਰ ਅੱਗੇ ਸਿੱਖਣਾ ਹੈ?")[k]
    info = (f'₹{b["price"]} once, lifetime access. In English, Hindi and Hinglish.', f'₹{b["price"]} एक बार, लाइफ़टाइम एक्सेस। हिंदी, Hinglish और अंग्रेज़ी में।', f'₹{b["price"]} ਇੱਕ ਵਾਰ, lifetime access। ਕਿਤਾਬ ਹਿੰਦੀ, Hinglish ਤੇ English ਵਿੱਚ ਹੈ।')[k]
    btn = ("Read chapter 1 free", "चैप्टर 1 फ्री पढ़ें", "Chapter 1 ਫ੍ਰੀ ਪੜ੍ਹੋ")[k]
    return f'<aside class="lbook"><a href="{url}" tabindex="-1" aria-hidden="true"><img src="{P}img/books/s{n}.webp" width="464" height="656" alt="" loading="lazy"></a><div><small>{top}</small><b>{b["t"]}</b><p>{line}</p><p class="lb-i">{info}</p><a class="btn go" href="{url}">{btn} →</a></div></aside>'

def lesson_page(lang, i):
    hi = lang != "en"  # the labels of a Punjabi page: Hindi here, changed by to_pa() in page()
    T = lambda en, hn: hn if hi else en
    ids = list(LES); lid = ids[i]; n = len(ids)
    fname, tool, both = LES[lid]
    name, title, desc, tlabel, more, quiz = (LES_PA[lid] if lang == "pa" else both[lang])
    _, _, sub, body = LREG[i + n * _LANGS.index(lang)]
    assert LREG[i + n * _LANGS.index(lang)][0] == lid, lid
    fix = hil if hi else (lambda h: h)
    body = body.replace('href="tools.html"', f'href="{fix("tools.html")}"')
    site = "https://stockmarketguruji.co.in/" + (lang + "/" if hi else "")
    ld = json.dumps([{"@context": "https://schema.org", "@type": "LearningResource", "name": name, "description": desc, "url": site + fname, "inLanguage": lang,
                      "isAccessibleForFree": True, "learningResourceType": "Lesson", "educationalLevel": "Beginner", "provider": {"@type": "Organization", "name": "Stock Market Guru Ji", "url": "https://stockmarketguruji.co.in/"}},
                     {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": T("Free Learning", "फ्री लर्निंग"), "item": site + "learn.html"},
                      {"@type": "ListItem", "position": 2, "name": name, "item": site + fname}]}], ensure_ascii=False)
    qs = "".join(f'<fieldset class="qq" data-a="{a}"><legend>{k}. {q}</legend>' + "".join(f'<button type="button">{o}</button>' for o in opts) + f'<p class="qw" role="status" hidden>{why}</p></fieldset>'
                 for k, (q, opts, a, why) in enumerate(quiz, 1))
    def near(j, word, cls):
        if not 0 <= j < n: return "<span></span>"
        return f'<a class="{cls}" href="{LES[ids[j]][0]}"><small>{word}</small><b>{(LES_PA[ids[j]] if lang == "pa" else LES[ids[j]][2][lang])[0]}</b></a>'
    last = i == n - 1
    nxt = f'<a class="nx" href="tools.html"><small>{T("All lessons read? Now plan your risk", "सारे लेसन पढ़ लिए? अब रिस्क प्लान करें")}</small><b>{T("Free trading calculators", "फ्री ट्रेडिंग कैलकुलेटर")}</b></a>' if last else near(i + 1, T("Next lesson", "अगला लेसन"), "nx")
    html = phead(T(f"Lesson {i+1} of {n} · {sub}", f"लेसन {i+1} / {n} · {sub}"), name, desc, f'<a href="learn.html">{T("Free Learning", "फ्री लर्निंग")}</a> / {T("Lesson", "लेसन")} {i+1}', hi=hi) + f'''
<section style="padding-top:36px">
  <div class="wrap"><article class="lart" data-lesson="{lid}">
    {body}
    {more}
    {MORE.get(lang, {}).get(lid, "")}
    <p><a class="btn ghost" href="{fix(tool)}">{tlabel} →</a></p>
    <div class="quiz" id="quiz"><h2>{T("Check yourself: 3 questions", "ख़ुद को परखें: 3 सवाल")}</h2>{qs}<p class="qres" id="qres" role="status" hidden></p></div>
    {book_box(lang, lid)}
    <div class="lnav" role="navigation" aria-label="{T("Lessons", "लेसन")}">{near(i - 1, T("Previous lesson", "पिछला लेसन"), "pv")}{nxt}</div>
    <p class="lall"><a href="learn.html">{T("All lessons", "सभी लेसन")}</a></p>
  </article></div>
</section>
<script type="application/ld+json">{ld}</script>
{LES_JS.format(r="../" if hi else "")}'''
    page(fname, title.replace("&", "&amp;") + " | Stock Market Guru Ji", desc.replace('"', "&quot;"), html, "Free Learning", lang=lang)

assert [x[0] for x in LREG] == list(LES) * 3 and list(LES_PA) == list(LES), "lesson lists do not match"
for _l in _LANGS:
    for _i in range(len(LES)): lesson_page(_l, _i)
