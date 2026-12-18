# IV (implied volatility) calculator with Greeks, in English and Hindi.
# Run from build_site.py with exec(), after extra.py. Uses BRK_CSS for the form layout.
HI_PAGES.add("iv-calculator.html")

IV_CSS = """<style>
.iv-seg{grid-template-columns:1fr 1fr}
.iv-big{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:14px}
.iv-big div{border-radius:16px;padding:14px;text-align:center;background:#f0fdf4;border:1.5px solid #86efac}
.iv-big div+div{background:#eff6ff;border-color:#bfdbfe}
.iv-big small{display:block;font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.iv-big b{display:block;font-size:30px;color:var(--navy);margin-top:2px}
.iv-err{background:#fef2f2;border:1.5px solid #fca5a5;color:#991b1b;border-radius:14px;padding:12px 14px;font-size:14.5px;margin-bottom:12px}
.iv-h{font-size:15px;color:var(--navy);margin:16px 0 6px}
.iv-tbl td:first-child{white-space:normal}
.iv-tbl tr.now td{background:#f0fdf4}
</style>"""

def iv_body(hi):
    T = (lambda e, h: h) if hi else (lambda e, h: e)
    faq = [
      (T("What is implied volatility (IV)?", "Implied volatility (IV) क्या है?"),
       T("IV is the yearly volatility that today's option premium suggests. A higher IV means the market is pricing bigger moves, so options cost more. IV does not tell you the direction.",
         "IV वो सालाना volatility है जो आज के ऑप्शन प्रीमियम से झलकती है। ज़्यादा IV का मतलब है कि मार्केट बड़ी चाल की कीमत लगा रहा है, इसलिए ऑप्शन महँगे होते हैं। IV दिशा नहीं बताता।")),
      (T("How is IV calculated here?", "यहाँ IV कैसे निकाला जाता है?"),
       T("With the Black-Scholes model: the calculator tries different volatilities until the model price matches the premium you entered. It assumes no dividend and uses the interest rate you enter.",
         "Black-Scholes मॉडल से: कैलकुलेटर अलग-अलग volatility आज़माता है, जब तक मॉडल का भाव आपके डाले प्रीमियम के बराबर न हो जाए। इसमें डिविडेंड शून्य माना गया है और आपका डाला interest rate इस्तेमाल होता है।")),
      (T("Why is my broker's IV a little different?", "मेरे ब्रोकर का IV थोड़ा अलग क्यों है?"),
       T("Brokers may use a different interest rate, count time to expiry in hours, use the futures price instead of spot, or use the bid/ask middle instead of the last price. Small differences are normal.",
         "ब्रोकर अलग interest rate, एक्सपायरी तक का समय घंटों में, spot की जगह futures का भाव, या last price की जगह bid/ask का बीच का भाव इस्तेमाल कर सकते हैं। छोटा फ़र्क आम बात है।")),
      (T("What is IV crush?", "IV crush क्या है?"),
       T("After a big event such as results or an election outcome, IV often falls sharply. Option premiums can then drop even if the price moves in your favour. Use the IV change table to see this effect.",
         "किसी बड़े इवेंट (जैसे नतीजे या चुनाव परिणाम) के बाद IV अक्सर तेज़ी से गिरता है। तब भाव आपके पक्ष में चले, फिर भी प्रीमियम गिर सकता है। यह असर IV बदलाव टेबल में देखें।")),
      (T("What do the Greeks mean?", "Greeks का क्या मतलब है?"),
       T("Delta: premium change for a 1-point move in the underlying. Gamma: how fast delta changes. Theta: premium lost per day from time decay. Vega: premium change for a 1% change in IV.",
         "Delta: underlying में 1 पॉइंट की चाल पर प्रीमियम का बदलाव। Gamma: delta कितनी तेज़ी से बदलता है। Theta: time decay से रोज़ घटने वाला प्रीमियम। Vega: IV में 1% बदलाव पर प्रीमियम का बदलाव।")),
    ]
    return phead(T("IV Calculator", "IV कैलकुलेटर"), T("Implied volatility (IV) &amp; option Greeks calculator", "Implied volatility (IV) और option Greeks कैलकुलेटर"),
                 T("Enter an option's premium to find its IV, the Greeks (delta, gamma, theta, vega) and how the premium could change if IV rises or falls.",
                   "किसी ऑप्शन का प्रीमियम डालें और उसका IV, Greeks (delta, gamma, theta, vega) और IV बढ़ने या घटने पर प्रीमियम कितना बदल सकता है, यह जानें।"),
                 T("IV Calculator", "IV कैलकुलेटर"), hi=hi) + BRK_CSS + IV_CSS + f"""
<section>
  <div class="wrap bk">
    <div class="card">
      <div class="bk-seg iv-seg" id="ivType" role="tablist"><button data-t="c" class="on">CALL (CE)</button><button data-t="p">PUT (PE)</button></div>
      <div class="bk-row">
        <div><label for="ivIdx">{T("Index / lot size", "इंडेक्स / lot size")}</label><select id="ivIdx"><option value="65">NIFTY · 65</option><option value="30">BANKNIFTY · 30</option><option value="60">FINNIFTY · 60</option><option value="120">MIDCPNIFTY · 120</option><option value="20">SENSEX · 20</option><option value="30">BANKEX · 30</option><option value="1">{T("Stock / other", "Stock / अन्य")}</option></select></div>
        <div><label for="ivLot">{T("Lot size", "Lot size")}</label><input id="ivLot" inputmode="numeric" value="65"></div>
      </div>
      <div class="bk-row">
        <div><label for="ivS">{T("Spot price", "Spot भाव")}</label><input id="ivS" inputmode="decimal" value="25660"></div>
        <div><label for="ivK">{T("Strike price", "Strike भाव")}</label><input id="ivK" inputmode="decimal" value="25700"></div>
      </div>
      <div class="bk-row">
        <div><label for="ivP">{T("Option premium ₹", "ऑप्शन प्रीमियम ₹")}</label><input id="ivP" inputmode="decimal" value="120"></div>
        <div><label for="ivD">{T("Days to expiry", "एक्सपायरी तक दिन")}</label><input id="ivD" inputmode="decimal" value="4"></div>
      </div>
      <div class="bk-row">
        <div><label for="ivR">{T("Interest rate % a year", "सालाना interest rate %")}</label><input id="ivR" inputmode="decimal" value="6.5"></div>
        <div></div>
      </div>
      <p class="bk-hint" style="margin-top:0">{T("Count calendar days to expiry. On expiry day, use a part of a day, for example 0.25. The interest rate has only a small effect; change it if you like.",
        "एक्सपायरी तक के कैलेंडर दिन गिनें। एक्सपायरी वाले दिन दिन का हिस्सा डालें, जैसे 0.25। Interest rate का असर छोटा है; चाहें तो बदल लें।")}</p>
    </div>
    <div class="card" aria-live="polite">
      <div class="iv-err" id="ivErr" hidden></div>
      <div id="ivOut">
        <div class="iv-big"><div><small>{T("Implied volatility", "Implied volatility")}</small><b id="ivIV">–</b></div><div><small>{T("Expected move by expiry (1 SD)", "एक्सपायरी तक संभावित चाल (1 SD)")}</small><b id="ivEM">–</b></div></div>
        <table class="bk-tbl"><tbody id="ivG"></tbody></table>
        <h3 class="iv-h">{T("If IV changes (same spot and days)", "अगर IV बदले (spot और दिन वही)")}</h3>
        <table class="bk-tbl iv-tbl"><tbody id="ivScn"></tbody></table>
      </div>
    </div>
  </div>
  <div class="wrap" style="max-width:860px;margin-top:30px">
    <div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)}</div>
    <p style="color:var(--muted);font-size:13.5px;margin-top:18px">{T("For learning only. Results come from a mathematical model (Black-Scholes) and the numbers you enter; real premiums can behave differently. Not investment advice.",
      "सिर्फ़ सीखने के लिए। नतीजे एक गणितीय मॉडल (Black-Scholes) और आपके डाले नंबरों से आते हैं; असली प्रीमियम अलग तरह से चल सकते हैं। निवेश की सलाह नहीं।")}
      <a href="{J}#em">{T("Expected Move tool →", "Expected Move टूल →")}</a></p>
  </div>
</section>
""" + r"""<script>
(() => {
  const $ = id => document.getElementById(id), HI = document.documentElement.lang === "hi";
  const W = HI ? { intr: "Intrinsic value", tv: "Time value", d: "Delta", g: "Gamma", th: "Theta (हर दिन)", v: "Vega (IV में 1%)", lot: "प्रति lot", now: "अभी",
      low: "यह प्रीमियम ऑप्शन की intrinsic value से कम है, इसलिए IV नहीं निकल सकता। Spot, strike और प्रीमियम जाँचें।",
      high: "यह प्रीमियम बहुत ज़्यादा है, इसलिए IV नहीं निकल सकता। Spot, strike और प्रीमियम जाँचें।", miss: "सारे नंबर डालें (दिन 0 से ज़्यादा)।", pts: " पॉइंट" }
    : { intr: "Intrinsic value", tv: "Time value", d: "Delta", g: "Gamma", th: "Theta (per day)", v: "Vega (per 1% IV)", lot: "per lot", now: "now",
      low: "This premium is below the option's intrinsic value, so no IV can be found. Check the spot, strike and premium.",
      high: "This premium is too high to find an IV. Check the spot, strike and premium.", miss: "Fill in all the numbers (days above 0).", pts: " pts" };
  let type = "c";
  const num = id => { const v = parseFloat(String($(id).value).replace(/,/g, "")); return isNaN(v) ? 0 : v; };
  // standard normal CDF (Abramowitz & Stegun 26.2.17, error < 7.5e-8) and PDF
  const pdf = x => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  const cdf = x => { const k = 1 / (1 + 0.2316419 * Math.abs(x)), p = pdf(x) * k * (0.319381530 + k * (-0.356563782 + k * (1.781477937 + k * (-1.821255978 + k * 1.330274429)))); return x >= 0 ? 1 - p : p; };
  function bs(S, K, t, r, s, c) {
    const sq = Math.sqrt(t), d1 = (Math.log(S / K) + (r + s * s / 2) * t) / (s * sq), d2 = d1 - s * sq, df = Math.exp(-r * t);
    const price = c ? S * cdf(d1) - K * df * cdf(d2) : K * df * cdf(-d2) - S * cdf(-d1);
    const delta = c ? cdf(d1) : cdf(d1) - 1, gamma = pdf(d1) / (S * s * sq), vega = S * pdf(d1) * sq / 100;
    const theta = (-S * pdf(d1) * s / (2 * sq) + (c ? -r * K * df * cdf(d2) : r * K * df * cdf(-d2))) / 365;
    return { price, delta, gamma, vega, theta };
  }
  function solve(S, K, t, r, P, c) {
    let lo = 0.001, hi = 5;
    if (bs(S, K, t, r, lo, c).price > P) return -1;
    if (bs(S, K, t, r, hi, c).price < P) return -2;
    for (let i = 0; i < 100; i++) { const m = (lo + hi) / 2; if (bs(S, K, t, r, m, c).price > P) hi = m; else lo = m; }
    return (lo + hi) / 2;
  }
  const f2 = v => v.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const rs = v => (v < 0 ? "−₹" : "₹") + f2(Math.abs(v));
  function calc() {
    const S = num("ivS"), K = num("ivK"), P = num("ivP"), d = num("ivD"), r = num("ivR") / 100, lot = Math.max(1, Math.round(num("ivLot"))), c = type === "c";
    const err = m => { $("ivErr").textContent = m; $("ivErr").hidden = false; $("ivOut").hidden = true; };
    if (!(S > 0 && K > 0 && P > 0 && d > 0)) return err(W.miss);
    const t = d / 365, s = solve(S, K, t, r, P, c);
    if (s === -1) return err(W.low); if (s === -2) return err(W.high);
    $("ivErr").hidden = true; $("ivOut").hidden = false;
    const g = bs(S, K, t, r, s, c), intr = Math.max(0, c ? S - K : K - S), em = S * s * Math.sqrt(t);
    $("ivIV").textContent = (s * 100).toFixed(2) + "%";
    $("ivEM").textContent = "± " + f2(em) + W.pts;
    const row = (a, b, n) => "<tr><td>" + a + (n ? " <small>" + n + "</small>" : "") + "</td><td>" + b + "</td></tr>";
    $("ivG").innerHTML = row(W.intr, rs(intr)) + row(W.tv, rs(Math.max(0, P - intr))) + row(W.d, g.delta.toFixed(3)) + row(W.g, g.gamma.toFixed(5)) +
      row(W.th, rs(g.theta), W.lot + " " + rs(g.theta * lot)) + row(W.v, rs(g.vega), W.lot + " " + rs(g.vega * lot));
    $("ivScn").innerHTML = [-5, -2, 0, 2, 5].map(x => { const v = s * 100 + x; if (v <= 0.5) return "";
      const p = bs(S, K, t, r, v / 100, c).price, ch = (p - P) * lot;
      return "<tr" + (x ? "" : ' class="now"') + "><td>IV " + v.toFixed(1) + "% <small>(" + (x ? (x > 0 ? "+" : "−") + Math.abs(x) : W.now) + ")</small></td><td>" + rs(p) + " <small>" + (x ? W.lot + " " + (ch > 0 ? "+" : "") + rs(ch) : "") + "</small></td></tr>"; }).join("");
  }
  $("ivType").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; type = b.dataset.t; document.querySelectorAll("#ivType button").forEach(x => x.classList.toggle("on", x === b)); calc(); });
  $("ivIdx").addEventListener("change", () => { $("ivLot").value = $("ivIdx").value; calc(); });
  ["ivLot", "ivS", "ivK", "ivP", "ivD", "ivR"].forEach(id => $(id).addEventListener("input", calc));
  calc();
})();
</script>"""

page("iv-calculator.html", "IV Calculator: Implied Volatility & Option Greeks (Delta, Theta, Vega) for NIFTY, BANKNIFTY | Stock Market Guru Ji",
     "Free implied volatility (IV) calculator for NIFTY, BANKNIFTY and stock options: find IV from the premium, see delta, gamma, theta, vega and how the premium changes if IV rises or falls.",
     iv_body(False), "Trading Tools")
page("iv-calculator.html", "IV कैलकुलेटर हिंदी में – Implied volatility kya hai, option Greeks (Delta, Theta, Vega) | Stock Market Guru Ji",
     "फ्री IV कैलकुलेटर: ऑप्शन प्रीमियम से implied volatility निकालें, delta, gamma, theta, vega देखें और IV बदलने पर प्रीमियम कितना बदलेगा।",
     iv_body(True), "Trading Tools", lang="hi")
