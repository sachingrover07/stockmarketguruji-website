// Free lessons: the quiz at the end of a lesson and the progress on the lessons page.
// Kept only in this browser (localStorage "smg_les": lesson id → right answers out of 3). Nothing is sent about the answers.
(() => {
  const HI = document.documentElement.lang === "hi", PA = document.documentElement.lang === "pa", KEY = "smg_les", T = (en, hi, pa) => HI ? hi : PA && pa || en;
  let done = {}; try { done = JSON.parse(localStorage.getItem(KEY)) || {}; } catch {}
  const art = document.querySelector("[data-lesson]");
  if (art) {
    addEventListener("DOMContentLoaded", () => { if (window.SMG && SMG.count) SMG.count("lesson"); }); // account.js comes later on the page
    const qs = [...art.querySelectorAll(".qq")], res = art.querySelector("#qres"); let left = qs.length, right = 0;
    qs.forEach(q => q.addEventListener("click", e => {
      const b = e.target.closest("button"); if (!b || q.classList.contains("dn")) return;
      const all = [...q.querySelectorAll("button")], good = +q.dataset.a, ok = all.indexOf(b) === good, w = q.querySelector(".qw");
      q.classList.add("dn"); all.forEach((x, i) => { x.disabled = true; if (i === good) x.classList.add("ok"); }); if (!ok) b.classList.add("no");
      w.textContent = (ok ? T("Right. ", "सही। ", "ਸਹੀ। ") : T("Not quite. ", "सही नहीं। ", "ਸਹੀ ਨਹੀਂ। ")) + w.textContent; w.hidden = false;
      if (ok) right++;
      if (--left) return;
      const id = art.dataset.lesson, first = !(id in done); done[id] = Math.max(done[id] || 0, right);
      try { localStorage.setItem(KEY, JSON.stringify(done)); } catch {}
      res.textContent = T(`You got ${right} of ${qs.length}. This lesson is marked as done.`, `${qs.length} में से ${right} सही। यह लेसन पूरा हो गया।`, `${qs.length} ਵਿੱਚੋਂ ${right} ਸਹੀ। ਇਹ lesson ਪੂਰਾ ਹੋ ਗਿਆ।`); res.hidden = false;
      if (first && window.SMG && SMG.count) SMG.count("quiz");
    }));
  }
  const rows = [...document.querySelectorAll("[data-les]")], bar = document.getElementById("lprog");
  if (!rows.length || !bar) return;
  const n = rows.filter(r => r.dataset.les in done).length;
  rows.forEach(r => { if (r.dataset.les in done) { r.classList.add("dn"); r.querySelector(".n").textContent = "✓"; r.querySelector("small").textContent += T(` · done, ${done[r.dataset.les]} of 3`, ` · पूरा, 3 में से ${done[r.dataset.les]}`, ` · ਪੂਰਾ, 3 ਵਿੱਚੋਂ ${done[r.dataset.les]}`); } });
  bar.hidden = false; bar.querySelector("b").textContent = T(`${n} of ${rows.length} lessons done`, `${rows.length} में से ${n} लेसन पूरे`, `${rows.length} ਵਿੱਚੋਂ ${n} lessons ਪੂਰੇ`); bar.querySelector("i").style.width = n / rows.length * 100 + "%";
})();
