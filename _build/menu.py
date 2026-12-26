"""The top menu: eight tabs, each with a list of what is inside (opens on mouse over, or with the arrow button).

Items are (link, English, Hindi). A plain (None, English, Hindi) is a line of text, not a link.
"""
import sale as _sale
J = "https://journal.stockmarketguruji.co.in/"

# (page, key, English, Hindi, columns); a column is (English heading, Hindi heading, items, extra class)
MENU = [
    ("index.html", "Home", "Home", "होम", []),
    ("tools.html", "Trading Tools", "Trading Tools", "ट्रेडिंग टूल्स", [
        ("Calculators", "कैलकुलेटर", [
            (J + "#pos", "Position size", "पोज़िशन साइज़"), (J + "#rr", "Risk : reward", "रिस्क : रिवॉर्ड"), (J + "#opt", "Option P&amp;L", "ऑप्शन P&amp;L"),
            ("iv-calculator.html", "IV and Greeks", "IV और Greeks"), ("brokerage.html", "Brokerage and charges", "ब्रोकरेज और चार्ज"), ("sip.html", "SIP, lump sum, step-up", "SIP, एकमुश्त, स्टेप-अप")], ""),
        ("Analysis", "एनालिसिस", [
            (J + "#scr", "Stock screener", "स्टॉक स्क्रीनर"), (J + "#piv", "Pivot points and CPR", "पिवट पॉइंट और CPR"), (J + "#fib", "Fibonacci levels", "फिबोनाची लेवल"),
            (J + "#em", "Expected move", "Expected move"), (J + "#atr", "ATR stop loss", "ATR स्टॉप लॉस"), (J + "#pcr", "Put Call Ratio (PCR)", "Put Call Ratio (PCR)")], ""),
        ("More", "और भी", [
            ("market-recap.html", "Daily market recap", "रोज़ का मार्केट रीकैप"), ("holidays.html", "Holidays and expiry", "छुट्टियाँ और एक्सपायरी"), ("glossary.html", "Glossary A to Z", "शब्दावली A से Z"),
            ("game.html", "Market Bubble Pop game", "Market Bubble Pop गेम"), ("tools.html", "See all tools →", "सभी टूल्स देखें →")], "")]),
    ("paper-trading.html", "Paper Trading", "Paper Trading", "पेपर ट्रेडिंग", [
        ("What is inside", "अंदर क्या है", [
            (None, "₹1 lakh of virtual money", "₹1 लाख वर्चुअल पैसा"), (None, "Stocks, options and F&amp;O margin", "शेयर, ऑप्शन और F&amp;O मार्जिन"), (None, "Charts with drawing tools", "ड्रॉइंग टूल वाले चार्ट"),
            (None, "Option chain and scalper", "ऑप्शन चेन और स्कैल्पर"), (None, "Replay of past market days", "पुराने मार्केट दिनों का रीप्ले"), ("paper-trading.html", "Start practising →", "प्रैक्टिस शुरू करें →")], "")]),
    ("journal.html", "Trading Journal", "Trading Journal", "ट्रेडिंग जर्नल", [
        ("Premium, ₹49 a month", "Premium, ₹49 महीना", [
            ("journal.html", "What you get", "क्या मिलेगा"), ("journal.html#pay", "Plans and payment", "प्लान और पेमेंट"), ("journal.html#your-data", "Is my data safe?", "क्या मेरा डेटा सुरक्षित है?"),
            (J + "#add", "Already a member? Open it →", "मेंबर हैं? जर्नल खोलें →")], "nop"),
        ("My journal", "मेरा जर्नल", [
            (J + "#add", "Add a trade", "ट्रेड जोड़ें"), (J + "#list", "My trades", "मेरे ट्रेड"), (J + "#stats", "My reports", "मेरी रिपोर्ट"),
            ("account.html", "My Premium and devices", "मेरा Premium और डिवाइस")], "yep")]),
    ("learn.html", "Free Learning", "Free Learning", "फ्री लर्निंग", [
        ("Basics", "शुरुआत", [
            ("what-is-stock-market.html", "What is the stock market?", "शेयर मार्केट क्या है?"), ("order-types.html", "Order types", "ऑर्डर के प्रकार"), ("candlestick.html", "Reading a candlestick", "कैंडलस्टिक पढ़ना"),
            ("support-resistance.html", "Support and resistance", "सपोर्ट और रेजिस्टेंस"), ("glossary.html", "Glossary A to Z", "शब्दावली A से Z")], ""),
        ("Options and risk", "ऑप्शन और रिस्क", [
            ("call-put-options.html", "Call and put options", "कॉल और पुट ऑप्शन"), ("lot-size-premium.html", "Lot size and premium", "लॉट साइज़ और प्रीमियम"), ("position-sizing.html", "Position sizing", "पोज़िशन साइज़िंग"),
            ("risk-reward.html", "Risk : reward and win rate", "रिस्क : रिवॉर्ड और विन रेट"), ("trading-psychology.html", "Trading psychology", "ट्रेडिंग साइकोलॉजी")], "")]),
    ("courses.html", "Courses", "Courses", "कोर्स", [
        ("Courses", "कोर्स", [("courses.html", "About our courses", "हमारे कोर्स के बारे में"), ("courses.html#waitlist", "Join the waitlist", "वेटलिस्ट में जुड़ें"), ("learn.html", "Start with free lessons →", "फ्री लेसन से शुरू करें →")], "")]),
    ("books.html", "Books", "Books", "किताबें", [
        ("8 trading books", "ट्रेडिंग की 8 किताबें", [("books.html", "All 8 books, from ₹99", "सभी 8 किताबें, ₹99 से"), ("combo.html", f"Combo: all 8 for {_sale.price}", f"कॉम्बो: सभी 8 सिर्फ़ {_sale.price} में"), ("book.html", "Start here: Book 1", "यहाँ से शुरू करें: Book 1"), ("book.html#1", "Read chapter 1 free →", "चैप्टर 1 फ्री पढ़ें →")], "")]),
    (None, "More", "More", "और", [
        ("Stock Market Guru Ji", "Stock Market Guru Ji", [
            ("index.html#about", "About us", "हमारे बारे में"), ("community.html", "Community", "कम्युनिटी"), ("contact.html", "Contact", "संपर्क"), ("policies.html", "Policies", "पॉलिसी")], "")]),
]
UNDER = {"SIP Calculator": "Trading Tools", "Community": "More", "About": "More", "Contact": "More"}
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'


def menu_html(active, hi, link):
    active, out = UNDER.get(active, active), []
    for page, key, en, hn, cols in MENU:
        name, on = hn if hi else en, key == active
        cur = ' aria-current="page"' if on else ""
        say = f"{name}: सूची दिखाएँ" if hi else f"{name}: show the list"
        if page and cols: head = f'<a class="ma" href="{link(page)}"{cur}>{name}</a><button class="mx" type="button" aria-expanded="false" aria-label="{say}">{ARROW}</button>'
        elif page: head = f'<a class="ma" href="{link(page)}"{cur}>{name}</a>'
        else: head = f'<button class="ma mx" type="button" aria-expanded="false">{name}{ARROW}</button>'
        body = ""
        for h_en, h_hi, items, cls in cols:
            rows = "".join(f'<a href="{link(h)}"{" class=go" if a.endswith("→") else ""}>{b if hi else a}</a>' if h else f"<span>{b if hi else a}</span>" for h, a, b in items)
            body += f'<div class="mc{" " + cls if cls else ""}"><b>{h_hi if hi else h_en}</b>{rows}</div>'
        out.append(f'<div class="mi{" on" if on else ""}{" hot" if key == "Books" else ""}">{head}{f"<div class=mp><div>{body}</div></div>" if body else ""}</div>')
    return "".join(out)
