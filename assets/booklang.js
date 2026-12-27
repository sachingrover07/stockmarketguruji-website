// The language of the books: the box that asks for it, and the last choice. Used by the shop, the home page and the reader (book.js).
// A link with data-book="3" opens the box first; the book then opens with ?lang=en, hi or hl (Hinglish).
window.SMGLANG = (() => {
  const L = { en: ["English", "Read in English"], hi: ["हिंदी", "हिंदी में पढ़ें"], hl: ["Hinglish", "Hindi in English letters"] }, ok = l => Object.hasOwn(L, l || "");
  const get = k => { try { const v = localStorage.getItem("smg_bl" + k); return ok(v) ? v : ""; } catch { return ""; } }, put = (k, l) => { try { localStorage.setItem("smg_bl" + k, l); } catch {} };
  // full: the languages in which every chapter is ready. In the others only Chapter 1 is, and the box says so.
  function ask(k, title, full, done) {
    document.getElementById("smgBl")?.remove();
    const d = document.createElement("dialog"), last = get(k); d.id = "smgBl"; d.className = "bld"; d.setAttribute("aria-labelledby", "smgBlH");
    d.innerHTML = `<button class="blx" type="button" aria-label="Close">×</button><small></small><h2 id="smgBlH">Which Language Do You Want to Read In?</h2>${document.documentElement.lang === "pa" ? `<p lang="pa">ਤੁਸੀਂ ਕਿਤਾਬ ਕਿਹੜੀ ਭਾਸ਼ਾ ਵਿੱਚ ਪੜ੍ਹਨੀ ਹੈ?</p>` : `<p lang="hi">आप किस भाषा में पढ़ना चाहते हैं?</p>`}<div class="blo3">${Object.entries(L).map(([l, [n, s]]) => `<button type="button" data-l="${l}"${l === last ? ' class="was"' : ""}><b lang="${l === "hi" ? "hi" : "en"}">${n}</b><span lang="${l === "hi" ? "hi" : "en"}">${s}</span><em>${full.includes(l) ? "Full book" : "Chapter 1 ready"}</em></button>`).join("")}</div>${full.length < 3 ? `<p class="bln">Chapters that are not ready in your language open in Hinglish.</p>` : ""}<p class="bln">You can change the language any time inside the book.</p>`;
    d.querySelector("small").textContent = title; let pick = "";
    d.onclick = e => { const b = e.target.closest("[data-l]"); if (b) { pick = b.dataset.l; put(k, pick); d.close(); } else if (e.target === d || e.target.closest(".blx")) d.close(); };
    d.onclose = () => { d.remove(); done(pick); };
    document.body.append(d); d.showModal(); (d.querySelector(".was") || d.querySelector("[data-l]")).focus();
  }
  document.addEventListener("click", e => {
    const a = e.target.closest("a[data-book]"); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return; e.preventDefault();
    ask(a.dataset.book, a.dataset.t, a.dataset.full.split(","), l => { if (l) { const u = new URL(a.href); u.searchParams.set("lang", l); location.href = u; } });
  });
  return { L, ok, get, put, ask };
})();
