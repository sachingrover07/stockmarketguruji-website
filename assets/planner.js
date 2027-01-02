// The risk planner on the home page (_build/home.html): how many shares fit the risk the visitor chose. Made-up chart, no market data.
(() => {
  // Texts of the planner. b() makes a number bold.
  const b = s => `<b>${s}</b>`;
  const T = {
    en: { entry: "Entry", stop: "Stop-loss", unit: q => q === 1 ? "share" : "shares",
      noCap: "Enter your capital to see the quantity.", noEntry: "Enter the price at which you plan to buy.",
      noStop: "Enter a stop-loss price. Without one, your loss has no limit you chose.",
      above: "Put the stop-loss below the entry price. This planner is for buying shares.",
      dear: "Even one share is too much for this plan. One share costs more than your capital.",
      risky: (p, l) => `Even one share is too much for this plan. One share risks ${b(p)} and your limit is ${b(l)}.`,
      loss: x => `If the stop-loss hits, you lose about ${b(x)} plus charges. `,
      few: (A, n) => `Your risk limit allows more, but ${A} buys only ${n}.`,
      ten: (x, A) => `Ten such losses in a row would cost ${b(x)}, out of ${A}.` },
    hi: { entry: "Entry", stop: "Stop-loss", unit: () => "शेयर",
      noCap: "Quantity देखने के लिए अपनी पूँजी भरें।", noEntry: "जिस भाव पर खरीदने का प्लान है, वह भरें।",
      noStop: "Stop-loss का भाव भरें। इसके बिना आपके नुकसान की कोई तय सीमा नहीं है।",
      above: "Stop-loss को entry के भाव से नीचे रखें। यह प्लानर शेयर खरीदने के लिए है।",
      dear: "इस प्लान में एक शेयर भी ज़्यादा है। एक शेयर की कीमत आपकी पूँजी से ज़्यादा है।",
      risky: (p, l) => `इस प्लान में एक शेयर भी ज़्यादा है। एक शेयर पर रिस्क ${b(p)} है और आपकी सीमा ${b(l)} है।`,
      loss: x => `Stop-loss लगा तो करीब ${b(x)} का नुकसान होगा, चार्ज अलग। `,
      few: (A, n) => `आपकी रिस्क सीमा में ज़्यादा शेयर आते हैं, पर ${A} में सिर्फ़ ${n} ही खरीद सकते हैं।`,
      ten: (x, A) => `लगातार दस बार ऐसा हुआ तो ${A} में से ${b(x)} जाएँगे।` },
    pa: { entry: "Entry", stop: "Stop-loss", unit: q => q === 1 ? "share" : "shares",
      noCap: "Quantity ਦੇਖਣ ਲਈ ਆਪਣੀ ਪੂੰਜੀ ਭਰੋ।", noEntry: "ਜਿਸ ਭਾਅ 'ਤੇ ਖਰੀਦਣ ਦਾ plan ਹੈ, ਉਹ ਭਰੋ।",
      noStop: "Stop-loss ਦਾ ਭਾਅ ਭਰੋ। ਇਸ ਤੋਂ ਬਿਨਾਂ ਤੁਹਾਡੇ ਨੁਕਸਾਨ ਦੀ ਕੋਈ ਤੈਅ ਹੱਦ ਨਹੀਂ ਹੈ।",
      above: "Stop-loss ਨੂੰ entry ਦੇ ਭਾਅ ਤੋਂ ਹੇਠਾਂ ਰੱਖੋ। ਇਹ planner share ਖਰੀਦਣ ਲਈ ਹੈ।",
      dear: "ਇਸ plan ਵਿੱਚ ਇੱਕ share ਵੀ ਜ਼ਿਆਦਾ ਹੈ। ਇੱਕ share ਦੀ ਕੀਮਤ ਤੁਹਾਡੀ ਪੂੰਜੀ ਤੋਂ ਵੱਧ ਹੈ।",
      risky: (p, l) => `ਇਸ plan ਵਿੱਚ ਇੱਕ share ਵੀ ਜ਼ਿਆਦਾ ਹੈ। ਇੱਕ share 'ਤੇ risk ${b(p)} ਹੈ ਤੇ ਤੁਹਾਡੀ ਹੱਦ ${b(l)} ਹੈ।`,
      loss: x => `Stop-loss ਲੱਗਿਆ ਤਾਂ ਕਰੀਬ ${b(x)} ਦਾ ਨੁਕਸਾਨ ਹੋਵੇਗਾ, charges ਵੱਖਰੇ। `,
      few: (A, n) => `ਤੁਹਾਡੀ risk ਦੀ ਹੱਦ ਵਿੱਚ ਵੱਧ shares ਆਉਂਦੇ ਹਨ, ਪਰ ${A} ਵਿੱਚ ਸਿਰਫ਼ ${n} ਹੀ ਖਰੀਦ ਸਕਦੇ ਹੋ।`,
      ten: (x, A) => `ਲਗਾਤਾਰ ਦਸ ਵਾਰ ਇਹੀ ਹੋਇਆ ਤਾਂ ${A} ਵਿੱਚੋਂ ${b(x)} ਜਾਣਗੇ।` }
  }[document.documentElement.lang];
  const $ = id => document.getElementById(id);
  const inr = n => "₹" + n.toLocaleString("en-IN", { maximumFractionDigits: 2 });
  const num = el => parseFloat(el.value.replace(/[^0-9.]/g, "")) || 0;
  const cap = $("cap"), entry = $("entry"), stop = $("stop"), chart = $("chart"), line = $("stopLine");
  let lo, hi; // price range on the chart

  const range = () => {
    const e = num(entry) || 500, s = num(stop);
    lo = s > 0 && s < e * .925 ? Math.max(0, s - e * .04) : e * .9;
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
    const A = num(cap), e = num(entry), s = num(stop), r = +document.querySelector("[name=risk]:checked").value;
    const ok = A > 0 && e > 0 && s > 0 && s < e;
    $("answer").classList.toggle("bad", !ok);
    $("zone").hidden = line.hidden = !ok;
    $("entryLine").style.top = y(e) + "px"; $("entryTag").textContent = T.entry + " " + inr(e);
    if (!ok) {
      $("say").textContent = !(A > 0) ? T.noCap : !(e > 0) ? T.noEntry : !(s > 0) ? T.noStop : T.above;
      return;
    }
    $("zone").style.top = y(e) + "px"; $("zone").style.height = y(s) - y(e) + "px";
    line.style.top = y(s) + "px"; $("stopTag").textContent = T.stop + " " + inr(s);
    const per = e - s, want = Math.floor(A * r / 100 / per + 1e-9), can = Math.floor(A / e), q = Math.min(want, can), loss = q * per;
    line.setAttribute("aria-valuemin", lo.toFixed(2)); line.setAttribute("aria-valuemax", e); line.setAttribute("aria-valuenow", s);
    line.setAttribute("aria-valuetext", `${inr(s)}, ${q} ${T.unit(q)}`);
    $("qty").textContent = q.toLocaleString("en-IN"); $("unit").textContent = T.unit(q);
    $("qty").style.fontSize = q > 99999 ? "40px" : "";
    $("say").innerHTML = can < 1 ? T.dear
      : q < 1 ? T.risky(inr(per), inr(A * r / 100))
      : T.loss(inr(loss)) + (want > can ? T.few(inr(A), can.toLocaleString("en-IN")) : T.ten(inr(loss * 10), inr(A)));
  }
  const all = () => { range(); candles(); draw(); };

  const tick = () => num(entry) >= 200 ? 1 : num(entry) >= 20 ? .1 : .05;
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
  [cap, entry, stop].forEach(el => { el.addEventListener("focus", halt); el.addEventListener("input", () => { halt(); all(); }); });
  cap.addEventListener("blur", () => { if (num(cap)) cap.value = num(cap).toLocaleString("en-IN"); });
  document.querySelectorAll("[name=risk]").forEach(el => el.addEventListener("change", () => { halt(); draw(); }));
  addEventListener("resize", all);

  $("days").innerHTML = Array.from({ length: 21 }, (_, i) => `<li>${i + 1}</li>`).join("");
  all();
  // One opening move: the stop-loss line slides down to its place
  if (!matchMedia("(prefers-reduced-motion:reduce)").matches && document.visibilityState === "visible") {
    const t0 = performance.now() + 350;
    setStop(495);
    const go = t => { const k = Math.min(1, Math.max(0, (t - t0) / 1100)), z = 1 - Math.pow(1 - k, 3); setStop(495 - 15 * z); intro = k < 1 ? requestAnimationFrame(go) : 0; };
    intro = requestAnimationFrame(go);
  }
})();

// Refresh (F5) opens the home page from the top. The Back button still returns to the place where the visitor was.
if (performance.getEntriesByType("navigation")[0]?.type === "reload" && !location.hash) {
  history.scrollRestoration = "manual";
  scrollTo({ top: 0, behavior: "instant" });
  addEventListener("pagehide", () => { history.scrollRestoration = "auto"; });
}
