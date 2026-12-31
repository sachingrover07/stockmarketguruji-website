// Chart practice game (_build/chart_game.py). Every chart is made up here with random numbers: no real stock, no market data, nothing is sent.
// Ten charts in a round; the best score stays in this browser (localStorage "smg_cg").
(() => {
  // ---------- charts: a list of candles, the lines on it, the right answer, and 8 more candles for "what happened next" ----------
  const make = (rnd = Math.random) => {
    const R = (a, b) => a + rnd() * (b - a), I = n => Math.floor(rnd() * n), F = 8;
    const mix = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = I(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    // n candles along the points [[time 0..1, price], ...]; lo and hi are limits no candle goes past
    const walk = (pts, n, noise, lo = -1e9, hi = 1e9) => {
      const at = t => { let k = 1; while (k < pts.length - 1 && t > pts[k][0]) k++; const [a, p] = pts[k - 1], [b, q] = pts[k]; return p + (q - p) * Math.min(1, Math.max(0, (t - a) / (b - a))); };
      const lim = v => Math.min(hi, Math.max(lo, v)); let o = lim(pts[0][1]);
      return Array.from({ length: n }, (_, i) => { const c = lim(at((i + 1) / n) + (i === n - 1 ? 0 : R(-noise, noise))), k = { o, c, h: lim(Math.max(o, c) + R(.1, .8) * noise), l: lim(Math.min(o, c) - R(.1, .8) * noise) }; o = c; return k; });
    };
    const last = c => c[c.length - 1].c;
    const next = (c, up, amp) => walk([[0, last(c)], [.4, last(c) + (up ? 1 : -1) * amp * R(.2, .6)], [1, last(c) + (up ? 1 : -1) * amp]], F, amp * .14);
    const kinds = {
      trend(v) {
        let c, m, g; do {
          const d = v === 0 ? 1 : v === 1 ? -1 : 0, a = d ? 5 : 7, s = I(2) ? 1 : -1;
          c = walk([0, .2, .32, .55, .68, 1].map((t, i) => [t, 100 + d * 34 * t + (i % 2 ? 1 : -1) * (d ? d : s) * (i && i < 5 ? a : 0)]), 26, 2.2);
          const hi = Math.max(...c.map(k => k.h)), lo = Math.min(...c.map(k => k.l)); m = (last(c) - c[0].o) / (hi - lo); const av = a => a.reduce((x, k) => x + k.c, 0) / a.length; g = Math.abs(av(c.slice(13)) - av(c.slice(0, 13))) / (hi - lo); // second half against the first
        } while (v === 0 ? m < .7 : v === 1 ? m > -.7 : Math.abs(m) > .2 || g > .15);
        return { c, a: v, f: next(c, I(2), 10) };
      },
      line(v) { // v 0: which line is support, 1: which line is resistance
        const S = 100, T = 124, up = I(2), tt = [0, .14, .32, .5, .68, .86, 1], c = walk(tt.map((t, i) => [t, i === 0 || i === 6 ? 112 : (i + up) % 2 ? T - 1 : S + 1]), 28, 1.8, S, T);
        [1, 2, 3, 4, 5].forEach(i => { const j = Math.round(tt[i] * 28) - 1; if ((i + up) % 2) c[j].h = T; else c[j].l = S; });
        const p = [S, T, [112, S - 9, T + 9][I(3)]], o = mix([0, 1, 2]);
        return { c, lines: o.map((k, i) => ({ y: p[k], n: "ABC"[i] })), a: o.indexOf(v), f: next(c, I(2), 14) };
      },
      stop() {
        const low = R(114, 117), e = low + R(9, 11), c = walk([[0, 100], [.55, R(128, 132)], [.82, low + 1], [1, e]], 26, 1.7, 98), j = Math.round(.82 * 26) - 1;
        c.forEach((k, i) => { if (i > 9) { k.l = Math.max(k.l, low); k.o = Math.max(k.o, low); k.c = Math.max(k.c, low); k.h = Math.max(k.h, low); } }); c[j].l = low;
        const swing = Math.min(...c.slice(-10).map(k => k.l)), y = [swing - 2, e - .4 * (e - swing), e + 4.5], o = mix([0, 1, 2]), up = I(2);
        const f = up ? walk([[0, e], [.35, e - 2], [1, e + 17]], F, 1.4, y[0] + .5) : walk([[0, e], [.3, e + 2], [1, y[0] - 5]], F, 1.2);
        return { c, lines: [...o.map((k, i) => ({ y: y[k], n: "ABC"[i] })), { y: e, n: "BUY" }], a: o.indexOf(0), f, hit: up ? "safe" : "sl", low: swing };
      },
      brk(v) { // 0 closed above, 1 only the wick above, 2 did not reach
        const T = 120, c = walk([[0, 104], [.2, T - 1], [.42, 106], [.64, T - 1], [.84, 109], [1, v === 2 ? 111 : 115]], 25, 1.6, 98, T); c[4].h = T; c[15].h = T;
        const o = last(c), k = v === 0 ? { o, c: T + R(3.5, 5), h: T + R(5.5, 6.5), l: o - 1 } : v === 1 ? { o, c: T - R(2.5, 4), h: T + R(4, 6), l: o - 1 } : { o, c: T - R(6, 7), h: T - R(4, 5), l: o - 1 };
        c.push(k); return { c, lines: [{ y: T, n: "R" }], mark: true, a: v, f: next(c, I(2), 12) };
      },
      candle(v) { // 0 buyers, 1 sellers, 2 nobody
        const c = walk([[0, R(100, 110)], [.4, R(100, 110)], [.75, R(100, 110)], [1, 105]], 23, 1.8), o = last(c), b = R(8, 10);
        c.push(v === 0 ? { o, c: o + b, h: o + b + .6, l: o - .6 } : v === 1 ? { o, c: o - b, h: o + .6, l: o - b - .6 } : { o, c: o + R(-.25, .25), h: o + R(4.5, 6), l: o - R(4.5, 6) });
        return { c, mark: true, a: v, f: next(c, I(2), 10) };
      },
      rr(v) {
        const k = v + 1, r = [5, 10, 20][I(3)], e = r * (10 + I(21)), u = r / 10, up = I(2), c = walk([[0, e - 22 * u], [.35, e - 4 * u], [.6, e - 9 * u], [1, e]], 24, 1.8 * u), tg = e + k * r, sl = e - r;
        const f = up ? walk([[0, e], [.3, e - 3 * u], [1, tg + u]], F, 1.5 * u, sl + u) : walk([[0, e], [.35, e + 3 * u], [1, sl - 2 * u]], F, 1.5 * u, -1e9, tg - u);
        return { c, lines: [{ y: tg, n: "T", p: tg }, { y: e, n: "BUY", p: e }, { y: sl, n: "SL", p: sl }], a: v, f, hit: up ? "tg" : "sl" };
      },
    };
    const two = n => mix([...Array(n).keys()]).slice(0, 2);
    const q = (k, v) => ({ k, v, ...kinds[k](v) });
    return { q, round: () => { const t = two(3), b = two(3); return mix([q("trend", t[0]), q("trend", t[1]), q("line", 0), q("line", 1), q("stop"), q("stop"), q("brk", b[0]), q("brk", b[1]), q("candle", I(3)), q("rr", I(3))]); } };
  };
  if (typeof document === "undefined") { module.exports = make; return; }

  // ---------- page ----------
  const root = document.getElementById("cg"); if (!root) return;
  const lang = document.documentElement.lang, T = (en, hi, pa) => lang === "hi" ? hi : lang === "pa" ? pa : en, KEY = "smg_cg", G = make(), $ = id => document.getElementById(id);
  const ABC = ["A", "B", "C"].map(x => T("Line " + x, "लाइन " + x, "Line " + x));
  const TXT = {
    trend: { t: T("Trend", "ट्रेंड", "Trend"), l: "candlestick.html", q: () => T("Which way is this chart going?", "यह चार्ट किस तरफ़ जा रहा है?", "ਇਹ chart ਕਿਸ ਪਾਸੇ ਜਾ ਰਿਹਾ ਹੈ?"),
      o: [T("Up", "ऊपर", "ਉੱਪਰ"), T("Down", "नीचे", "ਹੇਠਾਂ"), T("Sideways", "न ऊपर, न नीचे (sideways)", "ਨਾ ਉੱਪਰ, ਨਾ ਹੇਠਾਂ (sideways)")],
      w: q => [T("Each high and each low is higher than the one before. That is an uptrend.", "हर ऊँचाई और हर गिरावट पिछली से ऊपर है। यही अपट्रेंड है।", "ਹਰ ਉਚਾਈ ਤੇ ਹਰ ਗਿਰਾਵਟ ਪਿਛਲੀ ਤੋਂ ਉੱਪਰ ਹੈ। ਇਹੀ uptrend ਹੈ।"), T("Each high and each low is lower than the one before. That is a downtrend.", "हर ऊँचाई और हर गिरावट पिछली से नीचे है। यही डाउनट्रेंड है।", "ਹਰ ਉਚਾਈ ਤੇ ਹਰ ਗਿਰਾਵਟ ਪਿਛਲੀ ਤੋਂ ਹੇਠਾਂ ਹੈ। ਇਹੀ downtrend ਹੈ।"), T("Price keeps coming back to the same place. That is a sideways market.", "भाव बार-बार उसी जगह लौट आता है। यही sideways मार्केट है।", "ਭਾਅ ਵਾਰ-ਵਾਰ ਉਸੇ ਥਾਂ ਵਾਪਸ ਆਉਂਦਾ ਹੈ। ਇਹੀ sideways market ਹੈ।")][q.a] },
    line: { t: T("Support and resistance", "सपोर्ट और रेजिस्टेंस", "Support ਤੇ resistance"), l: "support-resistance.html", q: q => q.v ? T("Which line is the resistance?", "रेजिस्टेंस कौन सी लाइन है?", "Resistance ਕਿਹੜੀ line ਹੈ?") : T("Which line is the support?", "सपोर्ट कौन सी लाइन है?", "Support ਕਿਹੜੀ line ਹੈ?"), o: ABC,
      w: q => q.v ? T("Price came up to this line again and again and turned down. That is resistance.", "भाव बार-बार इस लाइन तक ऊपर आया और नीचे मुड़ गया। यही रेजिस्टेंस है।", "ਭਾਅ ਵਾਰ-ਵਾਰ ਇਸ line ਤੱਕ ਉੱਪਰ ਆਇਆ ਤੇ ਹੇਠਾਂ ਮੁੜ ਗਿਆ। ਇਹੀ resistance ਹੈ।") : T("Price fell to this line again and again and turned up. That is support.", "भाव बार-बार इस लाइन तक गिरा और ऊपर मुड़ गया। यही सपोर्ट है।", "ਭਾਅ ਵਾਰ-ਵਾਰ ਇਸ line ਤੱਕ ਡਿੱਗਿਆ ਤੇ ਉੱਪਰ ਮੁੜ ਗਿਆ। ਇਹੀ support ਹੈ।") },
    stop: { t: T("Stop loss", "स्टॉप लॉस", "Stop loss"), l: "order-types.html", q: () => T("Buy is at the BUY line. Which line suits the stop loss best?", "खरीद BUY लाइन पर है। स्टॉप लॉस के लिए सबसे सही लाइन कौन सी है?", "ਖਰੀਦ BUY line 'ਤੇ ਹੈ। Stop loss ਲਈ ਸਭ ਤੋਂ ਸਹੀ line ਕਿਹੜੀ ਹੈ?"), o: ABC,
      w: () => T("Just below the last low. Too close, and a normal move hits it. Above the buy price, it is not a stop loss at all.", "पिछली गिरावट के ठीक नीचे। बहुत पास हो तो मामूली हलचल में ही लग जाता है। खरीद से ऊपर हो तो वह स्टॉप लॉस है ही नहीं।", "ਪਿਛਲੀ ਗਿਰਾਵਟ ਦੇ ਠੀਕ ਹੇਠਾਂ। ਬਹੁਤ ਨੇੜੇ ਹੋਵੇ ਤਾਂ ਆਮ ਹਿਲਜੁਲ ਵਿੱਚ ਹੀ ਲੱਗ ਜਾਂਦਾ ਹੈ। ਖਰੀਦ ਤੋਂ ਉੱਪਰ ਹੋਵੇ ਤਾਂ ਉਹ stop loss ਹੈ ਹੀ ਨਹੀਂ।") },
    brk: { t: T("Breakout", "ब्रेकआउट", "Breakout"), l: "support-resistance.html", q: () => T("Did the marked candle break out above line R?", "क्या निशान वाली कैंडल ने लाइन R के ऊपर ब्रेकआउट दिया?", "ਕੀ ਨਿਸ਼ਾਨ ਵਾਲੀ candle ਨੇ line R ਦੇ ਉੱਪਰ breakout ਦਿੱਤਾ?"),
      o: [T("Yes, it closed above", "हाँ, ऊपर बंद हुई", "ਹਾਂ, ਉੱਪਰ ਬੰਦ ਹੋਈ"), T("No, only the wick went above", "नहीं, सिर्फ़ विक ऊपर गई", "ਨਹੀਂ, ਸਿਰਫ਼ wick ਉੱਪਰ ਗਈ"), T("No, it did not reach the line", "नहीं, लाइन तक पहुँची ही नहीं", "ਨਹੀਂ, line ਤੱਕ ਪਹੁੰਚੀ ਹੀ ਨਹੀਂ")],
      w: q => [T("The body closed above the line. Many traders call that a breakout, and still keep a stop loss.", "कैंडल की बॉडी लाइन के ऊपर बंद हुई। इसे ब्रेकआउट कहते हैं, फिर भी स्टॉप लॉस ज़रूरी है।", "Candle ਦੀ body line ਦੇ ਉੱਪਰ ਬੰਦ ਹੋਈ। ਇਸ ਨੂੰ breakout ਕਹਿੰਦੇ ਹਨ, ਫਿਰ ਵੀ stop loss ਜ਼ਰੂਰੀ ਹੈ।"), T("Price went above the line but closed below it. Wait for the close.", "भाव लाइन के ऊपर गया, पर बंद नीचे हुआ। कैंडल बंद होने का इंतज़ार करें।", "ਭਾਅ line ਦੇ ਉੱਪਰ ਗਿਆ, ਪਰ ਬੰਦ ਹੇਠਾਂ ਹੋਇਆ। Candle ਬੰਦ ਹੋਣ ਦੀ ਉਡੀਕ ਕਰੋ।"), T("Even the top of the candle is below the line. Nothing has broken yet.", "कैंडल का सबसे ऊपरी हिस्सा भी लाइन के नीचे है। अभी कुछ नहीं टूटा।", "Candle ਦਾ ਸਭ ਤੋਂ ਉੱਪਰਲਾ ਹਿੱਸਾ ਵੀ line ਦੇ ਹੇਠਾਂ ਹੈ। ਹਾਲੇ ਕੁਝ ਨਹੀਂ ਟੁੱਟਿਆ।")][q.a] },
    candle: { t: T("Reading a candle", "कैंडल पढ़ना", "Candle ਪੜ੍ਹਨਾ"), l: "candlestick.html", q: () => T("What does the marked candle show?", "निशान वाली कैंडल क्या बताती है?", "ਨਿਸ਼ਾਨ ਵਾਲੀ candle ਕੀ ਦੱਸਦੀ ਹੈ?"),
      o: [T("Buyers were strong", "खरीदने वाले भारी रहे", "ਖਰੀਦਣ ਵਾਲੇ ਭਾਰੀ ਰਹੇ"), T("Sellers were strong", "बेचने वाले भारी रहे", "ਵੇਚਣ ਵਾਲੇ ਭਾਰੀ ਰਹੇ"), T("Nobody won", "कोई नहीं जीता", "ਕੋਈ ਨਹੀਂ ਜਿੱਤਿਆ")],
      w: q => [T("A long green body: it closed far above its open.", "लंबी हरी बॉडी: खुलने से बहुत ऊपर बंद हुई।", "ਲੰਬੀ ਹਰੀ body: ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਹੁਤ ਉੱਪਰ ਬੰਦ ਹੋਈ।"), T("A long red body: it closed far below its open.", "लंबी लाल बॉडी: खुलने से बहुत नीचे बंद हुई।", "ਲੰਬੀ ਲਾਲ body: ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਹੁਤ ਹੇਠਾਂ ਬੰਦ ਹੋਈ।"), T("Open and close are almost the same, with wicks on both sides. This is called a doji.", "खुलना और बंद होना लगभग एक ही भाव पर, दोनों तरफ़ विक। इसे डोजी कहते हैं।", "ਖੁੱਲ੍ਹਣਾ ਤੇ ਬੰਦ ਹੋਣਾ ਲਗਭਗ ਇੱਕੋ ਭਾਅ 'ਤੇ, ਦੋਵੇਂ ਪਾਸੇ wick। ਇਸ ਨੂੰ doji ਕਹਿੰਦੇ ਹਨ।")][q.a] },
    rr: { t: T("Risk : reward", "रिस्क : रिवॉर्ड", "Risk : reward"), l: "risk-reward.html", q: () => T("What is the risk : reward of this plan?", "इस प्लान का रिस्क : रिवॉर्ड कितना है?", "ਇਸ plan ਦਾ risk : reward ਕਿੰਨਾ ਹੈ?"), o: ["1 : 1", "1 : 2", "1 : 3"],
      w: q => { const [t, e, s] = q.lines.map(l => l.p); return T(`Risk ₹${e} − ₹${s} = ₹${e - s}. Reward ₹${t} − ₹${e} = ₹${t - e}. So it is 1 : ${q.a + 1}.`, `रिस्क ₹${e} − ₹${s} = ₹${e - s}। रिवॉर्ड ₹${t} − ₹${e} = ₹${t - e}। यानी 1 : ${q.a + 1}।`, `Risk ₹${e} − ₹${s} = ₹${e - s}। Reward ₹${t} − ₹${e} = ₹${t - e}। ਯਾਨੀ 1 : ${q.a + 1}।`); } },
  };
  const after = q => q.hit === "safe" ? T("This time price went up and the stop loss was not hit.", "इस बार भाव ऊपर गया और स्टॉप लॉस नहीं लगा।", "ਇਸ ਵਾਰ ਭਾਅ ਉੱਪਰ ਗਿਆ ਤੇ stop loss ਨਹੀਂ ਲੱਗਿਆ।")
    : q.hit === "sl" ? T("This time the stop loss was hit. A small planned loss is part of trading.", "इस बार स्टॉप लॉस लग गया। छोटा और तय नुकसान ट्रेडिंग का हिस्सा है।", "ਇਸ ਵਾਰ stop loss ਲੱਗ ਗਿਆ। ਛੋਟਾ ਤੇ ਤੈਅ ਨੁਕਸਾਨ trading ਦਾ ਹਿੱਸਾ ਹੈ।")
    : q.hit === "tg" ? T("This time the target came first. It will not always.", "इस बार टारगेट पहले आया। हर बार ऐसा नहीं होगा।", "ਇਸ ਵਾਰ target ਪਹਿਲਾਂ ਆਇਆ। ਹਰ ਵਾਰ ਇੰਝ ਨਹੀਂ ਹੋਵੇਗਾ।")
    : q.f[7].c > q.c[q.c.length - 1].c ? T("This time price went up. The same chart can also go down.", "इस बार भाव ऊपर गया। ऐसा ही चार्ट नीचे भी जा सकता है।", "ਇਸ ਵਾਰ ਭਾਅ ਉੱਪਰ ਗਿਆ। ਅਜਿਹਾ ਹੀ chart ਹੇਠਾਂ ਵੀ ਜਾ ਸਕਦਾ ਹੈ।")
    : T("This time price went down. The same chart can also go up.", "इस बार भाव नीचे गया। ऐसा ही चार्ट ऊपर भी जा सकता है।", "ਇਸ ਵਾਰ ਭਾਅ ਹੇਠਾਂ ਗਿਆ। ਅਜਿਹਾ ਹੀ chart ਉੱਪਰ ਵੀ ਜਾ ਸਕਦਾ ਹੈ।");

  const W = 360, H = 270, RM = 58, COL = { A: "#f5c451", B: "#93c5fd", C: "#f0abfc", BUY: "#e2e8f0", R: "#f5c451", T: "#4ade80", SL: "#f87171" };
  function chart(q, shown) { // shown: how many of the next candles are visible
    const all = [...q.c, ...q.f], ys = [...all.flatMap(k => [k.h, k.l]), ...(q.lines || []).map(l => l.y)], hi = Math.max(...ys), lo = Math.min(...ys), step = (W - RM - 12) / all.length, bw = Math.max(4, step * .66);
    const Y = p => 16 + (hi - p) / (hi - lo) * (H - 32), X = i => 10 + step * (i + .5), n = q.c.length, f = v => v.toFixed(1);
    let s = shown ? `<rect x="${f(X(n) - step / 2)}" y="0" width="${f(step * 8)}" height="${H}" fill="#fff" opacity=".06"/>` : "";
    if (q.mark) s += `<rect x="${f(X(n - 1) - step * .8)}" y="${f(Y(q.c[n - 1].h) - 7)}" width="${f(step * 1.6)}" height="${f(Y(q.c[n - 1].l) - Y(q.c[n - 1].h) + 14)}" rx="4" fill="none" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 3"/>`;
    all.slice(0, n + shown).forEach((k, i) => { const c = k.c >= k.o ? "#22c55e" : "#ef4444", t = Y(Math.max(k.o, k.c)); s += `<path d="M${f(X(i))} ${f(Y(k.h))}V${f(Y(k.l))}" stroke="${c}" stroke-width="1.3"/><rect x="${f(X(i) - bw / 2)}" y="${f(t)}" width="${f(bw)}" height="${f(Math.max(1.4, Y(Math.min(k.o, k.c)) - t))}" rx="1" fill="${c}"/>`; });
    for (const l of q.lines || []) { const y = f(Y(l.y)), c = COL[l.n], x = W - RM + 2; s += `<path d="M6 ${y}H${x}" stroke="${c}" stroke-width="1.6" stroke-dasharray="6 5"/><rect x="${x}" y="${f(Y(l.y) - 9)}" width="${RM - 5}" height="18" rx="5" fill="${c}"/><text x="${x + (RM - 5) / 2}" y="${f(Y(l.y) + 4.3)}" text-anchor="middle" font-size="12" font-weight="800" fill="#0b1b33">${l.p ? (l.n === "BUY" ? "" : l.n + " ") + "₹" + l.p : l.n}</text>${l.p && l.n === "BUY" ? `<text x="${x - 5}" y="${f(Y(l.y) - 5)}" text-anchor="end" font-size="12" font-weight="800" fill="${c}">BUY</text>` : ""}`; }
    $("cgc").innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${T("Made-up practice chart", "बनाया हुआ प्रैक्टिस चार्ट", "ਬਣਾਇਆ ਹੋਇਆ practice chart")}">${s}</svg>`;
  }
  const best = () => { try { return Math.min(10, +JSON.parse(localStorage.getItem(KEY)).b || 0); } catch { return 0; } };
  let deck, at, score, miss, timer;
  const bar = () => { $("cgn").textContent = T(`Chart ${Math.min(at + 1, 10)} of 10`, `10 में से चार्ट ${Math.min(at + 1, 10)}`, `10 ਵਿੱਚੋਂ chart ${Math.min(at + 1, 10)}`); $("cgs").textContent = T(`Right: ${score}`, `सही: ${score}`, `ਸਹੀ: ${score}`); };
  function start() { deck = G.round(); at = score = 0; miss = []; $("cge").hidden = true; $("cgp").hidden = false; ask(); }
  function ask() {
    clearInterval(timer); const q = deck[at], t = TXT[q.k]; bar(); chart(q, 0); $("cgq").textContent = t.q(q); $("cgf").hidden = true;
    $("cgo").replaceChildren(...t.o.map((x, i) => { const b = document.createElement("button"); b.type = "button"; b.textContent = x; b.addEventListener("click", () => answer(i)); return b; }));
  }
  function answer(i) {
    const q = deck[at], t = TXT[q.k], ok = i === q.a, bs = [...$("cgo").children]; if (bs[0].disabled) return;
    bs.forEach((b, j) => { b.disabled = true; if (j === q.a) b.className = "ok"; else if (j === i) b.className = "no"; });
    if (ok) score++; else if (!miss.includes(q.k)) miss.push(q.k);
    bar(); $("cgr").textContent = ok ? T("Right!", "सही!", "ਸਹੀ!") : T("Not quite. Right answer: ", "सही नहीं। सही जवाब: ", "ਸਹੀ ਨਹੀਂ। ਸਹੀ ਜਵਾਬ: ") + t.o[q.a]; $("cgr").className = ok ? "ok" : "no";
    $("cgw").textContent = t.w(q); $("cga").textContent = after(q); $("cgx").textContent = at === 9 ? T("See my result", "मेरा नतीजा देखें", "ਮੇਰਾ ਨਤੀਜਾ ਦੇਖੋ") : T("Next chart", "अगला चार्ट", "ਅਗਲਾ chart"); $("cgf").hidden = false; $("cgx").focus({ preventScroll: true });
    let n = 0; if (matchMedia("(prefers-reduced-motion: reduce)").matches) return chart(q, 8);
    timer = setInterval(() => { chart(q, ++n); if (n === 8) clearInterval(timer); }, 160);
  }
  function end() {
    clearInterval(timer); const old = best(), top = Math.max(old, score); try { localStorage.setItem(KEY, JSON.stringify({ b: top })); } catch {}
    $("cgp").hidden = true; $("cge").hidden = false; $("cgz").textContent = T(`${score} of 10 right`, `10 में से ${score} सही`, `10 ਵਿੱਚੋਂ ${score} ਸਹੀ`);
    $("cgb").textContent = score > old ? T("Your best score so far.", "अब तक का आपका सबसे अच्छा स्कोर।", "ਹੁਣ ਤੱਕ ਦਾ ਤੁਹਾਡਾ ਸਭ ਤੋਂ ਵਧੀਆ score।") : T(`Your best: ${top} of 10.`, `आपका सबसे अच्छा: 10 में से ${top}।`, `ਤੁਹਾਡਾ ਸਭ ਤੋਂ ਵਧੀਆ: 10 ਵਿੱਚੋਂ ${top}।`);
    $("cgm").hidden = !miss.length; $("cgl").replaceChildren(...miss.map(k => { const a = document.createElement("a"); a.href = TXT[k].l; a.textContent = TXT[k].t + " →"; return a; }));
    $("cge").focus({ preventScroll: true }); root.scrollIntoView({ block: "start" });
  }
  $("cgx").addEventListener("click", () => { if (++at < 10) { ask(); root.scrollIntoView({ block: "start" }); $("cgq").focus({ preventScroll: true }); } else end(); });
  $("cgagain").addEventListener("click", () => { start(); root.scrollIntoView({ block: "start" }); });
  $("cgshare").addEventListener("click", () => {
    const url = "https://stockmarketguruji.co.in/" + (lang === "en" ? "" : lang + "/") + "chart-game.html", text = T(`I got ${score} of 10 in the chart practice game. How many can you get?`, `चार्ट प्रैक्टिस गेम में मेरे 10 में से ${score} सही। आपके कितने होंगे?`, `Chart practice game ਵਿੱਚ ਮੇਰੇ 10 ਵਿੱਚੋਂ ${score} ਸਹੀ। ਤੁਹਾਡੇ ਕਿੰਨੇ ਹੋਣਗੇ?`);
    navigator.share ? navigator.share({ text, url }).catch(() => {}) : open("https://wa.me/?text=" + encodeURIComponent(text + " " + url), "_blank", "noopener");
  });
  start();
})();
