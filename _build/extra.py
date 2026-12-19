# Market Recap (end of day) and the A–Z Glossary, in English and Hindi.
# Run from build_site.py with exec(), after hi.py / hi2.py.
HI_PAGES.update({"market-recap.html", "glossary.html"})

# ---------------- DAILY MARKET RECAP ----------------
RECAP_CSS = """<style>
.rc-date{display:inline-flex;align-items:center;gap:8px;background:#ecfdf5;color:#065f46;border:1px solid #a7f3d0;border-radius:999px;padding:6px 14px;font-weight:700;font-size:14px}
.rc-idx{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:18px}
.rc-idx .card{padding:18px}.rc-idx small{display:block;color:var(--muted);font-weight:700;font-size:12.5px;letter-spacing:.04em}
.rc-idx b{display:block;font-size:24px;color:var(--navy);margin:4px 0 2px}.up{color:#15803d !important}.dn{color:#b91c1c !important}
.rc-idx span{font-weight:800;font-size:14.5px}
.rc-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px}
.rc-tbl{width:100%;border-collapse:collapse;font-size:14.5px}.rc-tbl td{padding:9px 6px;border-top:1px solid var(--line)}.rc-tbl tr:first-child td{border-top:0}
.rc-tbl td:nth-child(2),.rc-tbl td:nth-child(3){text-align:right;white-space:nowrap}.rc-tbl small{display:block;color:var(--muted);font-size:12px}
.rc-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 6px}.rc-h h3{margin:0;font-size:17px;color:var(--navy)}
.rc-bar{display:flex;height:14px;border-radius:999px;overflow:hidden;background:#e2e8f0;margin:10px 0 8px}.rc-bar i{display:block;height:100%}
.rc-leg{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;font-weight:700}
.rc-note{color:var(--muted);font-size:13.5px}
.rc-pcr{display:grid;grid-template-columns:1fr 1fr;gap:12px}.rc-pcr div{background:var(--soft);border-radius:12px;padding:12px}
.rc-pcr small{color:var(--muted);font-weight:700;font-size:12px;display:block}.rc-pcr b{font-size:20px;color:var(--navy)}
@media (max-width:860px){.rc-idx{grid-template-columns:1fr 1fr}.rc-grid{grid-template-columns:minmax(0,1fr)}}
</style>"""

def recap_body(hi):
    T = (lambda e, h: h) if hi else (lambda e, h: e)
    return phead(T("Daily Market Recap", "डेली मार्केट रिकैप"), T("Today's market recap (end of day)", "आज का मार्केट रिकैप (दिन के अंत का)"),
                 T("How NIFTY, BANKNIFTY and the broader market closed: top gainers and losers, market breadth, stocks near their 52-week high or low, and PCR. Updated every weekday evening.",
                   "NIFTY, BANKNIFTY और पूरा मार्केट कैसे बंद हुआ: टॉप गेनर और लूज़र, मार्केट ब्रेड्थ, 52-week high या low के पास वाले स्टॉक, और PCR। हर कार्यदिवस की शाम अपडेट।"),
                 T("Market Recap", "मार्केट रिकैप"), hi=hi) + RECAP_CSS + f"""
<section style="padding-top:34px">
  <div class="wrap">
    <span class="rc-date" id="rcDate">{T("Loading…", "लोड हो रहा है…")}</span>
    <div class="rc-idx" id="rcIdx"></div>
  </div>
</section>
<section style="padding-top:10px">
  <div class="wrap rc-grid">
    <div class="card"><div class="rc-h"><h3>{T("Top NIFTY 50 gainers", "NIFTY 50 के टॉप गेनर")}</h3></div><table class="rc-tbl"><tbody id="rcGain"></tbody></table></div>
    <div class="card"><div class="rc-h"><h3>{T("Top NIFTY 50 losers", "NIFTY 50 के टॉप लूज़र")}</h3></div><table class="rc-tbl"><tbody id="rcLose"></tbody></table></div>
    <div class="card"><div class="rc-h"><h3>{T("Market breadth (NIFTY 500)", "मार्केट ब्रेड्थ (NIFTY 500)")}</h3></div>
      <div class="rc-bar" id="rcBar"></div><div class="rc-leg" id="rcLeg"></div>
      <p class="rc-note" style="margin:10px 0 0">{T("How many NIFTY 500 stocks closed up, down or flat. More stocks up than down means the rise was broad, not just a few big names.",
        "NIFTY 500 के कितने स्टॉक ऊपर, नीचे या बराबर बंद हुए। नीचे से ज़्यादा ऊपर वाले स्टॉक का मतलब है कि तेज़ी कुछ बड़े नामों तक सीमित नहीं थी।")}</p></div>
    <div class="card"><div class="rc-h"><h3>{T("Put Call Ratio (PCR)", "Put Call Ratio (PCR)")}</h3><a class="more" href="{J}#pcr">{T("Open PCR tool →", "PCR टूल खोलें →")}</a></div>
      <div class="rc-pcr" id="rcPcr"></div>
      <p class="rc-note" style="margin:10px 0 0">{T("Total put open interest divided by call open interest, from the end-of-day F&amp;O file. It shows positioning; it does not predict the next move.",
        "End-of-day F&amp;O फ़ाइल से कुल put open interest ÷ call open interest। यह पोज़िशनिंग दिखाता है; अगली चाल नहीं बताता।")}</p></div>
    <div class="card"><div class="rc-h"><h3>{T("Biggest volume spikes (NIFTY 500)", "सबसे बड़े वॉल्यूम स्पाइक (NIFTY 500)")}</h3></div><table class="rc-tbl"><tbody id="rcVol"></tbody></table></div>
    <div class="card"><div class="rc-h"><h3>{T("Near 52-week high / low (NIFTY 500)", "52-week high / low के पास (NIFTY 500)")}</h3></div><table class="rc-tbl"><tbody id="rc52"></tbody></table></div>
  </div>
  <div class="wrap" style="margin-top:22px">
    <p class="rc-note">{T("End-of-day data from NSE's public daily files, built automatically every weekday evening (around 7:30 PM IST). Not live, and it can be delayed or contain errors. Index values are the closing values in NSE's F&amp;O file. For education only: this is not a recommendation to buy or sell anything.",
      "NSE की सार्वजनिक daily files से end-of-day डेटा, हर कार्यदिवस की शाम (लगभग 7:30 PM IST) अपने आप बनता है। यह लाइव नहीं है, इसमें देरी या गलती हो सकती है। इंडेक्स की वैल्यू NSE की F&amp;O फ़ाइल से closing वैल्यू हैं। सिर्फ़ शिक्षा के लिए: यह कुछ भी खरीदने या बेचने की सलाह नहीं है।")}
      <a href="{J}#scr">{T("Explore all stocks in the free screener →", "फ्री स्क्रीनर में सभी स्टॉक देखें →")}</a></p>
  </div>
</section>
""" + r"""<script>
(() => {
  const HI = document.documentElement.lang === "hi", $ = id => document.getElementById(id);
  const RAW = "https://raw.githubusercontent.com/sachingrover07/trading-journal/screener-data/";
  const t = "?t=" + Math.floor(Date.now() / 600000);
  const n2 = v => v.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const pc = v => (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(2) + "%";
  const cls = v => v > 0 ? "up" : v < 0 ? "dn" : "";
  const day = s => new Date(s + "T00:00:00Z").toLocaleDateString(HI ? "hi-IN" : "en-IN", { timeZone: "UTC", weekday: "long", day: "numeric", month: "long", year: "numeric" });
  const fail = () => { $("rcDate").textContent = HI ? "डेटा अभी लोड नहीं हो पाया। थोड़ी देर बाद फिर देखें।" : "Could not load the data right now. Please try again later."; };
  Promise.all([fetch(RAW + "screener.json" + t).then(r => r.json()), fetch(RAW + "pcr.json" + t).then(r => r.json()).catch(() => null)]).then(([S, P]) => {
    const C = {}; S.cols.forEach((c, i) => C[c] = i);
    const rows = S.rows, n50 = rows.filter(r => r[C.idx] === 2), n500 = rows.filter(r => r[C.idx] >= 1);
    $("rcDate").textContent = "📅 " + (HI ? "दिन के अंत का डेटा: " : "End-of-day data for ") + day(S.asof);
    // index cards from the F&O file (close and change from the day before)
    if (P && P.idx) {
      $("rcIdx").innerHTML = ["NIFTY", "BANKNIFTY", "FINNIFTY", "MIDCPNIFTY"].filter(k => P.idx[k]).map(k => {
        const x = P.idx[k], h = x.hist || [], last = h[h.length - 1] || [], prev = last[0] === P.asof ? (h.length > 1 ? h[h.length - 2][3] : null) : last[3], ch = prev ? (x.spot - prev) / prev * 100 : 0, pts = prev ? x.spot - prev : 0;
        return '<div class="card"><small>' + k + '</small><b>' + n2(x.spot) + '</b><span class="' + cls(ch) + '">' + (pts > 0 ? "+" : pts < 0 ? "−" : "") + n2(Math.abs(pts)) + " (" + pc(ch) + ")</span></div>";
      }).join("");
      $("rcPcr").innerHTML = ["NIFTY", "BANKNIFTY"].filter(k => P.idx[k]).map(k => '<div><small>' + k + " PCR</small><b>" + P.idx[k].pcr.toFixed(2) + "</b><small>" + (HI ? "Max pain: " : "Max pain: ") + P.idx[k].max_pain + "</small></div>").join("");
    }
    const line = (r, right, sub) => "<tr><td><b>" + r[C.sym] + "</b><small>" + r[C.name].replace(/ Limited$/, "") + "</small></td><td>₹" + n2(r[C.close]) + "</td><td class='" + (sub ? "" : cls(r[C.chg])) + "'>" + right + "</td></tr>";
    const by = (arr, k, dir) => arr.slice().sort((a, b) => dir * (b[C[k]] - a[C[k]]));
    $("rcGain").innerHTML = by(n50, "chg", 1).slice(0, 5).map(r => line(r, pc(r[C.chg]))).join("");
    $("rcLose").innerHTML = by(n50, "chg", -1).slice(0, 5).map(r => line(r, pc(r[C.chg]))).join("");
    const up = n500.filter(r => r[C.chg] > 0).length, dn = n500.filter(r => r[C.chg] < 0).length, fl = n500.length - up - dn, tot = n500.length || 1;
    $("rcBar").innerHTML = '<i style="width:' + up / tot * 100 + '%;background:#22c55e"></i><i style="width:' + fl / tot * 100 + '%;background:#cbd5e1"></i><i style="width:' + dn / tot * 100 + '%;background:#ef4444"></i>';
    $("rcLeg").innerHTML = '<span class="up">▲ ' + up + (HI ? " ऊपर" : " up") + '</span><span class="dn">▼ ' + dn + (HI ? " नीचे" : " down") + "</span><span>■ " + fl + (HI ? " बराबर" : " flat") + "</span>";
    $("rcVol").innerHTML = by(n500.filter(r => r[C.volx]), "volx", 1).slice(0, 5).map(r => line(r, r[C.volx].toFixed(1) + "× <small>" + pc(r[C.chg]) + "</small>", true)).join("");
    const hi52 = n500.filter(r => r[C.from_hi] >= -1).sort((a, b) => b[C.from_hi] - a[C.from_hi]), lo52 = n500.filter(r => r[C.from_lo] <= 1).sort((a, b) => a[C.from_lo] - b[C.from_lo]);
    const L = (arr, lab) => arr.slice(0, 4).map(r => line(r, lab, true)).join("");
    $("rc52").innerHTML = (hi52.length || lo52.length)
      ? L(hi52, '<span class="up">' + (HI ? "52W high के पास" : "near 52W high") + "</span>") + L(lo52, '<span class="dn">' + (HI ? "52W low के पास" : "near 52W low") + "</span>")
        + "<tr><td colspan='3'><small>" + (HI ? `कुल: ${hi52.length} स्टॉक 52-week high से 1% के अंदर, ${lo52.length} स्टॉक 52-week low से 1% के अंदर।` : `In all: ${hi52.length} stocks within 1% of their 52-week high, ${lo52.length} within 1% of their 52-week low.`) + "</small></td></tr>"
      : "<tr><td>" + (HI ? "आज कोई स्टॉक 52-week high या low के 1% के अंदर नहीं।" : "No stock closed within 1% of its 52-week high or low today.") + "</td></tr>";
  }).catch(fail);
})();
</script>"""

page("market-recap.html", "Daily Stock Market Recap Today: NIFTY, BANKNIFTY Close, Top Gainers & Losers | Stock Market Guru Ji",
     "Today's stock market recap (end of day): NIFTY and BANKNIFTY close, top NIFTY 50 gainers and losers, market breadth, 52-week highs and lows, volume spikes and PCR. Free, updated every weekday.",
     recap_body(False), "Trading Tools")
page("market-recap.html", "आज का शेयर मार्केट रिकैप – Aaj market kaisa raha, NIFTY close, टॉप गेनर लूज़र | Stock Market Guru Ji",
     "आज शेयर मार्केट कैसा रहा: NIFTY और BANKNIFTY का close, NIFTY 50 के टॉप गेनर और लूज़र, मार्केट ब्रेड्थ, 52-week high/low और PCR। हर कार्यदिवस अपडेट।",
     recap_body(True), "Trading Tools", lang="hi")

# ---------------- A–Z GLOSSARY ----------------
# (term, English meaning, Hindi meaning). Keep meanings short, factual and education only.
GLOSS = [
 ("52-week high / low", "The highest and lowest price of a stock in the last one year.", "पिछले एक साल में किसी स्टॉक का सबसे ऊँचा और सबसे निचला भाव।"),
 ("AMC (Asset Management Company)", "A company that runs mutual fund schemes and invests the money on behalf of investors.", "वो कंपनी जो म्यूचुअल फ़ंड स्कीम चलाती है और निवेशकों की तरफ़ से पैसा लगाती है।"),
 ("Annual report", "A yearly document from a company with its results, balance sheet and business updates.", "कंपनी का सालाना दस्तावेज़, जिसमें नतीजे, बैलेंस शीट और बिज़नेस की जानकारी होती है।"),
 ("Arbitrage", "Buying in one place and selling in another at the same time to gain from a small price difference.", "एक जगह खरीदकर उसी समय दूसरी जगह बेचना, ताकि भाव के छोटे फ़र्क से फ़ायदा हो।"),
 ("ATM (At The Money)", "An option whose strike price is closest to the current price of the underlying.", "वो ऑप्शन जिसकी strike मौजूदा भाव के सबसे क़रीब हो।"),
 ("ATR (Average True Range)", "An indicator that shows how much a price usually moves in a day. Used to set stop losses.", "इंडिकेटर जो बताता है कि भाव आमतौर पर एक दिन में कितना चलता है। stop loss तय करने में काम आता है।"),
 ("Averaging down", "Buying more of a stock after its price falls, to lower the average buying price. Risky if the fall continues.", "भाव गिरने के बाद और शेयर खरीदना ताकि औसत खरीद भाव कम हो। गिरावट जारी रहे तो जोखिम भरा।"),
 ("Bear market", "A period when prices fall for a long time, often 20% or more from the top.", "वो दौर जब भाव लंबे समय तक गिरते हैं, अक्सर ऊपर से 20% या ज़्यादा।"),
 ("Beta", "How much a stock moves compared with the market. Beta above 1 means it usually moves more than the index.", "स्टॉक मार्केट के मुकाबले कितना चलता है। 1 से ज़्यादा beta का मतलब इंडेक्स से ज़्यादा चाल।"),
 ("Bid and ask", "Bid is the highest price buyers are offering; ask is the lowest price sellers want.", "Bid = खरीदारों का सबसे ऊँचा भाव; Ask = बेचने वालों का सबसे कम भाव।"),
 ("Blue chip", "A large, well-known and financially strong company.", "बड़ी, जानी-मानी और आर्थिक रूप से मज़बूत कंपनी।"),
 ("Bonus shares", "Free extra shares a company gives to its shareholders. The total value of your holding stays the same.", "कंपनी शेयरधारकों को मुफ़्त अतिरिक्त शेयर देती है। आपकी कुल होल्डिंग की वैल्यू वही रहती है।"),
 ("Book value", "A company's assets minus its liabilities, as shown in its books.", "कंपनी की संपत्ति में से देनदारियाँ घटाकर बची वैल्यू, जैसा खातों में दिखे।"),
 ("Breakout", "When the price moves clearly above resistance or below support.", "जब भाव resistance से साफ़ ऊपर या support से साफ़ नीचे निकल जाए।"),
 ("Broker", "A SEBI-registered firm through which you buy and sell shares.", "SEBI-रजिस्टर्ड फ़र्म जिसके ज़रिए आप शेयर खरीदते-बेचते हैं।"),
 ("BTST (Buy Today Sell Tomorrow)", "Buying shares today and selling them the next trading day, before they reach your demat.", "आज शेयर खरीदकर अगले ट्रेडिंग दिन बेचना, Demat में आने से पहले।"),
 ("Bull market", "A period when prices rise for a long time.", "वो दौर जब भाव लंबे समय तक बढ़ते हैं।"),
 ("Call option (CE)", "An option that gains value when the price of the underlying goes up.", "ऑप्शन जिसकी वैल्यू underlying का भाव बढ़ने पर बढ़ती है।"),
 ("Candlestick", "A chart bar that shows the open, high, low and close of a time period.", "चार्ट की कैंडल जो एक समय का open, high, low और close दिखाती है।"),
 ("CAGR", "Compound Annual Growth Rate: the average yearly growth rate over several years.", "Compound Annual Growth Rate: कई सालों में औसत सालाना बढ़त की दर।"),
 ("Circuit (upper / lower)", "The daily limit beyond which a stock's price cannot move on that day.", "रोज़ की सीमा जिसके आगे उस दिन स्टॉक का भाव नहीं जा सकता।"),
 ("Compounding", "Earning returns on your earlier returns, so money grows faster over time.", "पहले के रिटर्न पर भी रिटर्न मिलना, जिससे समय के साथ पैसा तेज़ी से बढ़ता है।"),
 ("Contract note", "The document your broker sends after each trading day with your trades and all charges.", "हर ट्रेडिंग दिन के बाद ब्रोकर का भेजा दस्तावेज़, जिसमें आपके ट्रेड और सारे चार्ज होते हैं।"),
 ("CPR (Central Pivot Range)", "Three levels made from yesterday's high, low and close, watched as support and resistance.", "कल के high, low और close से बने तीन लेवल, जिन्हें support और resistance की तरह देखा जाता है।"),
 ("Delivery trade", "Buying shares and holding them in your demat beyond the same day.", "शेयर खरीदकर उसी दिन के बाद भी Demat में रखना।"),
 ("Delivery percentage", "The share of the day's traded quantity that was actually taken into demat accounts.", "दिन में ट्रेड हुई quantity का वो हिस्सा जो सच में Demat में गया।"),
 ("Delta", "How much an option's premium changes for a ₹1 move in the underlying.", "Underlying में ₹1 की चाल पर ऑप्शन का प्रीमियम कितना बदलता है।"),
 ("Demat account", "An account that holds your shares in electronic form.", "वो अकाउंट जिसमें आपके शेयर इलेक्ट्रॉनिक रूप में रहते हैं।"),
 ("Derivative", "A contract whose value comes from something else, like an index or a stock. Futures and options are derivatives.", "कॉन्ट्रैक्ट जिसकी वैल्यू किसी और चीज़ (इंडेक्स या स्टॉक) से आती है। Futures और options डेरिवेटिव हैं।"),
 ("Diversification", "Spreading money across different investments to lower risk.", "जोखिम कम करने के लिए पैसा अलग-अलग जगह बाँटकर लगाना।"),
 ("Dividend", "A part of the company's profit paid to shareholders.", "कंपनी के मुनाफ़े का वो हिस्सा जो शेयरधारकों को मिलता है।"),
 ("DMA (Daily Moving Average)", "The average closing price over a set number of days, for example the 200 DMA.", "तय दिनों का औसत closing भाव, जैसे 200 DMA।"),
 ("DP charge", "A fee charged when you sell shares from your demat account.", "Demat से शेयर बेचने पर लगने वाली फ़ीस।"),
 ("EPS (Earnings Per Share)", "A company's net profit divided by its number of shares.", "कंपनी का शुद्ध मुनाफ़ा ÷ कुल शेयरों की संख्या।"),
 ("Equity", "Ownership in a company, held as shares.", "कंपनी में हिस्सेदारी, जो शेयर के रूप में होती है।"),
 ("ETF (Exchange Traded Fund)", "A fund that trades on the exchange like a share and usually tracks an index.", "फ़ंड जो शेयर की तरह एक्सचेंज पर ट्रेड होता है और आमतौर पर किसी इंडेक्स को ट्रैक करता है।"),
 ("Ex-dividend date", "From this date, a buyer of the share does not get the declared dividend.", "इस तारीख़ से शेयर खरीदने वाले को घोषित डिविडेंड नहीं मिलता।"),
 ("Expiry", "The last day a futures or options contract is valid.", "वो आख़िरी दिन जब तक futures या options कॉन्ट्रैक्ट मान्य है।"),
 ("F&O (Futures and Options)", "The derivatives segment of the market.", "मार्केट का डेरिवेटिव सेगमेंट।"),
 ("FII / FPI", "Foreign institutional (portfolio) investors who invest in Indian markets.", "विदेशी संस्थागत निवेशक जो भारतीय मार्केट में पैसा लगाते हैं।"),
 ("DII", "Domestic institutional investors, such as Indian mutual funds and insurance companies.", "घरेलू संस्थागत निवेशक, जैसे भारतीय म्यूचुअल फ़ंड और बीमा कंपनियाँ।"),
 ("Fibonacci retracement", "Levels such as 38.2%, 50% and 61.8% of a move, watched as possible pullback areas.", "किसी चाल के 38.2%, 50% और 61.8% जैसे लेवल, जहाँ वापसी की संभावना देखी जाती है।"),
 ("Free float", "Shares that are available for the public to trade, excluding promoter and locked-in holdings.", "जनता के ट्रेड के लिए उपलब्ध शेयर, प्रमोटर और लॉक-इन होल्डिंग छोड़कर।"),
 ("Fundamental analysis", "Studying a company's business, profits and balance sheet to judge its value.", "कंपनी का बिज़नेस, मुनाफ़ा और बैलेंस शीट पढ़कर उसकी वैल्यू समझना।"),
 ("Futures", "A contract to buy or sell at a fixed price on a future date. Both sides must honour it.", "भविष्य की तारीख़ पर तय भाव पर खरीदने या बेचने का कॉन्ट्रैक्ट। दोनों पक्षों को निभाना होता है।"),
 ("Gap up / gap down", "When a stock opens clearly above or below the previous day's close.", "जब स्टॉक पिछले दिन के close से साफ़ ऊपर या नीचे खुले।"),
 ("Greeks", "Delta, Gamma, Theta, Vega and Rho: measures of how an option's price reacts to changes.", "Delta, Gamma, Theta, Vega और Rho: ये बताते हैं कि बदलाव पर ऑप्शन का भाव कैसे बदलता है।"),
 ("Gamma", "How fast an option's delta changes as the underlying moves.", "Underlying चलने पर ऑप्शन का delta कितनी तेज़ी से बदलता है।"),
 ("Hedging", "Taking a position to reduce the risk of another position.", "किसी पोज़िशन का जोखिम कम करने के लिए दूसरी पोज़िशन लेना।"),
 ("Index", "A basket of stocks that tracks a part of the market, such as NIFTY 50 or SENSEX.", "स्टॉक्स की टोकरी जो मार्केट के किसी हिस्से को ट्रैक करती है, जैसे NIFTY 50 या SENSEX।"),
 ("Intraday", "Buying and selling on the same trading day.", "एक ही ट्रेडिंग दिन में खरीदना और बेचना।"),
 ("IPO (Initial Public Offering)", "When a company sells its shares to the public for the first time.", "जब कंपनी पहली बार जनता को अपने शेयर बेचती है।"),
 ("ITM (In The Money)", "An option that already has value if exercised now (for a call, strike below the price).", "ऑप्शन जिसकी अभी exercise करने पर वैल्यू हो (call में strike भाव से नीचे)।"),
 ("IV (Implied Volatility)", "The volatility the option price suggests. Higher IV usually means costlier options.", "ऑप्शन के भाव से झलकने वाली volatility। ज़्यादा IV यानी आमतौर पर महँगे ऑप्शन।"),
 ("KYC", "Know Your Customer: identity checks needed to open trading and demat accounts.", "Know Your Customer: ट्रेडिंग और Demat अकाउंट खोलने के लिए पहचान की जाँच।"),
 ("Large cap / Mid cap / Small cap", "Companies grouped by market value: large caps are the biggest, small caps the smallest.", "मार्केट वैल्यू के हिसाब से कंपनियों के समूह: large cap सबसे बड़ी, small cap सबसे छोटी।"),
 ("Leverage", "Trading a bigger position than your own money allows, using margin. It increases both profit and loss.", "Margin से अपनी रकम से बड़ी पोज़िशन लेना। इससे मुनाफ़ा और नुकसान दोनों बढ़ते हैं।"),
 ("Limit order", "An order to buy or sell only at your price or better.", "सिर्फ़ आपके भाव या उससे बेहतर पर खरीदने या बेचने का ऑर्डर।"),
 ("Liquidity", "How easily something can be bought or sold without moving its price much.", "बिना भाव ज़्यादा हिलाए किसी चीज़ को कितनी आसानी से खरीदा-बेचा जा सकता है।"),
 ("Long", "Holding a position that gains when the price rises.", "ऐसी पोज़िशन जो भाव बढ़ने पर फ़ायदा दे।"),
 ("Long build-up", "Price up and open interest up: new buying positions are being added.", "भाव ऊपर और open interest ऊपर: नई खरीद पोज़िशन जुड़ रही हैं।"),
 ("Lot size", "The fixed quantity in which a futures or options contract is traded.", "वो तय quantity जिसमें futures या options कॉन्ट्रैक्ट ट्रेड होता है।"),
 ("Margin", "The money you must keep with your broker to take a futures, options or leveraged position.", "Futures, options या leverage वाली पोज़िशन के लिए ब्रोकर के पास रखनी पड़ने वाली रकम।"),
 ("Market capitalisation", "Share price × total number of shares: the market value of a company.", "शेयर का भाव × कुल शेयर: कंपनी की मार्केट वैल्यू।"),
 ("Market order", "An order to buy or sell at once at the best available price.", "उसी समय सबसे अच्छे उपलब्ध भाव पर खरीदने या बेचने का ऑर्डर।"),
 ("Max pain", "The option strike at which option buyers as a group would lose the most at expiry.", "वो strike जिस पर एक्सपायरी के दिन ऑप्शन खरीदारों का कुल नुकसान सबसे ज़्यादा होगा।"),
 ("Moving average", "The average price over a set period, used to see the trend more clearly.", "तय समय का औसत भाव, ट्रेंड साफ़ देखने के लिए।"),
 ("Mutual fund", "A fund that pools money from many investors and invests it for them.", "फ़ंड जो कई निवेशकों का पैसा इकट्ठा करके उनके लिए निवेश करता है।"),
 ("NAV (Net Asset Value)", "The price of one unit of a mutual fund.", "म्यूचुअल फ़ंड की एक यूनिट का भाव।"),
 ("NSE / BSE", "India's two main stock exchanges: the National Stock Exchange and the Bombay Stock Exchange.", "भारत के दो मुख्य स्टॉक एक्सचेंज: National Stock Exchange और Bombay Stock Exchange।"),
 ("Open interest (OI)", "The number of futures or options contracts that are still open.", "Futures या options के कितने कॉन्ट्रैक्ट अभी खुले हैं।"),
 ("Option", "A contract that gives the buyer the right, but not the duty, to buy or sell at a fixed price.", "कॉन्ट्रैक्ट जो खरीदार को तय भाव पर खरीदने या बेचने का अधिकार देता है, ज़िम्मेदारी नहीं।"),
 ("Option chain", "A table of all strikes for an expiry, with premium, OI and volume for calls and puts.", "एक एक्सपायरी की सारी strikes की टेबल, calls और puts के प्रीमियम, OI और वॉल्यूम के साथ।"),
 ("OTM (Out of The Money)", "An option with no value if exercised now (for a call, strike above the price).", "ऑप्शन जिसकी अभी exercise करने पर कोई वैल्यू न हो (call में strike भाव से ऊपर)।"),
 ("P/E ratio", "Share price divided by earnings per share. Shows how much investors pay for ₹1 of profit.", "शेयर का भाव ÷ EPS। बताता है कि ₹1 मुनाफ़े के लिए निवेशक कितना दे रहे हैं।"),
 ("Paper trading", "Practising trades on paper or a simulator, without real money.", "असली पैसे के बिना कागज़ या सिम्युलेटर पर ट्रेड का अभ्यास।"),
 ("PCR (Put Call Ratio)", "Put open interest divided by call open interest. Shows how traders are positioned.", "Put open interest ÷ call open interest। ट्रेडर्स की पोज़िशनिंग दिखाता है।"),
 ("Pivot points", "Support and resistance levels calculated from the previous day's high, low and close.", "पिछले दिन के high, low और close से निकले support और resistance लेवल।"),
 ("Portfolio", "All the investments you hold.", "आपके सारे निवेश मिलाकर।"),
 ("Position sizing", "Deciding how many shares or lots to trade, based on how much you are willing to lose.", "आप कितना खोने को तैयार हैं, उसके हिसाब से कितने शेयर या lot लेने हैं, यह तय करना।"),
 ("Pre-open session", "The 9:00 to 9:15 AM session in which the opening price is discovered.", "9:00 से 9:15 AM का सेशन, जिसमें खुलने का भाव तय होता है।"),
 ("Premium", "The price paid to buy an option.", "ऑप्शन खरीदने के लिए दिया गया भाव।"),
 ("Price action", "Reading the price movement on the chart itself, with few or no indicators.", "कम या बिना इंडिकेटर के, सीधे चार्ट पर भाव की चाल पढ़ना।"),
 ("Profit booking", "Selling to lock in a profit, which can push prices down for a while.", "मुनाफ़ा पक्का करने के लिए बेचना, जिससे कुछ समय भाव नीचे आ सकते हैं।"),
 ("Promoter", "The founders or group that control a company.", "कंपनी के संस्थापक या समूह जिनका कंपनी पर नियंत्रण होता है।"),
 ("Put option (PE)", "An option that gains value when the price of the underlying goes down.", "ऑप्शन जिसकी वैल्यू underlying का भाव गिरने पर बढ़ती है।"),
 ("Rally", "A quick and strong rise in prices.", "भाव में तेज़ और मज़बूत बढ़त।"),
 ("Record date", "The date on which you must be a shareholder to get a dividend, bonus or split.", "वो तारीख़ जिस दिन शेयरधारक होना ज़रूरी है ताकि डिविडेंड, बोनस या स्प्लिट मिले।"),
 ("Resistance", "A price area where selling has stopped the price from rising before.", "भाव का वो इलाका जहाँ पहले बिकवाली ने भाव को बढ़ने से रोका।"),
 ("Risk : reward", "What you can lose compared with what you aim to make on a trade, for example 1 : 2.", "एक ट्रेड में आप कितना खो सकते हैं बनाम कितना कमाना चाहते हैं, जैसे 1 : 2।"),
 ("RSI (Relative Strength Index)", "A 0 to 100 indicator of how strong recent moves were. Above 70 is often called overbought, below 30 oversold.", "0 से 100 का इंडिकेटर जो हाल की चाल की ताक़त बताता है। 70 से ऊपर overbought, 30 से नीचे oversold कहा जाता है।"),
 ("SEBI", "Securities and Exchange Board of India, the regulator of the securities market.", "Securities and Exchange Board of India, सिक्योरिटीज़ मार्केट का रेगुलेटर।"),
 ("Sector", "A group of companies in the same business, such as banking or IT.", "एक ही बिज़नेस वाली कंपनियों का समूह, जैसे बैंकिंग या IT।"),
 ("SENSEX", "BSE's main index of 30 large companies.", "BSE का मुख्य इंडेक्स, 30 बड़ी कंपनियों का।"),
 ("Settlement (T+1)", "Shares and money are exchanged one trading day after the trade.", "ट्रेड के एक ट्रेडिंग दिन बाद शेयर और पैसे का लेन-देन पूरा होता है।"),
 ("Short selling", "Selling first and buying back later, to gain if the price falls.", "पहले बेचना और बाद में वापस खरीदना, ताकि भाव गिरने पर फ़ायदा हो।"),
 ("Short covering", "Price up and open interest down: sellers are buying back their positions.", "भाव ऊपर और open interest नीचे: बेचने वाले अपनी पोज़िशन वापस खरीद रहे हैं।"),
 ("Short build-up", "Price down and open interest up: new selling positions are being added.", "भाव नीचे और open interest ऊपर: नई बिक्री पोज़िशन जुड़ रही हैं।"),
 ("Long unwinding", "Price down and open interest down: buyers are closing their positions.", "भाव नीचे और open interest नीचे: खरीदार अपनी पोज़िशन बंद कर रहे हैं।"),
 ("SIP (Systematic Investment Plan)", "Investing a fixed amount at regular intervals, usually every month.", "तय अंतराल पर (आमतौर पर हर महीने) तय रकम निवेश करना।"),
 ("Slippage", "The difference between the price you expected and the price you actually got.", "जिस भाव की उम्मीद थी और जो असल में मिला, उसका फ़र्क।"),
 ("Square off", "Closing an open position by doing the opposite trade.", "उल्टा ट्रेड करके खुली पोज़िशन बंद करना।"),
 ("Stamp duty", "A government tax charged on the buy side of a trade.", "ट्रेड की खरीद पर लगने वाला सरकारी टैक्स।"),
 ("Stock split", "Dividing one share into more shares with a lower face value. Your total value stays the same.", "एक शेयर को कम face value वाले ज़्यादा शेयरों में बाँटना। कुल वैल्यू वही रहती है।"),
 ("Stop loss", "A price at which you exit a trade to limit your loss.", "वो भाव जिस पर नुकसान सीमित करने के लिए ट्रेड से निकल जाते हैं।"),
 ("Strike price", "The fixed price at which an option can be exercised.", "वो तय भाव जिस पर ऑप्शन exercise हो सकता है।"),
 ("STT (Securities Transaction Tax)", "A tax charged on buying or selling securities on the exchange.", "एक्सचेंज पर सिक्योरिटीज़ खरीदने या बेचने पर लगने वाला टैक्स।"),
 ("Support", "A price area where buying has stopped the price from falling before.", "भाव का वो इलाका जहाँ पहले खरीदारी ने भाव को गिरने से रोका।"),
 ("Swing trading", "Holding trades for a few days to a few weeks to catch a price swing.", "भाव की एक चाल पकड़ने के लिए कुछ दिन से कुछ हफ़्ते तक ट्रेड रखना।"),
 ("Technical analysis", "Studying price charts, volume and indicators to understand market behaviour.", "मार्केट का व्यवहार समझने के लिए प्राइस चार्ट, वॉल्यूम और इंडिकेटर पढ़ना।"),
 ("Theta (time decay)", "How much value an option loses each day as expiry comes closer.", "एक्सपायरी पास आने पर ऑप्शन रोज़ कितनी वैल्यू खोता है।"),
 ("Trend", "The general direction of prices: up, down or sideways.", "भाव की आम दिशा: ऊपर, नीचे या sideways।"),
 ("UTR number", "The unique reference number of a bank or UPI payment.", "बैंक या UPI पेमेंट का यूनिक रेफ़रेंस नंबर।"),
 ("Vega", "How much an option's price changes when implied volatility changes by 1%.", "IV में 1% बदलाव पर ऑप्शन का भाव कितना बदलता है।"),
 ("VIX (India VIX)", "An index of the volatility the market expects for NIFTY over the next 30 days.", "अगले 30 दिनों में NIFTY की अपेक्षित volatility का इंडेक्स।"),
 ("Volatility", "How much and how fast prices move up and down.", "भाव कितना और कितनी तेज़ी से ऊपर-नीचे होते हैं।"),
 ("Volume", "The number of shares or contracts traded in a period.", "एक समय में ट्रेड हुए शेयरों या कॉन्ट्रैक्ट की संख्या।"),
 ("VWAP", "Volume Weighted Average Price: the average price of the day, weighted by volume.", "Volume Weighted Average Price: वॉल्यूम के हिसाब से दिन का औसत भाव।"),
 ("Weekly expiry", "Contracts that expire every week: NIFTY on Tuesday and SENSEX on Thursday.", "हर हफ़्ते एक्सपायर होने वाले कॉन्ट्रैक्ट: NIFTY मंगलवार और SENSEX गुरुवार।"),
]
import re as _re
GLOSS.sort(key=lambda g: g[0].lower().lstrip("0123456789-"))

def _gid(t):
    return "g-" + _re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

GLOSS_CSS = """<style>
.gl-tools{position:sticky;top:68px;z-index:5;background:var(--soft,#f5f7fb);padding:12px 0;margin-bottom:8px}
.gl-tools input{width:100%;padding:13px 16px;border:1.5px solid var(--line);border-radius:12px;font:inherit;font-size:16px;background:#fff}
.gl-az{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.gl-az a{min-width:32px;text-align:center;padding:5px 7px;border-radius:8px;background:#fff;border:1px solid var(--line);color:var(--navy);font-weight:800;font-size:13.5px;text-decoration:none}
.gl-l{font-size:26px;font-weight:900;color:var(--green,#16a34a);margin:22px 0 8px;scroll-margin-top:190px}
.gl dl{margin:0;display:grid;gap:10px}.gl dl>div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;scroll-margin-top:190px}
.gl dt{font-weight:800;color:var(--navy);font-size:16.5px}.gl dd{margin:4px 0 0;color:var(--body);font-size:15px}.gl dd.alt{color:var(--muted);font-size:14px;margin-top:6px}
.gl dl>div:target{border-color:#22c55e;box-shadow:0 0 0 3px #bbf7d0}
.gl-none{display:none;color:var(--muted);padding:20px 0}
</style>"""

def glossary_body(hi):
    T = (lambda e, h: h) if hi else (lambda e, h: e)
    groups = {}
    for g in GLOSS:
        L0 = next(ch for ch in g[0].upper() if ch.isalpha())
        groups.setdefault(L0, []).append(g)
    az = "".join(f'<a href="#gl-{k}">{k}</a>' for k in sorted(groups))
    parts = []
    for k in sorted(groups):
        items = "".join(
            f'<div id="{_gid(t)}" data-q="{(t + " " + en + " " + hd).lower()}"><dt>{t}</dt><dd>{hd if hi else en}</dd>'
            + (f'<dd class="alt" lang="en">{en}</dd>' if hi else f'<dd class="alt" lang="hi">{hd}</dd>') + "</div>"
            for t, en, hd in groups[k])
        parts.append(f'<section class="gl-sec" data-l="{k}"><div class="gl-l" id="gl-{k}">{k}</div><dl>{items}</dl></section>')
    return phead(T("Glossary", "शब्दकोश"), T("Stock market glossary, A to Z", "शेयर मार्केट शब्दकोश, A से Z"),
                 T(f"{len(GLOSS)} stock market and trading words explained in simple English, with the meaning in Hindi too.",
                   f"शेयर मार्केट और ट्रेडिंग के {len(GLOSS)} शब्द आसान हिंदी में, साथ में अंग्रेज़ी मतलब भी।"),
                 T("Glossary", "शब्दकोश"), hi=hi) + GLOSS_CSS + f'''
<section style="padding-top:20px">
  <div class="wrap gl" style="max-width:860px">
    <div class="gl-tools"><input id="glQ" type="search" placeholder="{T("Search a word, for example: theta, circuit, PCR", "कोई शब्द खोजें, जैसे: theta, circuit, PCR")}" aria-label="{T("Search the glossary", "शब्दकोश में खोजें")}"><div class="gl-az">{az}</div></div>
    {"".join(parts)}
    <p class="gl-none" id="glNone">{T("No word found. Try a shorter word.", "कोई शब्द नहीं मिला। छोटा शब्द डालकर देखें।")}</p>
    <p class="rc-note" style="color:var(--muted);font-size:13.5px;margin-top:26px">{T("For learning only. Rules, rates and lot sizes change over time; always check the latest exchange and SEBI rules.",
      "सिर्फ़ सीखने के लिए। नियम, रेट और lot size समय के साथ बदलते हैं; हमेशा एक्सचेंज और SEBI के ताज़ा नियम देखें।")} <a href="learn.html">{T("Read the free lessons →", "फ्री लेसन पढ़ें →")}</a></p>
  </div>
</section>
<script>
(() => {{
  const q = document.getElementById("glQ"), none = document.getElementById("glNone");
  q.addEventListener("input", () => {{
    const v = q.value.trim().toLowerCase(); let any = 0;
    document.querySelectorAll(".gl-sec").forEach(sec => {{
      let shown = 0;
      sec.querySelectorAll("dl > div").forEach(d => {{ const ok = !v || d.dataset.q.includes(v); d.hidden = !ok; shown += ok; }});
      sec.hidden = !shown; any += shown;
    }});
    none.style.display = any ? "none" : "block";
  }});
}})();
</script>'''

_gl_ld = '<script type="application/ld+json">' + __import__("json").dumps({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Stock market glossary",
    "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": en} for t, en, hd in GLOSS]}, ensure_ascii=False) + "</script>"
page("glossary.html", "Stock Market Glossary A–Z: Trading Terms Explained Simply (OI, IV, Theta, Circuit) | Stock Market Guru Ji",
     f"{len(GLOSS)} stock market and option trading terms explained in simple words: OI, IV, theta, PCR, circuit, lot size, STT, delivery and more. With Hindi meanings.",
     glossary_body(False) + _gl_ld, "Free Learning")
page("glossary.html", "शेयर मार्केट शब्दकोश A–Z – Share market terms in Hindi, OI, IV, theta ka matlab | Stock Market Guru Ji",
     f"शेयर मार्केट और ऑप्शन ट्रेडिंग के {len(GLOSS)} शब्द आसान हिंदी में: OI, IV, theta, PCR, circuit, lot size, STT, delivery और भी।",
     glossary_body(True), "Free Learning", lang="hi")
