// The book page. Chapter 1 is in the page; the other chapters come from the server (Worker, /acc/book/read) only for members who bought the book.
(() => {
  const B = window.SMGBOOK, $ = i => document.getElementById(i), h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
  const free = [...$("bFree").content.children].map(x => x.innerHTML), page = $("bPage"), S = window.SMG || {};
  const got = new Map([[1, { p: free }]]), N = B.ch.length;
  let user = null, mail = "", at = [0, 0], timer = 0, run = 0, fail = ""; // at = [chapter, page]; chapter 0 is the cover
  const own = () => !!user?.book?.on, me0 = S.uid?.() || "", logged = () => !!me0;
  const len = n => n === 0 ? 1 : n === 1 || own() ? B.ch[n - 1].p : 1;
  function device() { let d = get("smg_bdev", ""); if (!/^[a-z0-9-]{16,64}$/.test(d)) { d = crypto.randomUUID ? crypto.randomUUID() : [...crypto.getRandomValues(new Uint8Array(16))].map(x => x.toString(16).padStart(2, "0")).join(""); put("smg_bdev", d); } return d; }
  const devName = () => { const u = navigator.userAgent; return /iPhone/.test(u) ? "iPhone" : /iPad/.test(u) ? "iPad" : /Android/.test(u) ? "Android phone" : /Windows/.test(u) ? "Windows computer" : /Mac/.test(u) ? "Mac" : "Device"; };
  const say = e => ({ net: "Internet nahi chal raha. Dekhkar phir koshish karo.", slow: "Bahut baar koshish hui. Thodi der baad phir karo.", session: "Phir se login karo.", utr: "UTR number dekho. Yeh aam taur par 12 ank ka hota hai.", used: "Yeh UTR pehle hi istemaal ho chuka hai.", moves: "30 din mein sirf do baar device hataye ja sakte hain. Madad chahiye to humse sampark karo." })[e] || "Kuch gadbad hui. Thodi der baad phir koshish karo.";

  const head = n => `<div class="bhd"><em>Chapter ${n}</em><h2>${B.ch[n - 1].t}</h2><p>${B.ch[n - 1].s}</p></div>`;
  const cover = () => `<section class="bpage bcover in">${$("bCover").innerHTML}<h2>${B.t}</h2><p>${N} chapter, seedhi bhasha, chart, checklist aur chhote sawaal. Zero se samajh tak.</p><p class="by">Stock Market Guru Ji</p><button class="bgo" type="button" data-go="${resume() ? "resume" : "start"}">${resume() ? "Wahin se aage padho" : "Chapter 1 free padho"}</button>${own() ? "" : `<p style="margin-top:16px">Poori kitaab ₹${B.price}, ek baar ka payment</p>`}</section>`;
  const resume = () => { const r = get("smg_bk", null); return Array.isArray(r) && r[0] >= 1 && r[0] <= N && (r[0] === 1 || own()) && r[1] < B.ch[r[0] - 1].p ? r : null; };
  const paper = (html, paid) => `<section class="bpage in${paid ? " paid" : ""}">${html}${paid ? `<div class="bwm" aria-hidden="true">${`<span>${h(mail)}</span>`.repeat(10)}</div>` : ""}<div class="bft"><span>Sirf padhai ke liye, trading salah nahi</span><span>${at[0]}.${at[1] + 1}</span></div></section>`;

  const offer = `<h3>Poori kitaab kholo</h3><div class="pr">₹${B.price}</div><p>Ek baar ka payment. Har mahine kuch nahi.</p><ul><li>Saare ${N} chapter, chart aur sawaal ke saath</li><li>Aapke 2 device par, jaise phone aur computer</li><li>Sirf website par khulti hai. PDF nahi milti</li></ul>`;
  function lock(n) {
    const b = user?.book, y = b?.pay, top = head(n) + `<div class="block">`;
    if (logged() && !user) return top + (fail ? `<div class="bwait bad">${say(fail)}</div><button class="bgo" type="button" data-go="again">Phir koshish karo</button></div>` : "<p>Aapka account khul raha hai…</p></div>");
    if (!logged()) return top + offer + `<p><b>Pehle Google se login karo:</b></p><div class="gb" id="bGb"></div><p class="bst" id="bSt" role="status"></p><small>Chapter 1 free hai, login ke bina. Kharidne se pehle use padh lo.</small></div>`;
    if (!user.done) return top + offer + `<div class="gb"><a href="account.html?next=book.html">Apni jaankari poori karo</a></div></div>`;
    if (y?.st === "wait") return top + `<div class="bwait"><b>Payment ki jaanch ho rahi hai</b><br>UTR ${h(y.utr)}. Aam taur par 24 ghante mein, Somvaar se Shanivaar. Yeh page apne aap khul jayega.</div><p>Tab tak <button class="blk" type="button" data-ch="1">Chapter 1 padho</button></p></div>`;
    return top + offer + (y?.st === "no" ? `<div class="bwait bad">UTR ${h(y.utr)} wala payment nahi mila. Number dekhkar phir bhejo, ya <a href="contact.html">humse sampark karo</a>.</div>` : "") +
      `<div class="bqr"><img src="img/upi-qr.jpg" width="150" height="152" alt="Stock Market Guru Ji ka UPI QR code"><ol><li>Kisi bhi UPI app se scan karke <b>₹${B.price}</b> bhejo.</li><li>Payment ki jaankari se UTR number copy karo.</li><li>Neeche daalo. Hum jaanchkar kitaab khol dete hain.</li></ol></div><a class="blk" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">Phone par ho? QR download karo</a>
      <form id="bPay"><label class="bf">UTR / transaction number<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="UPI app se 12 ank ka number"></label><button class="bgo" type="submit">Jaanch ke liye bhejo</button><p class="bst" id="bSt" role="status"></p></form><small>Payment wapas nahi hota (<a href="policies.html#refund">Refund Policy</a>), isliye pehle Chapter 1 padh lo. Kitaab sirf aapke liye hai: share karne par band ho sakti hai. UPI PIN ya OTP kabhi kisi ko mat batao.</small></div>`;
  }
  const devices = (n, list) => head(n) + `<div class="block"><h3>Yeh teesra device hai</h3><p>Kitaab 2 device par chalti hai. Yahan padhne ke liye ek purana device hatao.</p>${list.map(d => `<div class="bdev"><span>${h(d.name)}</span><button class="blk" type="button" data-rm="${h(d.id)}">Hatao</button></div>`).join("")}<p class="bst" id="bSt" role="status"></p><small>30 din mein sirf 2 baar device hata sakte ho.</small></div>`;

  async function show(top = true) {
    const me = ++run, [n, k] = at; clearTimeout(timer);
    let html;
    if (!n) html = cover();
    else if (n > 1 && !own()) { html = paper(lock(n)); if (user?.book?.pay?.st === "wait") timer = setTimeout(check, 45000); }
    else if (got.has(n)) html = paper(got.get(n).p[k] || got.get(n).p[0], n > 1);
    else {
      page.innerHTML = paper(head(n) + "<p>Chapter khul raha hai…</p>"); bar();
      const o = await S.call("book/read", { device: device(), name: devName(), ch: n });
      if (me !== run) return;
      if (o.ok) { mail = o.email; got.set(n, o); html = paper(o.p[k] || o.p[0], true); }
      else if (o.error === "devices") html = paper(devices(n, o.devices));
      else if (o.error === "buy") { user = { ...user, book: { ...user.book, on: false } }; return show(top); }
      else html = paper(head(n) + `<div class="bwait bad">${o.error === "soon" ? "Yeh chapter jald aa raha hai." : say(o.error)}</div><button class="bgo" type="button" data-go="again">Phir koshish karo</button>`);
    }
    page.innerHTML = html; bar(); fill();
    if (n && (n === 1 || own())) put("smg_bk", at);
    const g = $("bGb"); if (g) S.login ? S.login(g, $("bSt"), "book.html") : g.textContent = "Login abhi nahi chal raha.";
    if (top) { const y = $("book").getBoundingClientRect().top + scrollY - 68; if (scrollY > y) scrollTo(0, y); }
  }
  function bar() {
    const [n, k] = at, all = B.ch.reduce((a, c) => a + c.p, 0), done = B.ch.slice(0, Math.max(0, n - 1)).reduce((a, c) => a + c.p, 0) + (n ? k + 1 : 0);
    $("bWhere").textContent = n ? `Chapter ${n} / ${N}` : "Cover"; $("bBar").style.width = done / all * 100 + "%";
    $("bNo").textContent = n ? `Page ${k + 1} / ${len(n)}` : "Cover"; $("bPv").disabled = !n; $("bNx").disabled = n === N && k >= len(n) - 1;
    $("bList").innerHTML = B.ch.map((c, i) => `<button type="button" data-ch="${i + 1}" class="${i + 1 === n ? "on" : ""}"${i + 1 === n ? ' aria-current="true"' : ""}><span class="n">${i + 1}</span>${c.t}<small>${i ? own() ? "" : "₹" + B.price : "Free"}</small></button>`).join("");
  }
  const menu = on => { $("bSide").classList.toggle("open", on); $("bToc").setAttribute("aria-expanded", on); document.body.style.overflow = on ? "hidden" : ""; };
  function go(d) { let [n, k] = at; k += d; if (k >= len(n)) { if (n >= N) return; n++; k = 0; } else if (k < 0) { if (!n) return; n--; k = len(n) - 1; } at = [n, k]; show(); }
  // Notes, ticks and the size calculator stay on this device
  function fill() {
    const v = get("smg_bnote", {}); page.querySelectorAll("[data-k]").forEach(x => x.value = v[x.dataset.k] || "");
    page.querySelectorAll(".bck input").forEach((x, i) => { x.dataset.t = `${at.join(".")}.${i}`; x.checked = !!v[x.dataset.t]; }); calc();
  }
  function calc() {
    const c = page.querySelector(".bcalc"); if (!c) return; const v = k => parseFloat(c.querySelector(`[data-c=${k}]`).value.replace(/,/g, "")), max = v("a") * v("r") / 100, per = Math.abs(v("e") - v("s")), lot = v("l"), rs = x => "₹" + Math.round(x).toLocaleString("en-IN");
    const q = Math.floor(max / (per * lot) + 1e-9), ok = max > 0 && per > 0 && lot >= 1 && Number.isFinite(q);
    c.querySelector(".bcr").textContent = !ok ? "Saare khaane bharo. Entry aur stop-loss alag hone chahiye." : q < 1 ? `Seema ${rs(max)}, par ek lot ka risk ${rs(per * lot)}. Jawab: 0. Yeh trade aapke liye bada hai.` : `Seema ${rs(max)}. Jawab: ${q.toLocaleString("en-IN")} ${lot > 1 ? "lot" : "share"}, risk ${rs(q * per * lot)}.`;
  }
  async function check() {
    if (document.hidden || !logged()) { timer = setTimeout(check, 45000); return; }
    const o = await S.call("me"); if (o.ok) { const was = JSON.stringify(user?.book); user = o.user; if (JSON.stringify(user.book) !== was) return show(false); }
    if (at[0] > 1 && user?.book?.pay?.st === "wait") { clearTimeout(timer); timer = setTimeout(check, 45000); }
  }
  $("bNx").onclick = () => go(1); $("bPv").onclick = () => go(-1); $("bToc").onclick = () => { menu(true); $("bClose").focus(); }; $("bClose").onclick = () => { menu(false); $("bToc").focus(); };
  $("book").addEventListener("click", async e => {
    const t = e.target, c = t.closest("[data-ch]"), g = t.closest("[data-go]"), rm = t.closest("[data-rm]"), q = t.closest(".bq button");
    if (c) { menu(false); at = [+c.dataset.ch, 0]; show(); }
    if (g && g.dataset.go === "again" && !user && logged()) return account(); if (g) { if (g.dataset.go !== "again") at = g.dataset.go === "resume" && resume() || [1, 0]; show(); }
    if (q) { const w = q.parentNode, all = [...w.querySelectorAll("button")], ok = all.indexOf(q) === +w.dataset.a; all.forEach(x => x.className = ""); q.className = ok ? "ok" : "no"; w.querySelector(".bw").textContent = ok ? "Sahi! " + w.dataset.w : "Dobara socho."; }
    if (rm) { rm.disabled = true; const o = await S.call("book/unlink", { id: rm.dataset.rm }); if (o.ok) { user = o.user; show(); } else { rm.disabled = false; $("bSt").textContent = say(o.error); } }
  });
  page.addEventListener("submit", async e => {
    e.preventDefault(); const f = e.target, b = f.querySelector("button"), st = $("bSt"); b.disabled = true; st.textContent = "";
    const o = await S.call("pay", { plan: "book", utr: f.utr.value }); b.disabled = false;
    if (o.user) { user = o.user; show(); } else st.textContent = say(o.error);
  });
  page.addEventListener("input", e => { const x = e.target; if (x.dataset.c) return calc(); const k = x.dataset.k || x.dataset.t; if (!k) return; const v = get("smg_bnote", {}); v[k] = x.type === "checkbox" ? x.checked : x.value; put("smg_bnote", v); });
  page.addEventListener("contextmenu", e => { if (e.target.closest(".paid") && !e.target.closest("input,textarea")) e.preventDefault(); });
  addEventListener("keydown", e => { if (e.key === "Escape") menu(false); if (e.target.closest?.("input,textarea,dialog") || e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === "ArrowRight") go(1); if (e.key === "ArrowLeft") go(-1); });
  let sx = null, sy; page.addEventListener("touchstart", e => { const s = e.target.closest(".btw"); sx = e.touches.length > 1 || e.target.closest("input,textarea") || s && s.scrollWidth > s.clientWidth + 1 ? null : e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
  page.addEventListener("touchend", e => { if (sx === null) return; const t = e.changedTouches[0], x = t.clientX - sx; if (Math.abs(x) > 70 && Math.abs(t.clientY - sy) < 50) go(x < 0 ? 1 : -1); });
  document.addEventListener("visibilitychange", () => { if (!document.hidden && user && !own()) check(); });

  // A login, a log out or another account: start again with the right one
  document.addEventListener("smg-user", e => { if (e.detail !== me0) location.reload(); });
  async function account() { fail = ""; const o = await S.call("me"); if (o.ok) user = o.user; else fail = o.error; if (at[0] !== 1) show(false); else bar(); }
  const hash = () => { const n = +location.hash.slice(1); if (Number.isInteger(n) && n >= 1 && n <= N) { at = [n, 0]; return true; } };
  addEventListener("hashchange", () => { if (hash()) show(); });
  hash(); S.count?.("book"); show(false); if (logged()) account();
})();
