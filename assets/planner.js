// The risk planner on the home page (_build/home.html): how many lots or shares fit the risk the visitor chose. Made-up chart, no market data.
// Lot sizes: data-lot in _build/home.html, checked on 2 Jan 2027 (NSE: nsearchives.nseindia.com/content/fo/fo_mktlots.csv; Sensex is 25 from the January 2027 expiry).
// When an exchange changes a lot size, change it there and LOTS below.
(() => {
  // Texts of the planner. b() makes a number bold.
  const b = s => `<b>${s}</b>`;
  const LOTS = { en: "Jan 2027", hi: "जन 2027", pa: "Jan 2027" };
  const T = {
    en: { entry: "Entry", stop: "Stop-loss", unit: q => fo() ? (q === 1 ? "lot" : "lots") : q === 1 ? "share" : "shares",
      lot: "Lot size", ePrem: "Entry premium (₹)", sPrem: "Stop-loss premium (₹)", ePrice: "Entry price (₹)", sPrice: "Stop-loss price (₹)",
      noLot: "Enter the lot size. Your broker's app shows it for each stock.",
      noCap: "Enter your capital to see the quantity.", noEntry: "Enter the price at which you plan to buy.",
      noStop: "Enter a stop-loss price. Without one, your loss has no limit you chose.",
      above: "Put the stop-loss below the entry price. This planner is for buying.",
      dear: c => `Even one ${fo() ? "lot" : "share"} is too much for this plan. It costs ${b(c)}, more than your capital.`,
      risky: (p, l, c) => `Even one ${fo() ? "lot" : "share"} is too much for this plan. It risks ${b(p)} and your limit is ${b(l)}. This trade needs a capital of about ${b(c)}.`,
      qty: n => `That is ${b(n)} quantity. `,
      loss: x => `If the stop-loss hits, you lose about ${b(x)} plus charges. `,
      few: (A, n) => `Your risk limit allows more, but ${A} buys only ${n}.`,
      ten: (x, A) => `Ten such losses in a row would cost ${b(x)}, out of ${A}.`,
      margin: "Check the margin with your broker too." },
    hi: { entry: "Entry", stop: "Stop-loss", unit: () => fo() ? "lot" : "शेयर",
      lot: "Lot size", ePrem: "Entry प्रीमियम (₹)", sPrem: "Stop-loss प्रीमियम (₹)", ePrice: "Entry का भाव (₹)", sPrice: "Stop-loss भाव (₹)",
      noLot: "Lot size भरें। हर स्टॉक का lot size आपके ब्रोकर के ऐप में दिखता है।",
      noCap: "Quantity देखने के लिए अपनी पूँजी भरें।", noEntry: "जिस भाव पर खरीदने का प्लान है, वह भरें।",
      noStop: "Stop-loss का भाव भरें। इसके बिना आपके नुकसान की कोई तय सीमा नहीं है।",
      above: "Stop-loss को entry के भाव से नीचे रखें। यह प्लानर खरीदने के लिए है।",
      dear: c => `इस प्लान में एक ${fo() ? "lot" : "शेयर"} भी ज़्यादा है। उसकी कीमत ${b(c)} है, जो आपकी पूँजी से ज़्यादा है।`,
      risky: (p, l, c) => `इस प्लान में एक ${fo() ? "lot" : "शेयर"} भी ज़्यादा है। उसमें रिस्क ${b(p)} है और आपकी सीमा ${b(l)} है। इस ट्रेड के लिए करीब ${b(c)} की पूँजी चाहिए।`,
      qty: n => `यानी ${b(n)} quantity। `,
      loss: x => `Stop-loss लगा तो करीब ${b(x)} का नुकसान होगा, चार्ज अलग। `,
      few: (A, n) => `आपकी रिस्क सीमा में इससे ज़्यादा आते हैं, पर ${A} में सिर्फ़ ${n} ही खरीद सकते हैं।`,
      ten: (x, A) => `लगातार दस बार ऐसा हुआ तो ${A} में से ${b(x)} जाएँगे।`,
      margin: "मार्जिन अपने ब्रोकर से ज़रूर देखें।" },
    pa: { entry: "Entry", stop: "Stop-loss", unit: q => fo() ? (q === 1 ? "lot" : "lots") : q === 1 ? "share" : "shares",
      lot: "Lot size", ePrem: "Entry premium (₹)", sPrem: "Stop-loss premium (₹)", ePrice: "Entry ਦਾ ਭਾਅ (₹)", sPrice: "Stop-loss ਭਾਅ (₹)",
      noLot: "Lot size ਭਰੋ। ਹਰ stock ਦਾ lot size ਤੁਹਾਡੇ broker ਦੀ app ਵਿੱਚ ਦਿਸਦਾ ਹੈ।",
      noCap: "Quantity ਦੇਖਣ ਲਈ ਆਪਣੀ ਪੂੰਜੀ ਭਰੋ।", noEntry: "ਜਿਸ ਭਾਅ 'ਤੇ ਖਰੀਦਣ ਦਾ plan ਹੈ, ਉਹ ਭਰੋ।",
      noStop: "Stop-loss ਦਾ ਭਾਅ ਭਰੋ। ਇਸ ਤੋਂ ਬਿਨਾਂ ਤੁਹਾਡੇ ਨੁਕਸਾਨ ਦੀ ਕੋਈ ਤੈਅ ਹੱਦ ਨਹੀਂ ਹੈ।",
      above: "Stop-loss ਨੂੰ entry ਦੇ ਭਾਅ ਤੋਂ ਹੇਠਾਂ ਰੱਖੋ। ਇਹ planner ਖਰੀਦਣ ਲਈ ਹੈ।",
      dear: c => `ਇਸ plan ਵਿੱਚ ਇੱਕ ${fo() ? "lot" : "share"} ਵੀ ਜ਼ਿਆਦਾ ਹੈ। ਉਸਦੀ ਕੀਮਤ ${b(c)} ਹੈ, ਜੋ ਤੁਹਾਡੀ ਪੂੰਜੀ ਤੋਂ ਵੱਧ ਹੈ।`,
      risky: (p, l, c) => `ਇਸ plan ਵਿੱਚ ਇੱਕ ${fo() ? "lot" : "share"} ਵੀ ਜ਼ਿਆਦਾ ਹੈ। ਉਸ ਵਿੱਚ risk ${b(p)} ਹੈ ਤੇ ਤੁਹਾਡੀ ਹੱਦ ${b(l)} ਹੈ। ਇਸ trade ਲਈ ਕਰੀਬ ${b(c)} ਦੀ ਪੂੰਜੀ ਚਾਹੀਦੀ ਹੈ।`,
      qty: n => `ਯਾਨੀ ${b(n)} quantity। `,
      loss: x => `Stop-loss ਲੱਗਿਆ ਤਾਂ ਕਰੀਬ ${b(x)} ਦਾ ਨੁਕਸਾਨ ਹੋਵੇਗਾ, charges ਵੱਖਰੇ। `,
      few: (A, n) => `ਤੁਹਾਡੀ risk ਦੀ ਹੱਦ ਵਿੱਚ ਇਸ ਤੋਂ ਵੱਧ ਆਉਂਦੇ ਹਨ, ਪਰ ${A} ਵਿੱਚ ਸਿਰਫ਼ ${n} ਹੀ ਖਰੀਦ ਸਕਦੇ ਹੋ।`,
      ten: (x, A) => `ਲਗਾਤਾਰ ਦਸ ਵਾਰ ਇਹੀ ਹੋਇਆ ਤਾਂ ${A} ਵਿੱਚੋਂ ${b(x)} ਜਾਣਗੇ।`,
      margin: "Margin ਆਪਣੇ broker ਤੋਂ ਜ਼ਰੂਰ ਦੇਖੋ।" }
  }[document.documentElement.lang];
  const $ = id => document.getElementById(id);
  const inr = n => "₹" + n.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  const num = el => parseFloat(el.value.replace(/[^0-9.]/g, "")) || 0;
  const cap = $("cap"), entry = $("entry"), stop = $("stop"), chart = $("chart"), line = $("stopLine"), idx = $("idx"), lot = $("lot");
  // opt: options, fut: futures, eq: shares. depth: how far below the entry the chart shows
  let seg = "opt"; const fo = () => seg !== "eq", DEPTH = { opt: .3, fut: .015, eq: .1 };
  // Example prices (made up, round numbers) for each kind; a price the visitor typed is kept
  const FUT = { NIFTY: 25000, BANKNIFTY: 55000, FINNIFTY: 26000, MIDCPNIFTY: 13000, NIFTYNXT50: 68000, SENSEX: 82000, BANKEX: 62000, OTHER: 1000 };
  const kept = { opt: ["120", "108"], eq: ["500", "480"] };
  let lo, hi; // price range on the chart

  const range = () => {
    const e = num(entry) || 500, s = num(stop), d = DEPTH[seg];
    lo = s > 0 && s < e * (1 - d * .75) ? Math.max(0, s - e * d * .4) : e * (1 - d);
    hi = e + (e - lo) * .55;
  };
  const y = p => (hi - p) / (hi - lo) * chart.clientHeight;

  // Made-up candles that end at the entry price. Fractions of entry, [open, close, high, low]
  const C = [[-.028,-.014,-.01,-.034],[-.014,-.02,-.008,-.026],[-.02,-.002,.003,-.023],[-.002,.014,.02,-.006],[.014,.008,.022,.003],[.008,.024,.03,.005],[.024,.012,.028,.006],[.012,-.006,.016,-.011],[-.006,-.012,.001,-.019],[-.012,0,.005,-.015]];
  function candles() {
    const e = num(entry) || 500, k = (e - lo) / e / .1, w = chart.clientWidth, step = (w - 110) / C.length;
    const py = f => y(e * (1 + f * k));
    $("candles").innerHTML = C.map(([o, c, h, l], i) => {
      const x = 18 + step * (i + .5), up = c >= o, col = up ? "#15803d" : "#b9302a", bw = Math.min(20, step * .6);
      return `<path d="M${x} ${py(h)}V${py(l)}" stroke="${col}" stroke-width="2"/><rect x="${x - bw / 2}" y="${py(Math.max(o, c))}" width="${bw}" height="${Math.max(3, Math.abs(py(o) - py(c)))}" rx="1.5" fill="${col}"/>`;
    }).join("");
  }

  function draw() {
    const A = num(cap), e = num(entry), s = num(stop), r = +document.querySelector("[name=risk]:checked").value, n = fo() ? Math.floor(num(lot)) : 1; // n: quantity in one lot
    const ok = n > 0 && A > 0 && e > 0 && s > 0 && s < e;
    $("answer").classList.toggle("bad", !ok);
    $("zone").hidden = line.hidden = !ok;
    $("entryLine").style.top = y(e) + "px"; $("entryTag").textContent = T.entry + " " + inr(e);
    if (!ok) {
      $("say").textContent = !(n > 0) ? T.noLot : !(A > 0) ? T.noCap : !(e > 0) ? T.noEntry : !(s > 0) ? T.noStop : T.above;
      return;
    }
    $("zone").style.top = y(e) + "px"; $("zone").style.height = y(s) - y(e) + "px";
    line.style.top = y(s) + "px"; $("stopTag").textContent = T.stop + " " + inr(s);
    // per: loss in one lot (or share) at the stop-loss. can: how many the capital buys; futures need margin, which only the broker knows
    const per = (e - s) * n, limit = A * r / 100, want = Math.floor(limit / per + 1e-9), can = seg === "fut" ? Infinity : Math.floor(A / (e * n) + 1e-9), q = Math.min(want, can), loss = q * per;
    line.setAttribute("aria-valuemin", lo.toFixed(2)); line.setAttribute("aria-valuemax", e); line.setAttribute("aria-valuenow", s);
    line.setAttribute("aria-valuetext", `${inr(s)}, ${q} ${T.unit(q)}`);
    $("qty").textContent = q.toLocaleString("en-IN"); $("unit").textContent = T.unit(q);
    $("qty").style.fontSize = q > 99999 ? "40px" : "";
    $("say").innerHTML = can < 1 ? T.dear(inr(e * n))
      : q < 1 ? T.risky(inr(per), inr(limit), inr(Math.ceil(per * 100 / r)))
      : (fo() ? T.qty((q * n).toLocaleString("en-IN")) : "") + T.loss(inr(loss)) + (want > can ? T.few(inr(A), can.toLocaleString("en-IN") + (fo() ? " " + T.unit(can) : "")) : T.ten(inr(loss * 10), inr(A))) + (seg === "fut" ? " " + T.margin : "");
  }
  const all = () => { range(); candles(); draw(); };

  const tick = () => num(entry) >= 5000 ? 5 : num(entry) >= 200 ? 1 : num(entry) >= 20 ? .1 : .05;
  function setStop(p) {
    const t = tick(), e = num(entry);
    p = Math.min(e - t, Math.max(lo + (e - lo) * .06, p));
    stop.value = +(Math.round(p / t) * t).toFixed(2); draw();
  }
  let grab = null, intro = 0;
  const halt = () => { if (intro) { cancelAnimationFrame(intro); intro = 0; } };
  line.addEventListener("pointerdown", ev => { halt(); grab = ev.clientY - chart.getBoundingClientRect().top - y(num(stop)); line.setPointerCapture(ev.pointerId); });
  line.addEventListener("pointermove", ev => { if (grab === null) return; setStop(hi - (ev.clientY - chart.getBoundingClientRect().top - grab) / chart.clientHeight * (hi - lo)); });
  ["pointerup", "pointercancel"].forEach(n => line.addEventListener(n, () => grab = null));
  line.addEventListener("keydown", ev => {
    const d = { ArrowUp: 1, ArrowRight: 1, ArrowDown: -1, ArrowLeft: -1, PageUp: 5, PageDown: -5 }[ev.key];
    if (d) { ev.preventDefault(); halt(); setStop(num(stop) + d * tick()); }
  });
  [cap, entry, stop, lot].forEach(el => { el.addEventListener("focus", halt); el.addEventListener("input", () => { halt(); all(); }); });
  cap.addEventListener("blur", () => { if (num(cap)) cap.value = num(cap).toLocaleString("en-IN"); });
  document.querySelectorAll("[name=risk]").forEach(el => el.addEventListener("change", () => { halt(); draw(); }));
  addEventListener("resize", all);

  const futPrices = () => { const p = FUT[idx.value]; return [String(p), String(Math.round(p * .996))]; };
  function setLot() {
    const o = idx.selectedOptions[0]; lot.value = o.dataset.lot || "";
    $("lotLabel").textContent = T.lot + (o.dataset.lot ? ` (${LOTS[document.documentElement.lang]})` : "");
  }
  function setSeg(to) {
    kept[seg] = [entry.value, stop.value]; seg = to;
    [entry.value, stop.value] = kept[seg] || (kept.fut = futPrices());
    document.querySelectorAll(".what .fo").forEach(el => { el.hidden = !fo(); });
    entry.parentElement.firstChild.data = seg === "opt" ? T.ePrem : T.ePrice; stop.parentElement.firstChild.data = seg === "opt" ? T.sPrem : T.sPrice;
    all();
  }
  document.querySelectorAll("[name=seg]").forEach(el => el.addEventListener("change", () => { halt(); setSeg(el.value); }));
  idx.addEventListener("change", () => { halt(); setLot(); delete kept.fut; if (seg === "fut") [entry.value, stop.value] = futPrices(); all(); });

  $("days").innerHTML = Array.from({ length: 21 }, (_, i) => `<li>${i + 1}</li>`).join("");
  setLot(); setSeg("opt");
  // One opening move: the stop-loss line slides down to its place
  if (!matchMedia("(prefers-reduced-motion:reduce)").matches && document.visibilityState === "visible") {
    const t0 = performance.now() + 350, from = 117, to = 108;
    setStop(from);
    const go = t => { const k = Math.min(1, Math.max(0, (t - t0) / 1100)), z = 1 - Math.pow(1 - k, 3); setStop(from - (from - to) * z); intro = k < 1 ? requestAnimationFrame(go) : 0; };
    intro = requestAnimationFrame(go);
  }
})();

// Refresh (F5) opens the home page from the top. The Back button still returns to the place where the visitor was.
if (performance.getEntriesByType("navigation")[0]?.type === "reload" && !location.hash) {
  history.scrollRestoration = "manual";
  scrollTo({ top: 0, behavior: "instant" });
  addEventListener("pagehide", () => { history.scrollRestoration = "auto"; });
}
