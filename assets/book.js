// The book page. Chapter 1 is in the page; the other chapters come from the server (Worker, /acc/book/read) only for members who bought the book.
(() => {
  const B = window.SMGBOOK, $ = i => document.getElementById(i), h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
  const get = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
  const free = [...$("bFree").content.children].map(x => x.innerHTML), page = $("bPage"), S = window.SMG || {};
  const got = new Map([[1, { p: free }]]), N = B.ch.length;
  const K = B.id || 1, KX = K > 1 ? K : "", PIC = `img/book${KX}/`, FILE = K > 1 ? `book-${K}.html` : "book.html", BK = "smg_bk" + KX, NOTE = "smg_bnote" + KX; // each book has its own place, notes and pictures
  const mine = () => K > 1 ? user?.books?.[K] : user?.book;
  let user = null, mail = "", at = [0, 0], timer = 0, run = 0, fail = ""; // at = [chapter, page]; chapter 0 is the cover, HOME the page with all chapters
  const own = () => !!mine()?.on, me0 = S.uid?.() || "", logged = () => !!me0;
  const LOCK = `<span class="blo" role="img" aria-label="Poori book ke saath khulega">🔒</span>`;
  const HOME = .5, len = n => n < 1 ? 1 : n === 1 || own() ? B.ch[n - 1].p : 1;
  function device() { let d = get("smg_bdev", ""); if (!/^[a-z0-9-]{16,64}$/.test(d)) { d = crypto.randomUUID ? crypto.randomUUID() : [...crypto.getRandomValues(new Uint8Array(16))].map(x => x.toString(16).padStart(2, "0")).join(""); put("smg_bdev", d); } return d; }
  const devName = () => { const u = navigator.userAgent; return /iPhone/.test(u) ? "iPhone" : /iPad/.test(u) ? "iPad" : /Android/.test(u) ? "Android phone" : /Windows/.test(u) ? "Windows computer" : /Mac/.test(u) ? "Mac" : "Device"; };
  const say = e => ({ net: "Internet nahi chal raha. Dekhkar phir koshish karo.", slow: "Bahut baar koshish hui. Thodi der baad phir karo.", session: "Phir se login karo.", utr: "UTR number dekho. Yeh aam taur par 12 ank ka hota hai.", used: "Yeh UTR pehle hi istemaal ho chuka hai.", moves: "30 din mein sirf do baar device hataye ja sakte hain. Madad chahiye to humse sampark karo." })[e] || "Kuch gadbad hui. Thodi der baad phir koshish karo.";

  const head = n => `<div class="bhd"><img src="${PIC}ch${n}.svg" width="600" height="200" alt=""><em>Chapter ${n}</em><h2>${B.ch[n - 1].t}</h2><p>${B.ch[n - 1].s}</p></div>`;
  const cover = () => `<section class="bpage bcover"><img src="${B.cover || "img/book-cover.webp"}" width="1160" height="1640" alt="${B.t}. ${B.alt || "Beginners ke liye practical trading guide"}. Stock Market Guru Ji. Yeh sab maine apni trading journey se seekha hai."></section>`;
  const resume = () => { const r = get(BK, null); return Array.isArray(r) && r[0] >= 1 && r[0] <= N && (r[0] === 1 || own()) && r[1] < B.ch[r[0] - 1].p ? r : null; };
  const wide = matchMedia("(min-width:1100px)"), calm = matchMedia("(prefers-reduced-motion:reduce)"), book = $("bBook"), root = $("book");
  const nth = (n, k) => B.ch.slice(0, n - 1).reduce((a, c) => a + c.p, 0) + k + 1, ALL = nth(N + 1, -1);
  const paper = (html, paid, side = "", no = "") => `<section class="bpage${paid ? " paid" : ""}${side}"><div class="bin">${html}</div>${paid ? `<div class="bwm" aria-hidden="true">${`<span>${h(mail)}</span>`.repeat(10)}</div>` : ""}<div class="bft"><span>Sirf education ke liye, trading advice nahi</span>${no ? `<b aria-label="Page ${no}">${no}</b>` : ""}</div></section>`;

  const offer0 = `<h3>Poori book kholo</h3><div class="pr">₹${B.price}</div><p><b>Saare ${N} chapter ek saath.</b> Ek baar ka payment, har chapter ka alag paisa nahi.</p><ul><li>Chart, picture aur quiz ke saath</li><li>Aapke 2 device par, jaise phone aur computer</li><li>Sirf website par khulti hai. PDF nahi milti</li></ul>`;
  // The combo is offered only while it costs less than the books this member does not have yet
  const combo = () => { const c = B.combo, own1 = i => i ? user?.books?.[i + 1]?.on : user?.book?.on; return c && c.all.reduce((a, p, i) => a + (own1(i) ? 0 : p), 0) > c.p ? `<a class="bcm" href="combo.html">Ya aathon books ek saath: ₹${c.p}</a>` : ""; };
  function lock(n) {
    const b = mine(), y = b?.pay, top = head(n), offer = offer0 + combo(), X = "</div>", D = `<div class="block">`;
    if (logged() && !user) return [top, D + (fail ? `<div class="bwait bad">${say(fail)}</div><button class="bgo" type="button" data-go="again">Phir koshish karo</button></div>` : "<p>Aapka account khul raha hai…</p></div>")];
    if (!logged()) return [top + D + offer + X, D + `<p><b>Pehle Google se login karo:</b></p><div class="gb" id="bGb"></div><p class="bst" id="bSt" role="status"></p><small>Chapter 1 free hai, login ke bina. Kharidne se pehle use padh lo.</small></div>`];
    if (!user.done) return [top + D + offer + X, D + `<div class="gb"><a href="account.html?next=${FILE}">Apni jaankari poori karo</a></div></div>`];
    if (y?.st === "wait") return [top, D + `<div class="bwait"><b>Payment check ho raha hai</b><br>UTR ${h(y.utr)}. Aam taur par 24 ghante mein, Somvaar se Shanivaar. Yeh page apne aap khul jayega.</div><p>Tab tak <button class="blk" type="button" data-ch="1">Chapter 1 padho</button></p></div>`];
    return [top + D + offer + X, D + (y?.st === "no" ? `<div class="bwait bad">UTR ${h(y.utr)} wala payment nahi mila. Number dekhkar phir bhejo, ya <a href="contact.html">humse sampark karo</a>.</div>` : "") +
      `<div class="bqr"><img src="img/upi-qr.jpg" width="150" height="152" alt="Stock Market Guru Ji ka UPI QR code"><ol><li>Kisi bhi UPI app se scan karke <b>₹${B.price}</b> bhejo.</li><li>Payment ki jaankari se UTR number copy karo.</li><li>Neeche daalo. Hum check karke book khol dete hain.</li></ol></div><a class="blk" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">Phone par ho? QR download karo</a>
      <form id="bPay"><label class="bf">UTR / transaction number<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="UPI app se 12 ank ka number"></label><button class="bgo" type="submit">Check ke liye bhejo</button><p class="bst" id="bSt" role="status"></p></form><small>Payment wapas nahi hota (<a href="policies.html#refund">Refund Policy</a>), isliye pehle Chapter 1 padh lo. Book sirf aapke liye hai: share karne par band ho sakti hai. UPI PIN ya OTP kabhi kisi ko mat batao.</small></div>`];
  }
  // The home page of the book: start or go on, and every chapter to tap
  const homePage = () => {
    const r = resume(), i = (r || [1])[0];
    return [`<div class="bhm"><em>Home</em><h2>${B.t}</h2><img src="${PIC}ch${i}.svg" width="600" height="200" alt=""><p>${r ? `Aap yahan the: <b>Chapter ${i}, page ${nth(...r)}</b>` : "Chapter 1 free hai, login ke bina."}</p><button class="bgo" type="button" data-go="resume">${r ? "Wahin se aage padho" : "Chapter 1 free padho"}</button>${own() ? "" : `<p class="bhp"><b>₹${B.price} mein poori book</b><br>Saare ${N} chapter ek saath khulte hain. Ek baar ka payment, har chapter ka alag paisa nahi.</p>`}<p class="bhl"><a href="books.html">Saari 8 books</a><a href="account.html">Mera account</a></p></div>`,
      `<div class="bcl"><h3>Kis chapter par jana hai?</h3>${own() ? "" : `<p class="bfk">🔒 wale saare chapter ek hi ₹${B.price} mein khulte hain.</p>`}${B.ch.map((c, k) => `<button type="button" data-ch="${k + 1}"><img src="${PIC}ch${k + 1}.svg" width="600" height="200" alt=""><span><b>${k + 1}. ${c.t}</b></span><small>${own() ? "Page " + nth(k + 1, 0) : k ? LOCK : "Free"}</small></button>`).join("")}</div>`];
  };
  const devices = (n, list) => [head(n), `<div class="block"><h3>Yeh teesra device hai</h3><p>Book 2 device par chalti hai. Yahan padhne ke liye ek purana device hatao.</p>${list.map(d => `<div class="bdev"><span>${h(d.name)}</span><button class="blk" type="button" data-rm="${h(d.id)}">Hatao</button></div>`).join("")}<p class="bst" id="bSt" role="status"></p><small>30 din mein sirf 2 baar device hata sakte ho.</small></div>`];

  // What is on the open pages now: [left, right] on a wide screen, [page] on a phone. html is one chapter page, or the two halves of a message.
  function put2(v) {
    const [n, k] = at, two = wide.matches; let out;
    if (!n) out = two ? ["<div></div>", cover()] : [cover()];
    else if (v.p) { const f = i => v.p[i] === undefined ? "<div></div>" : paper(v.p[i], n > 1, i % 2 ? "" : " lf", nth(n, i)); out = two ? [f(k), f(k + 1)] : [f(k)]; }
    else if (n === HOME) out = two ? [paper(v[0], false, " lf"), paper(v[1])] : [paper(v.join(""))];
    else out = two ? [paper(v[0], false, " lf", nth(n, 0)), paper(v[1], false, "", nth(n, 1))] : [paper(v.join(""), false, "", nth(n, 0))];
    page.innerHTML = out.join(""); book.classList.toggle("shut", !n);
    const d = n >= 1 ? (nth(n, k) - 1) / ALL : 0; book.style.setProperty("--el", 3 + d * 12 + "px"); book.style.setProperty("--er", 3 + (1 - d) * 12 + "px");
    if (two) page.querySelectorAll(".bpage:not(.bcover)").forEach(s => { const x = s.firstChild; let z = 1; while (s.scrollHeight > s.clientHeight + 1 && z > .76) x.style.zoom = z -= .02; if (s.scrollHeight > s.clientHeight + 1) s.classList.add("tall"); });
    bar(); fill();
    if (n === 1 || n > 1 && own()) put(BK, at);
    const g = $("bGb"); if (g) S.login ? S.login(g, $("bSt"), FILE) : g.textContent = "Login abhi nahi chal raha.";
  }
  const full = () => document.fullscreenElement === root, topY = () => full() ? 0 : root.getBoundingClientRect().top + scrollY - 68;
  function toTop() { const y = topY(); if (full()) { const d = root.scrollTop; root.scrollTop = 0; return d; } const d = scrollY - y; if (d > 0) { scrollTo({ top: y, behavior: "instant" }); return d; } return 0; }

  // Turning a leaf: strips that bend a little, the old page in front and the new page behind it
  let fx = null; const N_ = wide.matches ? 12 : 8;
  const copy = s => { if (!s || !s.classList.contains("bpage")) return null; const c = s.cloneNode(true); c.querySelectorAll("[id]").forEach(x => x.removeAttribute("id")); c.style.width = s.offsetWidth + "px"; return c; };
  function leaf(dir, old, dy) { // called after the new pages are in place; returns {set(t), end()}
    const two = wide.matches, now = [...page.children], W = two ? page.offsetWidth / 2 : page.offsetWidth, sw = W / N_, m = two && dir < 0 ? -1 : 1, rev = !two && dir < 0;
    const hard = [...now, ...old].some(x => x?.classList.contains("bcover")), layer = document.createElement("div"); layer.className = "bfx"; layer.setAttribute("aria-hidden", "true");
    const front = two ? dir > 0 ? old[1] : old[0] : rev ? copy(now[0]) : old[0], back = two ? copy(dir > 0 ? now[0] : now[1]) : null, still = two ? dir > 0 ? old[0] : old[1] : rev ? old[0] : null, hide = two && !still ? now[dir > 0 ? 0 : 1] : null;
    if (hide) hide.style.visibility = "hidden";
    if (still) { const s = document.createElement("div"); s.className = "bst0"; s.style.cssText = `width:${W}px;left:${two && dir < 0 ? W : 0}px`; still.style.marginTop = -dy + "px"; s.append(still); layer.append(s); }
    else if (front && !rev && dy) front.style.marginTop = -dy + "px";
    const sh = document.createElement("div"); sh.className = "bsh"; sh.style.cssText = `width:${W}px;left:${m > 0 && two ? W : 0}px;background:linear-gradient(${m > 0 ? 90 : 270}deg,#1a0e04aa,transparent 75%)`; layer.append(sh);
    const S_ = []; let host = layer;
    for (let i = 0; i < N_; i++) {
      const s = document.createElement("div"); s.className = "bs" + (i === N_ - 1 ? m > 0 ? " zr" : " zl" : ""); s.style.width = sw + "px"; s.style.transformOrigin = m > 0 ? "0 50%" : "100% 50%"; s.style.left = (i ? m * sw : m > 0 ? two ? W : 0 : W - sw) + "px";
      const face = (pg, x, cl) => { const f = document.createElement("i"); f.className = cl + (pg ? "" : " e"); if (pg) { const c = pg.cloneNode(true); c.style.left = -x + .6 + "px"; f.append(c); } f.append(document.createElement("u")); return f; };
      s.append(face(front, m > 0 ? i * sw : W - (i + 1) * sw, ""), face(back, m > 0 ? W - (i + 1) * sw : i * sw, "k")); host.append(s); host = s; S_.push(s);
    }
    page.append(layer);
    const set = t => { const u = rev ? 1 - t : t, up = Math.sin(Math.PI * u), b = hard ? 0 : 64 * up, base = 180 * u - b / 2; S_.forEach((s, i) => { s.style.transform = `rotateY(${-m * (i ? b / (N_ - 1) : base)}deg)`; const an = base + b * i / (N_ - 1); s.style.setProperty("--s", (.3 * Math.sin(Math.PI * Math.min(180, Math.max(0, an)) / 180)).toFixed(3)); }); sh.style.opacity = up * .7; };
    set(0);
    return { t: 0, set(t) { this.t = t; set(t); }, end() { cancelAnimationFrame(this.raf); layer.remove(); if (hide) hide.style.visibility = ""; if (fx === this) fx = null; } };
  }
  const run2 = (f, to, ms, done) => { const from = f.t, t0 = performance.now(), D = Math.max(120, ms * Math.abs(to - from)); const step = now => { const x = Math.min(1, Math.max(0, (now - t0) / D)), e = f.held ? 1 - (1 - x) ** 2 : x < .5 ? 2 * x * x : 1 - (2 - 2 * x) ** 2 / 2; f.set(from + (to - from) * e); if (x < 1) f.raf = requestAnimationFrame(step); else { f.end(); done?.(); } }; f.raf = requestAnimationFrame(step); };
  // The sound of paper, made here: no file to load
  let ac; function rustle() {
    if (!get("smg_bsnd", true)) return;
    try {
      ac ||= new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); const L = ac.sampleRate * .42 | 0, bf = ac.createBuffer(1, L, ac.sampleRate), d = bf.getChannelData(0); let g = 0;
      for (let i = 0; i < L; i++) { const x = i / L; if (Math.random() < .004) g = Math.random(); g *= .9992; d[i] = (Math.random() * 2 - 1) * (.35 + g) * Math.sin(Math.PI * x ** .7) ** 2; }
      const s = ac.createBufferSource(), f = ac.createBiquadFilter(), v = ac.createGain(); s.buffer = bf; f.type = "bandpass"; f.Q.value = .6; f.frequency.setValueAtTime(1500, ac.currentTime); f.frequency.linearRampToValueAtTime(4200, ac.currentTime + .4); v.gain.value = .16; s.connect(f).connect(v).connect(ac.destination); s.start();
    } catch {}
  }

  // dir: 1 forward, -1 back, 0 no turning. hold: the finger moves the leaf
  function show(dir = 0, hold = false) {
    const me = ++run, [n] = at; if (wide.matches) at[1] -= at[1] % 2; clearTimeout(timer); fx?.end();
    const go3 = dir && !calm.matches && page.querySelector(".bpage"), two = wide.matches, was = [...page.children], old = go3 ? (two ? [was[0], was[1]] : [was[0]]).map(copy) : null;
    let v, load = false;
    if (!n) v = 0; else if (n === HOME) v = homePage(); else if (n > 1 && !own()) { v = lock(n); if (mine()?.pay?.st === "wait") timer = setTimeout(check, 45000); }
    else if (got.has(n)) v = got.get(n); else { v = [head(n), "<p>Chapter khul raha hai…</p>"]; load = true; }
    put2(v); const dy = dir ? toTop() : 0;
    if (go3) { fx = leaf(dir, old, two ? 0 : dy); if (!hold) { rustle(); run2(fx, 1, 850); } }
    if (load) fetch1(n).then(o => { if (me !== run || !o) return; put2(o.v || o); });
    else if (own() && n < N && at[1] >= 2 && !got.has(n + 1)) fetch1(n + 1, true);
  }
  const busy = new Map();
  async function fetch1(n, quiet) {
    if (!busy.has(n)) busy.set(n, S.call(`book${KX}/read`, { device: device(), name: devName(), ch: n }).finally(() => busy.delete(n)));
    const o = await busy.get(n);
    if (o.ok) {
      mail = o.email; o.p[0] = o.p[0].replace(/<div class="bhd">[\s\S]*?<\/div>/, () => head(n)); // the title is always the one in the chapter list
      got.set(n, o); return o;
    }
    if (quiet) return;
    if (o.error === "devices") return { v: devices(n, o.devices) };
    if (o.error === "buy") { user = K > 1 ? { ...user, books: { ...user.books, [K]: { ...mine(), on: false } } } : { ...user, book: { ...user.book, on: false } }; show(); return; }
    return { v: [head(n), `<div class="bwait bad">${o.error === "soon" ? "Yeh chapter jald aa raha hai." : say(o.error)}</div><button class="bgo" type="button" data-go="again">Phir koshish karo</button>`] };
  }
  function bar() {
    const [n, k] = at, all = B.ch.reduce((a, c) => a + c.p, 0), done = B.ch.slice(0, Math.max(0, n - 1)).reduce((a, c) => a + c.p, 0) + (n >= 1 ? k + 1 : 0);
    $("bWhere").textContent = n >= 1 ? `Chapter ${n} / ${N}` : n ? "" : "Cover"; $("bBar").style.width = done / all * 100 + "%";
    $("bHome").classList.toggle("on", n === HOME); n === HOME ? $("bHome").setAttribute("aria-current", "page") : $("bHome").removeAttribute("aria-current"); $("bNo").textContent = n >= 1 ? `Page ${nth(n, k)}${wide.matches && B.ch[n - 1].p > k + 1 ? "–" + nth(n, k + 1) : ""} / ${ALL}` : own() ? "Poori book khuli hai" : `${N} chapter, sirf ₹${B.price}`; $("bPv").hidden = $("bOne").hidden = !n; $("bOne").disabled = n === 1 && !k; $("bNx").textContent = n ? "Next" : "Book kholo"; $("bNx").disabled = n === N && k >= len(n) - (wide.matches ? 2 : 1);
    $("bList").innerHTML = B.ch.map((c, i) => `<button type="button" data-ch="${i + 1}" class="${i + 1 === n ? "on" : ""}"${i + 1 === n ? ' aria-current="true"' : ""}><span class="n">${i + 1}</span>${c.t}<small>${own() ? "Page " + nth(i + 1, 0) : i ? LOCK : "Free"}</small></button>`).join("");
  }
  const menu = on => { $("bSide").classList.toggle("open", on); $("bToc").setAttribute("aria-expanded", on); document.body.style.overflow = on ? "hidden" : ""; };
  function next(d) { let [n, k] = at; k += wide.matches ? 2 * d : d; if (k >= len(n)) { if (n >= N) return; n += n < 1 ? .5 : 1; k = 0; } else if (k < 0) { if (!n) return; n -= n > 1 ? 1 : .5; k = len(n) - 1; if (wide.matches) k -= k % 2; } return [n, k]; }
  function go(d) { const x = next(d); if (x) { at = x; show(d); } }
  const jump = x => { const d = Math.sign(x[0] - at[0] || x[1] - at[1]); at = x; show(d); };
  // Notes, ticks and the size calculator stay on this device
  function fill() {
    const v = get(NOTE, {}); page.querySelectorAll("[data-k]").forEach(x => x.value = v[x.dataset.k] || "");
    page.querySelectorAll(".bck input").forEach((x, i) => { x.dataset.t = `${at.join(".")}.${i}`; x.checked = !!v[x.dataset.t]; }); calc();
  }
  function calc() {
    const c = page.querySelector(".bcalc"); if (!c) return; const v = k => parseFloat(c.querySelector(`[data-c=${k}]`).value.replace(/,/g, "")), max = v("a") * v("r") / 100, per = Math.abs(v("e") - v("s")), lot = v("l"), rs = x => "₹" + Math.round(x).toLocaleString("en-IN");
    const q = Math.floor(max / (per * lot) + 1e-9), ok = max > 0 && per > 0 && lot >= 1 && Number.isFinite(q);
    c.querySelector(".bcr").textContent = !ok ? "Saare khaane bharo. Entry aur stop-loss alag hone chahiye." : q < 1 ? `Limit ${rs(max)}, par ek lot ka risk ${rs(per * lot)}. Answer: 0. Yeh trade aapke liye bada hai.` : `Limit ${rs(max)}. Answer: ${q.toLocaleString("en-IN")} ${lot > 1 ? "lot" : "share"}, risk ${rs(q * per * lot)}.`;
  }
  async function check() {
    if (document.hidden || !logged()) { timer = setTimeout(check, 45000); return; }
    const o = await S.call("me"); if (o.ok) { const was = JSON.stringify(mine()); user = o.user; if (JSON.stringify(mine()) !== was) return show(); }
    if (at[0] > 1 && mine()?.pay?.st === "wait") { clearTimeout(timer); timer = setTimeout(check, 45000); }
  }
  $("bNx").onclick = () => go(1); $("bOne").onclick = () => jump([1, 0]); $("bHome").onclick = () => at[0] !== HOME && jump([HOME, 0]); $("bPv").onclick = () => go(-1); $("bToc").onclick = () => { menu(true); $("bClose").focus(); }; $("bClose").onclick = () => { menu(false); $("bToc").focus(); };
  $("book").addEventListener("click", async e => {
    const t = e.target, c = t.closest("[data-ch]"), g = t.closest("[data-go]"), rm = t.closest("[data-rm]"), q = t.closest(".bq button");
    if (c) { menu(false); return jump([+c.dataset.ch, 0]); }
    if (t.closest(".bedge")) return go(t.closest(".pv") ? -1 : 1);
    if (g && g.dataset.go === "again" && !user && logged()) return account(); if (g) { if (g.dataset.go !== "again") return jump(g.dataset.go === "resume" && resume() || [1, 0]); return show(); }
    if (t.closest(".bcover")) return go(1);
    if (q) { const w = q.parentNode, all = [...w.querySelectorAll("button")], ok = all.indexOf(q) === +w.dataset.a; all.forEach(x => x.className = ""); q.className = ok ? "ok" : "no"; w.querySelector(".bw").textContent = ok ? "Sahi! " + w.dataset.w : "Dobara socho."; }
    if (rm) { rm.disabled = true; const o = await S.call(`book${KX}/unlink`, { id: rm.dataset.rm }); if (o.ok) { user = o.user; show(); } else { rm.disabled = false; $("bSt").textContent = say(o.error); } }
  });
  page.addEventListener("submit", async e => {
    e.preventDefault(); const f = e.target, b = f.querySelector("button"), st = $("bSt"); b.disabled = true; st.textContent = "";
    const o = await S.call("pay", { plan: "book" + KX, utr: f.utr.value }); b.disabled = false;
    if (o.user) { user = o.user; show(); } else st.textContent = say(o.error);
  });
  page.addEventListener("input", e => { const x = e.target; if (x.dataset.c) return calc(); const k = x.dataset.k || x.dataset.t; if (!k) return; const v = get(NOTE, {}); v[k] = x.type === "checkbox" ? x.checked : x.value; put(NOTE, v); });
  page.addEventListener("contextmenu", e => { if (e.target.closest(".paid") && !e.target.closest("input,textarea")) e.preventDefault(); });
  addEventListener("keydown", e => { if (e.key === "Escape") menu(false); if (e.target.closest?.("input,textarea,dialog") || e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === "ArrowRight") go(1); if (e.key === "ArrowLeft") go(-1); });
  // The finger lifts the leaf and it follows; let go past a third, or with a flick, and it turns
  let tc = null;
  page.addEventListener("touchstart", e => { const s = e.target.closest(".btw"), t = e.touches[0]; tc = e.touches.length > 1 || e.target.closest("input,textarea") || s && s.scrollWidth > s.clientWidth + 1 ? null : { x: t.clientX, y: t.clientY, at: performance.now() };
    // The page is drawn again while the finger is down, so listen on the touched element itself: its events no longer reach the page
    if (tc) { const g = e.target; g.addEventListener("touchmove", move, { passive: false }); g.addEventListener("touchend", drop, { once: true }); g.addEventListener("touchcancel", drop, { once: true }); }
  }, { passive: true });
  const move = e => {
    if (!tc || e.touches.length > 1) return; const t = e.touches[0], x = t.clientX - tc.x, y = t.clientY - tc.y;
    if (!tc.d) { if (Math.abs(y) > 12 && Math.abs(y) > Math.abs(x)) { tc = null; return; } if (Math.abs(x) < 12) return; const d = x < 0 ? 1 : -1, to = next(d); if (!to) { tc = null; return; } tc.d = d; tc.from = at; if (calm.matches) return; at = to; show(d, true); if (fx) fx.held = true; tc.f = fx; }
    e.preventDefault(); tc.f?.set(Math.min(1, Math.max(0, -tc.d * x / (book.offsetWidth * .9))));
  };
  const drop = e => {
    const c = tc; tc = null; e.currentTarget.removeEventListener("touchmove", move); if (!c?.d) return; const x = -c.d * (e.changedTouches[0].clientX - c.x), quick = performance.now() - c.at < 300 && x > 40;
    if (!c.f) { if (x > 70) go(c.d); return; } if (fx !== c.f) return;
    if (e.type === "touchend" && (quick || c.f.t > .33)) { rustle(); run2(c.f, 1, 700); } else run2(c.f, 0, 500, () => { at = c.from; show(); });
  };
  wide.addEventListener("change", () => show());
  const snd = () => { const on = get("smg_bsnd", true); $("bSnd").textContent = on ? "Awaaz: on" : "Awaaz: off"; $("bSnd").setAttribute("aria-pressed", on); }; $("bSnd").onclick = () => { put("smg_bsnd", !get("smg_bsnd", true)); snd(); rustle(); }; snd();
  if (root.requestFullscreen && document.fullscreenEnabled) { $("bFull").hidden = false; $("bFull").onclick = () => full() ? document.exitFullscreen() : root.requestFullscreen().catch(() => {}); document.addEventListener("fullscreenchange", () => $("bFull").textContent = full() ? "Band karo" : "Poori screen"); }
  document.addEventListener("visibilitychange", () => { if (!document.hidden && user && !own()) check(); });

  // A login, a log out or another account: start again with the right one
  document.addEventListener("smg-user", e => { if (e.detail !== me0) location.reload(); });
  async function account() { fail = ""; const o = await S.call("me"); if (o.ok) user = o.user; else fail = o.error; if (at[0] !== 1) show(); else bar(); }
  const hash = () => { const n = +location.hash.slice(1); if (Number.isInteger(n) && n >= 1 && n <= N) { at = [n, 0]; return true; } };
  addEventListener("hashchange", () => { const [n0, k0] = at; if (hash()) { const x = at; at = [n0, k0]; jump(x); } });
  hash(); S.count?.("book"); show(); if (logged()) account();
})();
