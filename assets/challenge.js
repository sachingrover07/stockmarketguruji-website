// The 21-day discipline challenge (_build/challenge.py). Kept only in this browser: localStorage "smg_c21" = { d: [date of each finished day], n: { day: note } }.
// One day opens per date. A missed date does not reset anything.
(() => {
  const root = document.getElementById("ch"); if (!root) return;
  const lang = document.documentElement.lang, T = (en, hi, pa) => lang === "hi" ? hi : lang === "pa" ? pa : en, KEY = "smg_c21", N = 21;
  const $ = id => document.getElementById(id), rows = [...root.querySelectorAll(".chd")], dots = [...root.querySelectorAll(".chg a")], share = $("chshare"), reset = $("chreset");
  const today = () => { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
  const load = () => { let s; try { s = JSON.parse(localStorage.getItem(KEY)); } catch {} return { d: Array.isArray(s?.d) ? s.d.slice(0, N) : [], n: s?.n && typeof s.n === "object" ? s.n : {} }; };
  const save = s => { try { localStorage.setItem(KEY, JSON.stringify(s)); return true; } catch { return false; } };
  const btn = r => r.querySelector("button"), box = r => r.querySelector("textarea");
  let shown = "";
  function draw() {
    const s = load(), n = s.d.length, t = today(), did = n > 0 && s.d[n - 1] === t, now = did || n === N ? 0 : n + 1;
    rows.forEach((r, i) => {
      const k = i + 1, ok = k <= n, b = btn(r), undo = did && k === n;
      r.classList.toggle("ok", ok); r.classList.toggle("now", k === now); r.querySelector(".n").textContent = ok ? "✓" : k;
      b.disabled = !undo && k !== now; b.className = "btn " + (undo ? "ghost" : "primary");
      b.textContent = undo ? T("Undo today's tick", "आज का टिक हटाएँ", "ਅੱਜ ਦਾ tick ਹਟਾਓ") : ok ? T("Done", "हो गया", "ਹੋ ਗਿਆ") : k === now ? T("Done for today", "आज का काम हो गया", "ਅੱਜ ਦਾ ਕੰਮ ਹੋ ਗਿਆ")
        : did && k === n + 1 ? T("Opens tomorrow", "कल खुलेगा", "ਕੱਲ੍ਹ ਖੁੱਲ੍ਹੇਗਾ") : T(`Finish day ${k - 1} first`, `पहले दिन ${k - 1} पूरा करें`, `ਪਹਿਲਾਂ ਦਿਨ ${k - 1} ਪੂਰਾ ਕਰੋ`);
      dots[i].classList.toggle("ok", ok); dots[i].classList.toggle("now", k === now);
      if (document.activeElement !== box(r)) box(r).value = s.n[k] || "";
    });
    $("chs").textContent = n === N ? T("All 21 days done!", "पूरे 21 दिन हो गए!", "ਪੂਰੇ 21 ਦਿਨ ਹੋ ਗਏ!")
      : did ? T(`${n} of 21 done. Come back tomorrow for day ${n + 1}.`, `21 में से ${n} दिन पूरे। दिन ${n + 1} के लिए कल आएँ।`, `21 ਵਿੱਚੋਂ ${n} ਦਿਨ ਪੂਰੇ। ਦਿਨ ${n + 1} ਲਈ ਕੱਲ੍ਹ ਆਓ।`)
      : n ? T(`${n} of 21 done. Today is day ${now}.`, `21 में से ${n} दिन पूरे। आज दिन ${now} है।`, `21 ਵਿੱਚੋਂ ${n} ਦਿਨ ਪੂਰੇ। ਅੱਜ ਦਿਨ ${now} ਹੈ।`)
      : T("Day 1 is open. Start today.", "पहला दिन खुला है। आज ही शुरू करें।", "ਪਹਿਲਾ ਦਿਨ ਖੁੱਲ੍ਹਾ ਹੈ। ਅੱਜ ਹੀ ਸ਼ੁਰੂ ਕਰੋ।");
    $("chf").hidden = n < N;
    $("chl").replaceChildren(...rows.flatMap((r, i) => { if (!s.n[i + 1]) return []; const l = document.createElement("li"), b = document.createElement("b"); b.textContent = r.querySelector("h3").textContent; l.append(b, s.n[i + 1]); return [l]; })); reset.hidden = !n && !Object.keys(s.n).length;
    const at = t + n; if (shown.slice(0, 10) !== t) rows.forEach((r, i) => { r.open = i + 1 === (now || n) && n < N; }); shown = at;
  }
  rows.forEach((r, i) => {
    r.querySelector(".chi").hidden = false;
    btn(r).addEventListener("click", () => {
      const s = load(), n = s.d.length, t = today(), did = n > 0 && s.d[n - 1] === t;
      if (did && i + 1 === n) s.d.pop(); else if (!did && i === n) s.d.push(t); else return draw(); // another tab was ahead
      if (!save(s)) { $("chs").textContent = T("This browser is not letting us save. Please open the page in a normal window.", "यह ब्राउज़र सेव नहीं करने दे रहा। पेज को सामान्य विंडो में खोलें।", "ਇਹ browser save ਨਹੀਂ ਕਰਨ ਦੇ ਰਿਹਾ। Page ਨੂੰ ਆਮ window ਵਿੱਚ ਖੋਲ੍ਹੋ।"); $("chs").scrollIntoView({ block: "center" }); return; }
      draw(); if (s.d.length === N) $("chf").focus();
    });
    box(r).addEventListener("input", () => { const s = load(), v = box(r).value; if (v.trim()) s.n[i + 1] = v; else delete s.n[i + 1]; save(s); reset.hidden = !s.d.length && !Object.keys(s.n).length; });
  });
  dots.forEach((a, i) => a.addEventListener("click", () => { rows[i].open = true; }));
  reset.addEventListener("click", () => {
    if (!confirm(T("This deletes all your ticks and notes on this device. Start again?", "इससे इस डिवाइस के सारे टिक और नोट मिट जाएँगे। फिर से शुरू करें?", "ਇਸ ਨਾਲ ਇਸ device ਦੇ ਸਾਰੇ tick ਤੇ notes ਮਿਟ ਜਾਣਗੇ। ਫਿਰ ਤੋਂ ਸ਼ੁਰੂ ਕਰੀਏ?"))) return;
    try { localStorage.removeItem(KEY); } catch {} shown = ""; draw(); scrollTo({ top: 0 });
  });
  const url = "https://stockmarketguruji.co.in/" + (lang === "en" ? "" : lang + "/") + "discipline-challenge.html"; // never the notes
  const text = T("I am doing the free 21-day trading discipline challenge. One small task a day.", "मैं फ्री 21 दिन का ट्रेडिंग डिसिप्लिन चैलेंज कर रहा/रही हूँ। रोज़ एक छोटा काम।", "ਮੈਂ ਫ੍ਰੀ 21 ਦਿਨਾਂ ਦਾ trading discipline challenge ਕਰ ਰਿਹਾ/ਰਹੀ ਹਾਂ। ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ।");
  share.hidden = false;
  share.addEventListener("click", () => navigator.share ? navigator.share({ text, url }).catch(() => {}) : open("https://wa.me/?text=" + encodeURIComponent(text + " " + url), "_blank", "noopener"));
  addEventListener("visibilitychange", () => { if (!document.hidden) draw(); }); // the page was left open overnight
  addEventListener("storage", e => { if (e.key === KEY || e.key === null) draw(); });
  draw();
})();
