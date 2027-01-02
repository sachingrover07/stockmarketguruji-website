# The home page in its own design: index.html, hi/index.html and pa/index.html.
# Run last from build_site.py with exec(). It keeps the <head> that page() made (title, description, share picture, languages, AdSense)
# and puts home.html in place of the old body. To go back to the old home page: take "home.py" out of the list in build_site.py and build.
# English: edit home.html. Hindi and Punjabi: the list below (the build stops when a text is missing). Styles: assets/home.css. Planner: assets/planner.js.
import re as _re
import benefits as _hb
from pa_words import to_pa as _topa

# English | Hindi | Punjabi. Text between tags, in page order.
HOME_T = [
("Skip to the page","सीधे पेज पर जाएँ","ਸਿੱਧਾ page 'ਤੇ ਜਾਓ"),
("Free lessons","फ्री लेसन","ਫ੍ਰੀ lessons"),("Books","किताबें","ਕਿਤਾਬਾਂ"),("Tools","टूल्स","Tools"),("Journal","जर्नल","Journal"),("Courses","कोर्स","Courses"),("About","हमारे बारे में","ਸਾਡੇ ਬਾਰੇ"),
("Menu","मेन्यू","Menu"),
("Know your loss before you place the trade","ट्रेड से पहले अपना नुकसान तय करें","Trade ਤੋਂ ਪਹਿਲਾਂ ਆਪਣਾ ਨੁਕਸਾਨ ਤੈਅ ਕਰੋ"),
("Move the red stop-loss line. See how many lots or shares fit the risk you chose.","लाल stop-loss लाइन को ऊपर-नीचे करें। देखें कि आपके चुने हुए रिस्क में कितने lot या शेयर आते हैं।","ਲਾਲ stop-loss line ਨੂੰ ਉੱਪਰ-ਹੇਠਾਂ ਕਰੋ। ਦੇਖੋ ਕਿ ਤੁਹਾਡੇ ਚੁਣੇ ਹੋਏ risk ਵਿੱਚ ਕਿੰਨੇ lots ਜਾਂ shares ਆਉਂਦੇ ਹਨ।"),
("Start the free lessons","फ्री लेसन शुरू करें","ਫ੍ਰੀ lessons ਸ਼ੁਰੂ ਕਰੋ"),("See all free tools","सभी फ्री टूल्स देखें","ਸਾਰੇ ਫ੍ਰੀ tools ਦੇਖੋ"),
("We teach in Hindi, Punjabi and English. We do not give tips or trading calls.","हम हिंदी, पंजाबी और English में सिखाते हैं। हम टिप्स या ट्रेडिंग कॉल नहीं देते।","ਅਸੀਂ ਪੰਜਾਬੀ, ਹਿੰਦੀ ਤੇ English ਵਿੱਚ ਸਿਖਾਉਂਦੇ ਹਾਂ। ਅਸੀਂ tips ਜਾਂ trading calls ਨਹੀਂ ਦਿੰਦੇ।"),
("Made-up prices, for practice","बनाए हुए भाव, सिर्फ़ प्रैक्टिस के लिए","ਬਣਾਏ ਹੋਏ ਭਾਅ, ਸਿਰਫ਼ practice ਲਈ"),
("Your capital (₹)","आपकी पूँजी (₹)","ਤੁਹਾਡੀ ਪੂੰਜੀ (₹)"),("Risk on one trade","एक ट्रेड पर रिस्क","ਇੱਕ trade 'ਤੇ risk"),("Entry price (₹)","Entry का भाव (₹)","Entry ਦਾ ਭਾਅ (₹)"),("Stop-loss price (₹)","Stop-loss भाव (₹)","Stop-loss ਭਾਅ (₹)"),("lot","lot","lot"),("What do you trade?","क्या ट्रेड करते हैं?","ਕੀ trade ਕਰਦੇ ਹੋ?"),("Futures","फ्यूचर्स","Futures"),("Shares","शेयर","Shares"),
("Save this plan in my journal","यह प्लान मेरे जर्नल में सेव करें","ਇਹ plan ਮੇਰੇ journal ਵਿੱਚ save ਕਰੋ"),("Trading Journal Premium, ₹49 a month or ₹399 a year","Trading Journal Premium, ₹49 महीना या ₹399 साल","Trading Journal Premium, ₹49 ਮਹੀਨਾ ਜਾਂ ₹399 ਸਾਲ"),
("Index or stock","इंडेक्स या स्टॉक","Index ਜਾਂ stock"),("Stock or other","स्टॉक या दूसरा","Stock ਜਾਂ ਹੋਰ"),("Lot size","Lot size","Lot size"),
("Nine free lessons, in order","नौ फ्री लेसन, सही क्रम में","ਨੌਂ ਫ੍ਰੀ lessons, ਸਹੀ ਤਰਤੀਬ ਵਿੱਚ"),
("Each takes 6 to 7 minutes and ends with three quick questions. No sign-up.","हर लेसन 6 से 7 मिनट का है और अंत में तीन छोटे सवाल हैं। कोई साइन-अप नहीं।","ਹਰ lesson 6 ਤੋਂ 7 ਮਿੰਟ ਦਾ ਹੈ ਤੇ ਅੰਤ ਵਿੱਚ ਤਿੰਨ ਛੋਟੇ ਸਵਾਲ ਹਨ। ਕੋਈ sign-up ਨਹੀਂ।"),
("Look up a market word","मार्केट का कोई शब्द देखें","Market ਦਾ ਕੋਈ ਸ਼ਬਦ ਦੇਖੋ (ਹਿੰਦੀ ਵਿੱਚ)"),
("Market basics","मार्केट की बुनियाद","Market ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ"),
("What is the stock market?","शेयर मार्केट क्या है?","Share market ਕੀ ਹੈ?"),("NSE, BSE, SEBI and Demat","NSE, BSE, SEBI और Demat","NSE, BSE, SEBI ਤੇ Demat"),
("Order types","ऑर्डर के प्रकार","Order ਦੀਆਂ ਕਿਸਮਾਂ"),("Market, limit and stop-loss","Market, limit और stop-loss","Market, limit ਤੇ stop-loss"),
("How to read a candlestick","कैंडलस्टिक कैसे पढ़ें","Candlestick ਕਿਵੇਂ ਪੜ੍ਹੀਏ"),("Support and resistance","Support और resistance","Support ਤੇ resistance"),
("Options","ऑप्शन","Options"),("Call and put options","Call और put ऑप्शन","Call ਤੇ put option"),("Strike, premium and the real risk","Strike, प्रीमियम और असली रिस्क","Strike, premium ਤੇ ਅਸਲੀ risk"),
("Lot size and premium","Lot size और प्रीमियम","Lot size ਤੇ premium"),("What one lot can really cost you","एक lot में असल में कितना जा सकता है","ਇੱਕ lot ਵਿੱਚ ਅਸਲ ਵਿੱਚ ਕਿੰਨਾ ਜਾ ਸਕਦਾ ਹੈ"),
("Risk and psychology","रिस्क और साइकोलॉजी","Risk ਤੇ psychology"),("Position sizing","Position sizing","Position sizing"),("The 1% rule, used in the planner above","1% नियम, जो ऊपर के प्लानर में है","1% ਦਾ ਨਿਯਮ, ਜੋ ਉੱਪਰਲੇ planner ਵਿੱਚ ਹੈ"),
("Risk, reward and win rate","Risk, reward और win rate","Risk, reward ਤੇ win rate"),("Trading psychology","ट्रेडिंग साइकोलॉजी","Trading psychology"),("Fear, greed and revenge trading","डर, लालच और बदले की ट्रेडिंग","ਡਰ, ਲਾਲਚ ਤੇ ਬਦਲੇ ਦੀ trading"),
("Eight trading books, from ₹99","ट्रेडिंग की आठ किताबें, ₹99 से","Trading ਦੀਆਂ ਅੱਠ ਕਿਤਾਬਾਂ, ₹99 ਤੋਂ"),
("Read online in English, Hindi or Hinglish. Chapter 1 of every book is free, so you can try before you pay.","हिंदी, English या Hinglish में ऑनलाइन पढ़ें। हर किताब का चैप्टर 1 फ्री है, तो पहले पढ़कर देखें, फिर पेमेंट करें।","ਕਿਤਾਬਾਂ ਹਿੰਦੀ, English ਤੇ Hinglish ਵਿੱਚ ਹਨ। ਹਰ ਕਿਤਾਬ ਦਾ chapter 1 ਫ੍ਰੀ ਹੈ, ਤਾਂ ਪਹਿਲਾਂ ਪੜ੍ਹ ਕੇ ਦੇਖੋ, ਫਿਰ payment ਕਰੋ।"),
("See all books","सभी किताबें देखें","ਸਾਰੀਆਂ ਕਿਤਾਬਾਂ ਦੇਖੋ"),
("Pay once, keep access for life. Skill comes from reading and practice; no book can promise profit.","एक बार पेमेंट, लाइफ़टाइम एक्सेस। स्किल पढ़ने और प्रैक्टिस से आती है। कोई भी किताब मुनाफ़े का वादा नहीं कर सकती।","ਇੱਕ ਵਾਰ payment, lifetime access। Skill ਪੜ੍ਹਨ ਤੇ practice ਨਾਲ ਆਉਂਦੀ ਹੈ। ਕੋਈ ਵੀ ਕਿਤਾਬ profit ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰ ਸਕਦੀ।"),
("Buy the combo","कॉम्बो खरीदें","Combo ਖਰੀਦੋ"),("Get the pack","पैक खरीदें","Pack ਖਰੀਦੋ"),
("Write down every trade in your Trading Journal","हर ट्रेड अपने Trading Journal में लिखें","ਹਰ trade ਆਪਣੇ Trading Journal ਵਿੱਚ ਲਿਖੋ"),
("Net P&amp;L, win rate and a monthly calendar","Net P&amp;L, win rate और महीने का कैलेंडर","Net P&amp;L, win rate ਤੇ ਮਹੀਨੇ ਦਾ calendar"),
("See which mistakes cost you the most","देखें कौन सी गलती सबसे महँगी पड़ी","ਦੇਖੋ ਕਿਹੜੀ ਗਲਤੀ ਸਭ ਤੋਂ ਮਹਿੰਗੀ ਪਈ"),
("Opens on your phone and computer with one login","एक ही लॉगिन से फ़ोन और कंप्यूटर पर खुलता है","ਇੱਕੋ login ਨਾਲ phone ਤੇ computer 'ਤੇ ਖੁੱਲ੍ਹਦਾ ਹੈ"),
("See what is inside","देखें इसमें क्या-क्या है","ਦੇਖੋ ਇਸ ਵਿੱਚ ਕੀ-ਕੀ ਹੈ"),
("1 year","1 साल","1 ਸਾਲ"),("You save ₹189 on 12 monthly payments","हर महीने देने से ₹189 कम","ਹਰ ਮਹੀਨੇ ਦੇਣ ਨਾਲੋਂ ₹189 ਘੱਟ"),("Get 1 year","1 साल का लें","1 ਸਾਲ ਦਾ ਲਓ"),
("1 month","1 महीना","1 ਮਹੀਨਾ"),("To try it first","पहले आज़माने के लिए","ਪਹਿਲਾਂ ਅਜ਼ਮਾਉਣ ਲਈ"),("Get 1 month","1 महीने का लें","1 ਮਹੀਨੇ ਦਾ ਲਓ"),
("Pay by UPI. Nothing renews by itself.","UPI से पेमेंट। कुछ भी अपने आप रिन्यू नहीं होता।","UPI ਨਾਲ payment। ਕੁਝ ਵੀ ਆਪਣੇ ਆਪ renew ਨਹੀਂ ਹੁੰਦਾ।"),
("Work it out before you trade","ट्रेड से पहले हिसाब लगाएँ","Trade ਤੋਂ ਪਹਿਲਾਂ ਹਿਸਾਬ ਲਾਓ"),
("Position size","Position size","Position size"),("The right quantity for your risk","आपके रिस्क के हिसाब से सही quantity","ਤੁਹਾਡੇ risk ਦੇ ਹਿਸਾਬ ਨਾਲ ਸਹੀ quantity"),
("Brokerage and charges","ब्रोकरेज और चार्ज","Brokerage ਤੇ charges"),("Your real profit after all costs","सारे ख़र्च के बाद असली मुनाफ़ा","ਸਾਰੇ ਖ਼ਰਚਿਆਂ ਤੋਂ ਬਾਅਦ ਅਸਲੀ profit"),
("IV and Greeks","IV और Greeks","IV ਤੇ Greeks"),("Delta, theta and vega from the premium","प्रीमियम से delta, theta और vega","Premium ਤੋਂ delta, theta ਤੇ vega"),
("Put call ratio","Put call ratio","Put call ratio"),("Work it out from put and call OI","Put और call OI से खुद निकालें","Put ਤੇ call OI ਤੋਂ ਆਪ ਕੱਢੋ"),
("SIP calculator","SIP कैलकुलेटर","SIP calculator"),("Monthly, lump sum and step-up","मंथली, एकमुश्त और step-up","Monthly, lump sum ਤੇ step-up"),
("Holidays and expiry","छुट्टियाँ और एक्सपायरी","ਛੁੱਟੀਆਂ ਤੇ expiry"),("Is the market open today?","क्या आज मार्केट खुला है?","ਕੀ ਅੱਜ market ਖੁੱਲ੍ਹੀ ਹੈ?"),
("Chart practice game","चार्ट प्रैक्टिस गेम","Chart practice game"),("Read 10 made-up charts","10 बनाए हुए चार्ट पढ़ें","10 ਬਣਾਏ ਹੋਏ chart ਪੜ੍ਹੋ"),
("Trading journal","ट्रेडिंग जर्नल","Trading journal"),("See which mistakes cost you most. ₹49 a month or ₹399 a year","देखें कौन सी गलती सबसे महँगी पड़ी। ₹49 महीना या ₹399 साल","ਦੇਖੋ ਕਿਹੜੀ ਗਲਤੀ ਸਭ ਤੋਂ ਮਹਿੰਗੀ ਪਈ। ₹49 ਮਹੀਨਾ ਜਾਂ ₹399 ਸਾਲ"),
("See all tools","सभी टूल्स देखें","ਸਾਰੇ tools ਦੇਖੋ"),
("21 days of discipline","21 दिन का डिसिप्लिन चैलेंज","21 ਦਿਨਾਂ ਦਾ discipline challenge"),("One small task a day, about 10 minutes. You do not need to trade.","रोज़ एक छोटा काम, करीब 10 मिनट। ट्रेड करना ज़रूरी नहीं।","ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ, ਕਰੀਬ 10 ਮਿੰਟ। Trade ਕਰਨਾ ਜ਼ਰੂਰੀ ਨਹੀਂ।"),("Start day 1","पहला दिन शुरू करें","ਪਹਿਲਾ ਦਿਨ ਸ਼ੁਰੂ ਕਰੋ"),
("Taught by someone who has taken the losses too","सिखाने वाले ने खुद भी नुकसान झेला है","ਸਿਖਾਉਣ ਵਾਲੇ ਨੇ ਆਪ ਵੀ ਨੁਕਸਾਨ ਝੱਲਿਆ ਹੈ"),
("I have been trading and investing since 2012. In these years I have made profits, and I have also taken many losses. First I learned how the market works. Then I had to learn discipline, and that came from my own mistakes.","मैं 2012 से ट्रेडिंग और निवेश कर रहा हूँ। इतने सालों में मैंने मुनाफ़ा भी किया और नुकसान भी बहुत किया। पहले मार्केट को समझा, फिर अपनी गलतियों से अनुशासन सीखा। अब वही सब लोगों को सिखा रहा हूँ।","ਮੈਂ 2012 ਤੋਂ trading ਤੇ investing ਕਰ ਰਿਹਾ ਹਾਂ। ਇੰਨੇ ਸਾਲਾਂ ਵਿੱਚ ਮੈਂ ਮੁਨਾਫ਼ਾ ਵੀ ਕੀਤਾ ਤੇ ਨੁਕਸਾਨ ਵੀ ਬਹੁਤ ਕੀਤਾ। ਪਹਿਲਾਂ market ਨੂੰ ਸਮਝਿਆ, ਫਿਰ ਆਪਣੀਆਂ ਗ਼ਲਤੀਆਂ ਤੋਂ ਅਨੁਸ਼ਾਸਨ ਸਿੱਖਿਆ। ਹੁਣ ਉਹੀ ਸਭ ਲੋਕਾਂ ਨੂੰ ਸਿਖਾ ਰਿਹਾ ਹਾਂ।"),
("Sachin Grover, Mohali","Sachin Grover, मोहाली","Sachin Grover, ਮੋਹਾਲੀ"),
("YouTube in Hindi","YouTube, हिंदी","YouTube, ਹਿੰਦੀ"),("YouTube in Punjabi","YouTube, पंजाबी","YouTube, ਪੰਜਾਬੀ"),("Instagram in Hindi","Instagram, हिंदी","Instagram, ਹਿੰਦੀ"),("Instagram in Punjabi","Instagram, पंजाबी","Instagram, ਪੰਜਾਬੀ"),
("Questions people ask first","अक्सर पूछे जाने वाले सवाल","ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ"),
("Do you provide stock tips or trading calls?","क्या आप स्टॉक टिप्स या ट्रेडिंग कॉल देते हैं?","ਕੀ ਤੁਸੀਂ stock tips ਜਾਂ trading calls ਦਿੰਦੇ ਹੋ?"),
("No. Our courses, lessons and tools are for education only. We do not recommend buying or selling any security.","नहीं। हमारे कोर्स, लेसन और टूल्स सिर्फ़ शिक्षा के लिए हैं। हम किसी भी शेयर को खरीदने या बेचने की सलाह नहीं देते।","ਨਹੀਂ। ਸਾਡੇ courses, lessons ਤੇ tools ਸਿਰਫ਼ ਸਿੱਖਿਆ ਲਈ ਹਨ। ਅਸੀਂ ਕਿਸੇ ਵੀ share ਨੂੰ ਖਰੀਦਣ ਜਾਂ ਵੇਚਣ ਦੀ ਸਲਾਹ ਨਹੀਂ ਦਿੰਦੇ।"),
("I am a complete beginner. Is this for me?","मैं बिल्कुल नया हूँ। क्या यह मेरे लिए है?","ਮੈਂ ਬਿਲਕੁਲ ਨਵਾਂ ਹਾਂ। ਕੀ ਇਹ ਮੇਰੇ ਲਈ ਹੈ?"),
("Yes. Start with the free lessons and tools, then move to a course when you are ready.","हाँ। फ्री लेसन और टूल्स से शुरू करें, फिर जब तैयार हों तो कोर्स पर जाएँ।","ਹਾਂ। ਫ੍ਰੀ lessons ਤੇ tools ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ, ਫਿਰ ਜਦੋਂ ਤਿਆਰ ਹੋਵੋ ਤਾਂ course ਵੱਲ ਜਾਓ।"),
("Are the tools really free?","क्या टूल्स सच में फ्री हैं?","ਕੀ tools ਸੱਚਮੁੱਚ ਫ੍ਰੀ ਹਨ?"),
("Yes. There is no fee, and the calculators need no sign-up. What you enter in the tools is saved only on your own device.","हाँ। कोई फ़ीस नहीं, और कैलकुलेटर में कोई साइन-अप नहीं। टूल्स में आप जो डालते हैं, वो सिर्फ़ आपके अपने डिवाइस पर रहता है।","ਹਾਂ। ਕੋਈ fees ਨਹੀਂ, ਤੇ calculators ਵਿੱਚ ਕੋਈ sign-up ਨਹੀਂ। Tools ਵਿੱਚ ਤੁਸੀਂ ਜੋ ਭਰਦੇ ਹੋ, ਉਹ ਸਿਰਫ਼ ਤੁਹਾਡੇ ਆਪਣੇ device 'ਤੇ ਰਹਿੰਦਾ ਹੈ।"),
("When will the courses launch?","कोर्स कब शुरू होंगे?","Courses ਕਦੋਂ ਸ਼ੁਰੂ ਹੋਣਗੇ?"),
("Options Trading Foundations opens first. The date is not fixed yet. ","Options Trading Foundations सबसे पहले खुलेगा। तारीख़ अभी तय नहीं है। ","Options Trading Foundations ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਖੁੱਲ੍ਹੇਗਾ। ਤਾਰੀਖ਼ ਅਜੇ ਤੈਅ ਨਹੀਂ ਹੈ। "),
("Join the free waitlist","फ्री वेटलिस्ट में नाम लिखवाएँ","ਫ੍ਰੀ waitlist ਵਿੱਚ ਨਾਂ ਲਿਖਵਾਓ"),
(" and we will tell you the date and the final price before enrollment opens.","; एनरोलमेंट खुलने से पहले हम तारीख़ और फ़ाइनल कीमत बताएँगे।","; enrollment ਖੁੱਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ ਅਸੀਂ ਤਾਰੀਖ਼ ਤੇ final ਕੀਮਤ ਦੱਸਾਂਗੇ।"),
("What language are the lessons in?","लेसन किस भाषा में हैं?","Lessons ਕਿਹੜੀ ਭਾਸ਼ਾ ਵਿੱਚ ਹਨ?"),
("You can read all nine lessons in English, Hindi and Punjabi.","सभी 9 लेसन आप हिंदी, पंजाबी और English में पढ़ सकते हैं।","ਸਾਰੇ 9 ਫ੍ਰੀ lessons ਸੌਖੀ ਪੰਜਾਬੀ ਵਿੱਚ ਹਨ, ਨਾਲ trading ਦੇ English ਸ਼ਬਦ। Tools ਤੇ website ਦੇ ਬਾਕੀ pages ਹਿੰਦੀ ਤੇ English ਵਿੱਚ ਹਨ।"),
("Can I get a refund?","क्या रिफंड मिल सकता है?","ਕੀ refund ਮਿਲ ਸਕਦਾ ਹੈ?"),
("Trading Journal Premium (₹49 a month or ₹399 a year, by UPI) is non-refundable. For courses, once they open, refunds are possible within 7 days under the conditions in our ","Trading Journal Premium (₹49 महीना या ₹399 साल, UPI से) नॉन-रिफंडेबल है। कोर्स खुलने के बाद 7 दिन में रिफंड हो सकता है। शर्तें यहाँ पढ़ें: ","Trading Journal Premium (₹49 ਮਹੀਨਾ ਜਾਂ ₹399 ਸਾਲ, UPI ਨਾਲ) non-refundable ਹੈ। Courses ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ 7 ਦਿਨਾਂ ਵਿੱਚ refund ਹੋ ਸਕਦਾ ਹੈ। ਸ਼ਰਤਾਂ ਇੱਥੇ ਪੜ੍ਹੋ: "),
("Refund Policy","रिफंड पॉलिसी","Refund Policy"),
("Risk disclosure.","जोखिम की सूचना।","Risk ਦੀ ਸੂਚਨਾ।"),
(" Stock Market Guru Ji is not registered with SEBI as an investment adviser or research analyst. All content on this website and our channels is for educational purposes only and is not a recommendation to buy, sell or hold any security. Trading in securities and derivatives involves substantial risk of loss; according to a SEBI study, about 9 out of 10 individual traders in equity F&amp;O incurred net losses. Please consult a SEBI-registered adviser before investing.",
 " Stock Market Guru Ji, SEBI में investment adviser या research analyst के रूप में रजिस्टर्ड नहीं है। इस वेबसाइट और हमारे चैनलों का सारा कंटेंट सिर्फ़ शिक्षा के लिए है। यह किसी भी शेयर को खरीदने, बेचने या रखने की सलाह नहीं है। शेयर और डेरिवेटिव (F&amp;O) ट्रेडिंग में नुकसान का बड़ा जोखिम है; SEBI की एक स्टडी के अनुसार, equity F&amp;O में लगभग 10 में से 9 ट्रेडर्स को नुकसान हुआ। निवेश से पहले किसी SEBI-रजिस्टर्ड सलाहकार से सलाह लें।",
 " Stock Market Guru Ji, SEBI ਵਿੱਚ investment adviser ਜਾਂ research analyst ਵਜੋਂ registered ਨਹੀਂ ਹੈ। ਇਸ website ਤੇ ਸਾਡੇ channels ਦਾ ਸਾਰਾ content ਸਿਰਫ਼ ਸਿੱਖਿਆ ਲਈ ਹੈ। ਇਹ ਕਿਸੇ ਵੀ share ਨੂੰ ਖਰੀਦਣ, ਵੇਚਣ ਜਾਂ ਰੱਖਣ ਦੀ ਸਲਾਹ ਨਹੀਂ ਹੈ। Shares ਤੇ derivatives (F&amp;O) ਦੀ trading ਵਿੱਚ ਨੁਕਸਾਨ ਦਾ ਵੱਡਾ risk ਹੈ; SEBI ਦੀ ਇੱਕ study ਅਨੁਸਾਰ, equity F&amp;O ਵਿੱਚ ਲਗਭਗ 10 ਵਿੱਚੋਂ 9 traders ਨੂੰ ਨੁਕਸਾਨ ਹੋਇਆ। ਨਿਵੇਸ਼ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ SEBI-registered ਸਲਾਹਕਾਰ ਤੋਂ ਸਲਾਹ ਲਓ।"),
("Learn","सीखें","ਸਿੱਖੋ"),("Glossary","शब्दकोश","Glossary"),("Practise","प्रैक्टिस","Practice"),("Bubble game","बबल गेम","Bubble game"),("Community","कम्युनिटी","Community"),
("Contact","संपर्क","ਸੰਪਰਕ"),("About us","हमारे बारे में","ਸਾਡੇ ਬਾਰੇ"),("Contact us","संपर्क करें","ਸੰਪਰਕ ਕਰੋ"),
("Legal","कानूनी","ਕਾਨੂੰਨੀ"),("Terms of use","उपयोग की शर्तें","ਵਰਤੋਂ ਦੀਆਂ ਸ਼ਰਤਾਂ"),("Privacy policy","प्राइवेसी पॉलिसी","Privacy Policy"),("Refund policy","रिफंड पॉलिसी","Refund Policy"),("Disclaimer","डिस्क्लेमर","Disclaimer"),
("Stock Market Guru Ji, a brand of CMS Tech Services, Mohali. All rights reserved.","Stock Market Guru Ji, CMS Tech Services, मोहाली का ब्रांड। सर्वाधिकार सुरक्षित।","Stock Market Guru Ji, CMS Tech Services, ਮੋਹਾਲੀ ਦਾ brand। ਸਾਰੇ ਹੱਕ ਰਾਖਵੇਂ ਹਨ।"),
]
HOME_ATTR = [  # title and aria texts
('aria-label="Main"','aria-label="मुख्य मेन्यू"','aria-label="ਮੁੱਖ menu"'),
('aria-label="Risk planner"','aria-label="रिस्क प्लानर"','aria-label="Risk planner"'),
('placeholder="Other"','placeholder="अपना"','placeholder="ਆਪਣਾ"'),
('aria-label="Your own risk in %"','aria-label="अपना रिस्क, % में"','aria-label="ਆਪਣਾ risk, % ਵਿੱਚ"'),
('aria-label="Stop-loss price"','aria-label="Stop-loss भाव"','aria-label="Stop-loss ਭਾਅ"'),
('alt="Sachin Grover, who runs Stock Market Guru Ji"','alt="Sachin Grover, Stock Market Guru Ji"','alt="Sachin Grover, Stock Market Guru Ji"'),
]

HOME_KEEP = {"Nifty 50", "Bank Nifty", "Fin Nifty", "Midcap Nifty", "Nifty Next 50", "Sensex", "Bankex", "Stock Market", "Guru Ji", "2027", "infocmstech24@gmail.com"}
HOME_V = 6  # raise it when home.css or planner.js changes
_here = os.path.dirname(os.path.abspath(__file__))


def home_page(code):
    n = {"en": 0, "hi": 1, "pa": 2}[code]; W3 = lambda *t: t[n]; up = "" if code == "en" else "../"
    fn = os.path.join(OUT, "" if code == "en" else code, "index.html")
    old = open(fn, encoding="utf-8").read(); body = open(os.path.join(_here, "home.html"), encoding="utf-8").read().replace("{{LOTS}}", _lots.home_options()).replace("{{LOTM}}", _lots.MONTH[code])
    # texts
    words, used, left = {t[0].strip(): t[n] for t in HOME_T}, set(), set()
    def text(m):
        raw = m[1]; k = raw.strip()
        if k in words:
            used.add(k); new = words[k]
            return m[0] if code == "en" else ">" + (" " if raw[0] == " " and new[0] not in " ;" else "") + new + "<"
        if _re.search("[A-Za-z]{3}", k) and k not in HOME_KEEP and k[0] != "@" and "{{" not in k: left.add(k)
        return m[0]
    body = _re.sub(r">([^<>]+)<", text, body)
    assert not left and not set(words) - used, f"home.html and HOME_T differ. Without translation: {left}. Not on the page: {set(words) - used}"
    for a in HOME_ATTR:
        assert a[0] in body, a[0]
        body = body.replace(a[0], a[n])
    if code == "pa":  # Punjabi channels first, and say that some pages are in Hindi
        ch = _re.search(r'(<ul class="channels">\n)(.*\n)(.*\n)(.*\n)(.*\n)', body)
        body = body.replace(ch[0], ch[1] + ch[3] + ch[2] + ch[5] + ch[4])
        h = "Trade ਤੋਂ ਪਹਿਲਾਂ ਹਿਸਾਬ ਲਾਓ</h2>"; assert h in body
        body = body.replace(h, h + '<p class="sub">ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੁਝ pages ਅਜੇ ਹਿੰਦੀ ਵਿੱਚ ਹਨ।</p>')
    # parts made from the book data. homebooks.js reads #books[data-c], [data-h] b, .hbk-c p and .hbk-c a
    shelf = "".join(f'<li data-h="{b["n"]}"><a href="@/book{"-" + str(b["n"]) if b["n"] > 1 else ""}.html" data-book="{b["n"]}" data-full="{_full(b)}" data-t="{b["t"]}"><img src="@/img/books/s{b["n"]}.webp" width="464" height="656" alt="{b["t"]}" loading="lazy">{b["topic"]}<b>₹{b["price"]}</b></a></li>' for b in _shop)
    tiles = "".join(f"<li><b>{(ht if n else t).capitalize() if not n else ht}</b>{hp if n else p}</li>" for _, t, p, ht, hp in _hb.TILES)
    skills = (f'<div class="skills"><h3>{W3("Become a better-prepared trader", *["ज़्यादा तैयार ट्रेडर बनें"] * 2)}</h3><ul>{tiles}</ul></div>')
    if code == "pa": skills = _topa(skills)
    facts = W3(f"{_NCH} chapters, {_NPG} pages and {_hb.QUESTIONS} quiz questions in all.", f"कुल {_NCH} चैप्टर, {_NPG} पेज और {_hb.QUESTIONS} क्विज़ सवाल।", f"ਕੁੱਲ {_NCH} chapters, {_NPG} pages ਤੇ {_hb.QUESTIONS} quiz ਸਵਾਲ।")
    skills = skills.replace("</ul></div>", f'</ul><p class="facts">{facts}</p></div>')
    assert _sale.YEAR == 399 and 12 * 49 - _sale.YEAR == 189, "The year of the journal: change its price in home.html and above too"
    cb, al, pk, was = (_sale.rs(x) for x in (_sale.COMBO, _sale.ALL, _sale.SALE, _sale.PACK)); nm, till = _sale.NAME[n], _sale.TILL[n]
    combo = _sale.both(W3(f"<b>{cb}</b> for all eight, instead of {al}", f"<b>{cb}</b> में सभी आठ, अलग-अलग {al}", f"<b>{cb}</b> ਵਿੱਚ ਸਾਰੀਆਂ ਅੱਠ, ਵੱਖ-ਵੱਖ {al}"),
                       W3(f"<b>{pk}</b> for all eight and the Trading Journal for 1 year, instead of <s>{was}</s>. {nm}, {till}", f"<b>{pk}</b> में सभी आठ किताबें और 1 साल का Trading Journal, पहले <s>{was}</s>। {nm}, {till}", f"<b>{pk}</b> ਵਿੱਚ ਸਾਰੀਆਂ ਅੱਠ ਕਿਤਾਬਾਂ ਤੇ 1 ਸਾਲ ਦਾ Trading Journal, ਪਹਿਲਾਂ <s>{was}</s>। {nm}, {till}"))
    # the band on top while the sale is on; homebooks.js hides it from members who have the books
    flake = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2v20M3.3 7l17.4 10M20.700 7L3.300 17M9.500 3.500L12 6l2.500-2.500M9.500 20.500L12 18l2.500 2.500M3 10.500l3.400-.900L5.500 6M21 13.500l-3.400.900.900 3.600M5.500 18l.900-3.600L3 13.500M18.500 6l-.900 3.600 3.400.900"/></svg>'
    band = f'''<a class="sale ny1" id="sale" href="@/pack.html"><div class="wrap">{flake}<p><b>{nm}</b> {W3("8 books + Trading Journal for 1 year", "8 किताबें + 1 साल का Trading Journal", "8 ਕਿਤਾਬਾਂ + 1 ਸਾਲ ਦਾ Trading Journal")}</p><p class="pr"><s>{was}</s> <b>{pk}</b> <small>{till}</small></p><span class="button gold">{W3("Get the pack", "पैक खरीदें", "Pack ਖਰੀਦੋ")}</span></div></a>'''
    names = {"en": ("English", "index.html"), "hi": ("हिंदी", "hi/"), "pa": ("ਪੰਜਾਬੀ", "pa/")}
    langs = '<span class="langs">' + "".join(f'<a class="langbtn" href="{up}{names[l][1]}" hreflang="{l}" lang="{l}" data-lang="{l}">{names[l][0]}</a>' for l in names if l != code) + "</span>"
    for k, v in {"SHELF": f'<ul class="shelf">{shelf}</ul>', "DATA": _json.dumps(_sale.DATA), "COMBO": combo, "SALE": band, "SKILLS": skills, "LANGS": langs}.items():
        assert "{{" + k + "}}" in body, k
        body = body.replace("{{" + k + "}}", v)
    # links: @/ is the site. A Hindi or Punjabi page links to its own language, then to Hindi, then to English.
    def link(m):
        f = m[2]
        if m[1] == "href" and f == "index.html": return f'href="{"index.html" if code == "en" else "./"}"'
        if code != "en" and m[1] == "href":
            for l in ("pa", "hi") if code == "pa" else ("hi",):
                if os.path.exists(os.path.join(OUT, l, f)): return f'href="{"" if l == code else "../" + l + "/"}{f}{m[3]}"'
        assert os.path.exists(os.path.join(OUT, f)), f
        return f'{m[1]}="{up}{f}{m[3]}"'
    body = _re.sub(r'(href|src)="@/([^"#]*)([^"]*)"', link, body); assert "@/" not in body and "{{" not in body
    # head: as page() made it, with the home page styles
    head = old.split("<body>", 1)[0]
    fam = {"en": "", "hi": "&family=Anek+Devanagari:wdth,wght@75..125,400..800", "pa": "&family=Anek+Gurmukhi:wdth,wght@75..125,400..800"}[code]
    css = (f'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
           f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anek+Latin:wdth,wght@75..125,400..800{fam}&display=swap">\n'
           f'<link rel="stylesheet" href="{up}assets/booklang.css?v=3">\n<link rel="stylesheet" href="{up}assets/home.css?v={HOME_V}">')
    head, c = _re.subn(r'<link rel="stylesheet" href="[^"]*assets/site\.css[^"]*">', lambda m: css, head); assert c == 1
    head = head.replace('name="theme-color" content="#0b1b33"', 'name="theme-color" content="#e3efe5"').replace("<html ", '<html data-chat="small" ', 1)
    tail = _re.search(r'<script src="[^"]*assets/site\.js.*', old, _re.S)[0]
    assert "chat.js?v=5" in tail and "homebooks.js" in tail and "booklang.js" in tail
    open(fn, "w", encoding="utf-8", newline="\n").write(head + "<body>\n" + body + f'<script src="{up}assets/planner.js?v={HOME_V}"></script>\n' + tail)


for _c in ("en", "hi", "pa"): home_page(_c)
