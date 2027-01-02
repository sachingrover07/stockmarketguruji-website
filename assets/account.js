// Website accounts: optional login with Google. The server is the Cloudflare Worker (_build/telegram-inbox-worker.js).
// GID is the public Google Client ID. While it is empty, the login button does not show anywhere.
// The Google Client Secret is never needed: do not put it here or anywhere else.
(() => {
  const LOCAL = location.hostname === "localhost", ls = k => { try { return localStorage.getItem(k); } catch { return null; } };
  const GID = (LOCAL && ls("smg_gid")) || "645916742137-nrre4a85v9i30sak9kidju2rgqc4r54d.apps.googleusercontent.com";
  const API = (LOCAL && ls("smg_api")) || "https://smg-inbox.stockmarketguruji.workers.dev", KEY = "smg_acct";
  const HI = document.documentElement.lang === "hi", PA = document.documentElement.lang === "pa", T = (en, hi, pa) => HI ? hi : PA && pa || en;
  const $ = (q, el = document) => el.querySelector(q), h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";");
  const get = () => { try { return JSON.parse(ls(KEY) || "null"); } catch { return null; } };
  const put = v => { try { v ? localStorage.setItem(KEY, JSON.stringify(v)) : localStorage.removeItem(KEY); } catch {} button(); document.dispatchEvent(new CustomEvent("smg-user", { detail: uid() })); };
  const nice = d => d >= "2090" ? T("Lifetime", "हमेशा के लिए") : new Date(d + "T00:00:00").toLocaleDateString(HI ? "hi-IN" : "en-IN", { day: "numeric", month: "short", year: "numeric" });
  window.SMG = { on: !!GID, done: () => !!(get() || {}).done };
  if (!GID) return;

  // One login for the website and the journal app: both read this cookie, because localStorage is not shared between their addresses.
  // Value: token|details done|Premium till, or "out" after a log out. No cookie (blocked or expired) changes nothing. The journal's index.html has the same code.
  const CK = "smg_login", shared = () => (/(?:^|; )smg_login=([^;]*)/.exec(document.cookie) || [])[1] || "", sharedTok = () => shared().split("|")[0];
  const share = v => { document.cookie = `${CK}=${v}; path=/; max-age=15552000; samesite=lax${location.protocol === "https:" ? "; secure" : ""}${/(^|\.)stockmarketguruji\.co\.in$/.test(location.hostname) ? "; domain=stockmarketguruji.co.in" : ""}`; };
  const shareMe = a => share([a.token, a.done ? 1 : 0, a.prem || ""].join("|"));
  // Take over a login, another account or a log out from the journal. True when something changed here.
  function adopt() {
    const a = get(), [t, d, p] = shared().split("|");
    if (!t) { if (a && a.token) shareMe(a); return false; }
    if (t === "out") { if (!a) return false; try { localStorage.removeItem(KEY); } catch {} return true; }
    if (!/^\d{5,40}\.[A-Z0-9]{40}$/.test(t) || a && a.token === t) return false;
    try { localStorage.setItem(KEY, JSON.stringify({ token: t, name: "", done: d === "1", prem: /^\d{4}-\d\d-\d\d$/.test(p) ? p : "" })); } catch { return false; }
    return true;
  }
  adopt();

  // Counts one step per visit (lesson, quiz, box, plans): only the word is sent, nothing about the visitor. The owner sees the numbers with /stats.
  SMG.count = k => {
    if (LOCAL && !ls("smg_api")) return;
    try { if (sessionStorage.getItem("smg_n_" + k)) return; sessionStorage.setItem("smg_n_" + k, "1"); } catch { return; }
    fetch(API + "/n", { method: "POST", body: k, keepalive: true }).catch(() => {});
  };
  if (/\/journal\.html$/.test(location.pathname) && !(get() || {}).prem) SMG.count("plans");

  async function call(path, body = {}, opt = {}) {
    let out; const sent = (get() || {}).token;
    try { const r = await fetch(API + "/acc/" + path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ token: sent, ...body }), ...opt }); out = await r.json(); }
    catch { return { ok: false, error: "net" }; }
    if (!out.token && (get() || {}).token !== sent) return out.ok ? { ok: false, error: "session" } : out; // another account logged in meanwhile: this answer is not about it
    if (out.error === "session") { if (sharedTok() === sent) share("out"); put(null); if (box) draw(null); }
    if (out.ok && out.user) keepOwn(out);
    if (out.ok && out.user) put({ token: out.token || sent, name: out.user.name, done: out.user.done, prem: out.user.premium?.on ? out.user.premium.exp : "", at: Date.now() });
    if (out.ok && out.user && (out.token || !shared())) shareMe(get());
    return out;
  }
  // Which books the member has, kept in this browser (homebooks.js reads it too). Someone with all 8 does not see the combo in the menu.
  function keepOwn({ user: u, token }) {
    const me = u.done ? String(token || (get() || {}).token || "").split(".")[0] : ""; if (!me || !u.book) return;
    const v = { u: me, has: [1, 2, 3, 4, 5, 6, 7, 8].filter(k => (k === 1 ? u.book : u.books?.[k])?.on), wait: u.combo?.st === "wait" };
    try { localStorage.setItem("smg_own", JSON.stringify(v)); } catch {}
  }
  const own = () => { try { const k = JSON.parse(ls("smg_own")); return k && k.u === uid() && Array.isArray(k.has) ? k : null; } catch { return null; } };
  function comboLink() { const all = own()?.has.length === 8; document.querySelectorAll('.mp a[href$="combo.html"]').forEach(a => { a.style.display = all ? "none" : ""; }); }
  // For the paper trading page: who is logged in, and the member's saved practice (get, put, off)
  const uid = () => { const a = get(); return a && a.done && a.token ? a.token.split(".")[0] : ""; };
  let bound = null; // the member the paper trading page was opened for
  SMG.uid = () => bound = uid();
  // The login box of the paper trading page: afterwards the page opens again, or the member finishes their details first
  // The book page uses the same box, and SMG.call for its own requests
  SMG.call = call;
  SMG.login = (el, note, to = "account.html") => {
    const next = accountUrl + "?next=" + to, a = get();
    if (a && !a.done) { el.innerHTML = `<a href="${next}">${T("Finish Your Details", "अपनी जानकारी पूरी करें", "ਆਪਣੀ ਜਾਣਕਾਰੀ ਪੂਰੀ ਕਰੋ")}</a>`; return; }
    return gButton(el, note, u => { if (u.done) location.reload(); else location.href = next; });
  };
  SMG.paper = async (what, body, opt) => bound !== null && uid() !== bound ? { ok: false, error: "net" } : call("paper/" + what, body, opt); // never save one member's practice in another account
  const say = e => ({
    net: T("No connection. Please check your internet and try again.", "कनेक्शन नहीं है। इंटरनेट देखकर फिर कोशिश करें।", "Connection ਨਹੀਂ ਹੈ। Internet ਦੇਖ ਕੇ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ।"),
    slow: T("Too many tries. Please wait a while and try again.", "बहुत बार कोशिश हुई। थोड़ी देर बाद फिर करें।", "ਬਹੁਤ ਵਾਰ ਕੋਸ਼ਿਸ਼ ਹੋਈ। ਥੋੜ੍ਹੀ ਦੇਰ ਬਾਅਦ ਫਿਰ ਕਰੋ।"),
    login: T("Google login did not work. Please try again.", "Google लॉगिन नहीं हुआ। फिर कोशिश करें।", "Google login ਨਹੀਂ ਹੋਇਆ। ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ।"),
    session: T("Please log in again.", "कृपया फिर से लॉगिन करें।", "ਕਿਰਪਾ ਕਰਕੇ ਫਿਰ login ਕਰੋ।"),
    name: T("Please enter your name.", "कृपया अपना नाम लिखें।"),
    phone: T("Please enter a valid WhatsApp number, for example 98765 43210.", "कृपया सही WhatsApp नंबर लिखें, जैसे 98765 43210।"),
    agree: T("Please tick the box to agree.", "कृपया सहमति वाले डिब्बे पर टिक करें।"),
    utr: T("Please check the UTR number. It is usually 12 digits.", "UTR नंबर जाँचें। यह आम तौर पर 12 अंकों का होता है।"),
    used: T("This UTR was already used for your Premium.", "यह UTR आपके Premium के लिए पहले ही इस्तेमाल हो चुका है।"),
    code: T("This code is not valid, or it is already in another account.", "यह कोड सही नहीं है, या किसी और अकाउंट में जुड़ा है।"),
    expired: T("This code has ended.", "यह कोड खत्म हो चुका है।"),
    moves: T("Devices can be removed only twice in 30 days. Please contact us if you need help.", "30 दिन में सिर्फ़ दो बार डिवाइस हटाए जा सकते हैं। मदद चाहिए तो संपर्क करें।"),
  })[e] || T("Something went wrong. Please try again later.", "कुछ गड़बड़ हुई। बाद में फिर कोशिश करें।", "ਕੁਝ ਗੜਬੜ ਹੋਈ। ਬਾਅਦ ਵਿੱਚ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ।");

  // ---------- Google button ----------
  let gsi;
  const google = () => gsi = gsi || new Promise((ok, no) => {
    if (window.google?.accounts?.id) return ok();
    const s = document.createElement("script"); s.src = "https://accounts.google.com/gsi/client"; s.async = true; s.onload = ok; s.onerror = () => { gsi = null; no(); }; document.head.append(s);
  });
  const inApp = /Instagram|FBAN|FBAV|FB_IAB|Line\/|; wv\)/.test(navigator.userAgent);
  async function gButton(el, note, after) {
    if (inApp) note.textContent = T("Google does not allow login inside this app. Open this page in Chrome or Safari to log in.", "Google इस ऐप के अंदर लॉगिन नहीं करने देता। लॉगिन के लिए यह पेज Chrome या Safari में खोलें।", "Google ਇਸ app ਦੇ ਅੰਦਰ login ਨਹੀਂ ਕਰਨ ਦਿੰਦਾ। Login ਲਈ ਇਹ page Chrome ਜਾਂ Safari ਵਿੱਚ ਖੋਲ੍ਹੋ।");
    try { await google(); } catch { note.textContent = say("net"); return; }
    google_init(after, note);
    // Size medium: on a large button Google shows the last account's name, even after a log out, and it looks as if no other account can be used
    const w = Math.min(340, Math.max(220, el.clientWidth || 300)), b = document.createElement("div"), p = document.createElement("p");
    p.className = "acn"; p.textContent = T("Want another Gmail? Choose it in the Google window, or tap “Use another account” there.", "दूसरे Gmail से लॉगिन करना है? Google की विंडो में उसे चुनें, या वहाँ “Use another account” दबाएँ।", "ਦੂਜੇ Gmail ਨਾਲ login ਕਰਨਾ ਹੈ? Google ਦੀ window ਵਿੱਚ ਉਸਨੂੰ ਚੁਣੋ, ਜਾਂ ਉੱਥੇ “Use another account” ਦਬਾਓ।");
    el.replaceChildren(b, p); window.google.accounts.id.renderButton(b, { theme: "outline", size: "medium", text: "continue_with", shape: "rectangular", width: w, locale: HI ? "hi" : "en" });
  }
  function google_init(after, note) {
    window.google.accounts.id.initialize({ client_id: GID, ux_mode: "popup", auto_select: false, callback: async r => {
      note.textContent = T("Logging in…", "लॉगिन हो रहा है…", "Login ਹੋ ਰਿਹਾ ਹੈ…");
      const o = await call("login", { credential: r.credential });
      if (!o.ok) { note.textContent = say(o.error === "setup" ? "" : o.error); return; }
      note.textContent = ""; after(o.user);
    } });
  }

  // ---------- header button and login box ----------
  const P = PA ? "../hi/" : HI && !/\/hi\//.test(location.pathname) ? "hi/" : "", accountUrl = P + "account.html";
  // Members with Premium go straight to the journal, not to the page that sells it
  const JHOME = (LOCAL && ls("smg_journal")) || "https://journal.stockmarketguruji.co.in", JOURNAL = JHOME + "/#add";
  function premium() {
    const a = get(), day = new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10), on = !!(a && a.prem && a.prem >= day);
    document.documentElement.classList.toggle("prem", on);
    document.querySelectorAll("a[href]").forEach(x => {
      if (on && /(^|\/)journal\.html$/.test(x.getAttribute("href")) && !x.classList.contains("langbtn")) { x.dataset.was = x.getAttribute("href"); x.href = JOURNAL; if (/→\s*$/.test(x.textContent)) { x.dataset.txt = x.textContent; x.textContent = T("Open My Journal →", "मेरा जर्नल खोलें →", "ਮੇਰਾ journal ਖੋਲ੍ਹੋ →"); } }
      else if (!on && x.dataset.was) { x.setAttribute("href", x.dataset.was); delete x.dataset.was; if (x.dataset.txt) { x.textContent = x.dataset.txt; delete x.dataset.txt; } }
    });
    const card = $(".price-card"), pay = $("#pay"); if (!card || !pay) return; // the journal page itself
    pay.hidden = on; document.querySelectorAll("[data-smg-login]").forEach(x => x.hidden = on);
    card.was = card.was || card.innerHTML; card.classList.toggle("isprem", on);
    card.innerHTML = !on ? card.was : `<span class="acs ok">${a.prem >= "2090" ? T("Active: Lifetime", "चालू: हमेशा के लिए") : T("Active Till ", "चालू है, ") + nice(a.prem) + T("", " तक")}</span><h3>${T("You Have Premium", "आपके पास Premium है")}</h3><p>${T("Your journal is ready. It opens with this login.", "आपका जर्नल तैयार है। यह इसी लॉगिन से खुल जाएगा।")}</p><a class="btn go" href="${JOURNAL}">${T("Open My Journal", "मेरा जर्नल खोलें")}</a><p class="member-link"><a href="account.html">${T("Add More Months", "और महीने जोड़ें")}</a></p>`;
  }
  function button() {
    comboLink();
    const nav = $("nav .wrap"); if (!nav) return premium();
    nav.classList.add("hasin"); let m = $("#smgIn"); if (!m) { m = document.createElement("div"); m.id = "smgIn"; m.className = "inw"; nav.insertBefore(m, $("#menuBtn")); listen(m); }
    const a = get(), li = (href, en, hi, pa) => `<a href="${P + href}">${T(en, hi, pa)}</a>`;
    const html = !a ? `<a class="inb" href="${accountUrl}" aria-label="${T("Login or Sign Up", "लॉगिन या साइन अप", "Login ਜਾਂ sign up")}">${T("Login", "लॉगिन", "Login")}</a>`
      : `<button class="inb me" type="button" aria-expanded="false" aria-label="${T("My Account: Show the List", "मेरा अकाउंट: लिस्ट खोलें", "ਮੇਰਾ account: list ਖੋਲ੍ਹੋ")}"><span class="av">${h([...(a.name || "?")][0].toUpperCase())}</span><span class="mt">${T("My Account", "मेरा अकाउंट", "ਮੇਰਾ account")}</span></button>
        <div class="inp"><div><b>${h(a.name || T("My Account", "मेरा अकाउंट", "ਮੇਰਾ account"))}</b>${a.done ? li("account.html", "My account", "मेरा अकाउंट", "ਮੇਰਾ account") + li("journal.html", "Trading Journal", "ट्रेडिंग जर्नल") : li("account.html", "Finish your details", "अपनी जानकारी पूरी करें", "ਆਪਣੀ ਜਾਣਕਾਰੀ ਪੂਰੀ ਕਰੋ")}<button type="button" data-out>${T("Log Out", "लॉग आउट", "Log out")}</button></div></div>`;
    if (m.was !== html) { m.was = html; m.innerHTML = html; show(m, false); }
    premium();
  }
  // The account button opens a small list, like the tabs of the top menu: on mouse over, tap or keyboard
  const show = (m, on) => { m.classList.toggle("op", on); $(".inb.me", m)?.setAttribute("aria-expanded", on); if (on && $("#links")?.classList.contains("open")) $("#menuBtn").click(); };
  // Logged out here at once; the server and the journal follow. Waiting for them would also remove a new login made in those seconds.
  function logout() { call("logout"); share("out"); journalOut(); window.google?.accounts?.id?.disableAutoSelect(); put(null); if (box) draw(null); }
  // The journal app keeps its own login on its own address: its small page logout.html ends it in this browser. Trades and access codes stay.
  function journalOut() {
    return new Promise(done => {
      const f = document.createElement("iframe"), end = () => { clearTimeout(t); removeEventListener("message", got); f.remove(); done(); };
      const got = e => { if (e.origin !== JHOME || e.source !== f.contentWindow) return; if (e.data === "smg-ready") f.contentWindow.postMessage("smg-logout", JHOME); if (e.data === "smg-out") end(); };
      const t = setTimeout(end, 5000); addEventListener("message", got);
      f.hidden = true; f.title = "Log out"; f.src = JHOME + "/logout.html"; document.body.append(f);
    });
  }
  // Links into the journal ask for the login first. The journal itself checks Premium.
  document.addEventListener("click", e => {
    const a = e.target.closest?.("a[href]");
    if (!a || a.dataset.code || get() || !/^https:\/\/journal\.stockmarketguruji\.co\.in\/#(add|list|stats)(&|$)/.test(a.href)) return;
    e.preventDefault(); if (box) return box.scrollIntoView({ behavior: "smooth", block: "center" }); openLogin(JHOME + "/" + a.hash);
  });
  function listen(m) {
    let t; const mouse = e => e.pointerType === "mouse" && matchMedia("(min-width:1301px)").matches;
    m.addEventListener("click", e => {
      const out = e.target.closest("[data-out]"), b = e.target.closest(".inb");
      if (out) { out.disabled = true; logout(); } else if (b?.classList.contains("me")) show(m, m.hov || !m.classList.contains("op")); else if (b && !box) { e.preventDefault(); openLogin(); }
    });
    m.addEventListener("pointerenter", e => { if (mouse(e)) { clearTimeout(t); m.hov = true; t = setTimeout(() => show(m, true), 60); } });
    m.addEventListener("pointerleave", e => { if (mouse(e)) { clearTimeout(t); m.hov = false; t = setTimeout(() => { if (!m.hov) show(m, false); }, 180); } });
    m.addEventListener("focusout", e => { if (e.relatedTarget && !m.contains(e.relatedTarget)) show(m, false); });
    document.addEventListener("pointerdown", e => { if (!m.contains(e.target)) show(m, false); });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && m.classList.contains("op")) { if (m.contains(document.activeElement)) $(".inb", m).focus(); show(m, false); } });
  }
  const legal = () => `<p class="acn">${T('Login is needed only for Premium and paid books. Google gives us only your name and email, never your password. <a href="policies.html#privacy">Privacy Policy</a>', 'लॉगिन सिर्फ़ Premium और ख़रीदी हुई किताबों के लिए ज़रूरी है। Google से हमें सिर्फ़ आपका नाम और ईमेल मिलता है, पासवर्ड कभी नहीं। <a href="policies.html#privacy">प्राइवेसी पॉलिसी</a>')}</p>`;
  const signIn = () => `<div class="gb"></div><p class="cf-status bad" role="status"></p>${legal()}`;
  function openLogin(journal) {
    let d = $("#smgDlg");
    if (!d) { d = document.createElement("dialog"); d.id = "smgDlg"; d.className = "acd"; document.body.append(d); d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-x]")) d.close(); }); }
    d.innerHTML = `<button class="acx" data-x type="button" aria-label="${T("Close", "बंद करें", "ਬੰਦ ਕਰੋ")}">×</button><h2>${T("Log in or Sign Up", "लॉगिन या साइन अप", "Login ਜਾਂ sign up")}</h2><p>${T("One button for both. New here? Your account is made the first time.", "दोनों के लिए एक ही बटन। नए हैं? पहली बार में अकाउंट बन जाएगा।", "ਦੋਵਾਂ ਲਈ ਇੱਕੋ button। ਨਵੇਂ ਹੋ? ਪਹਿਲੀ ਵਾਰ ਵਿੱਚ account ਬਣ ਜਾਵੇਗਾ।")}</p>${signIn()}${journal ? `<p class="acn"><a href="${journal}" data-code="1">${T("I use an access code, not an account", "मेरे पास अकाउंट नहीं, access code है", "ਮੇਰੇ ਕੋਲ account ਨਹੀਂ, access code ਹੈ")}</a></p>` : ""}`;
    d.showModal(); gButton($(".gb", d), $(".cf-status", d), u => { d.close(); if (!u.done || journal && !u.premium?.on) location.href = accountUrl; else if (journal) location.href = journal; });
  }

  // ---------- account page ----------
  const box = $("#acct"); let U = null, timer = 0, open = null;
  const next = () => { const n = new URLSearchParams(location.search).get("next") || ""; return /^[a-z0-9-]+\.html$/.test(n) ? n : ""; };
  const profile = (u, first) => `<form class="card form" data-f="profile"><h2>${first ? T("One Last Step", "बस एक आख़िरी कदम") : T("Edit My Details", "मेरी जानकारी बदलें")}</h2>
    <label>${T("Name", "नाम")}<input name="name" maxlength="60" autocomplete="name" value="${h(u.name)}"></label>
    <label>${T("WhatsApp Number", "WhatsApp नंबर")}<input name="phone" type="tel" inputmode="tel" maxlength="18" autocomplete="tel" placeholder="98765 43210" value="${h(u.phone)}"></label>
    ${first ? `<label class="ck"><input type="checkbox" name="agree"><span>${T('I am 18 or older and agree that my details are used as the <a href="policies.html#privacy" target="_blank" rel="noopener">Privacy Policy</a> says. When you log in, your practice trades are saved in your account, and our team can see them to help you learn.', 'मेरी उम्र 18 या उससे ज़्यादा है और मैं सहमत हूँ कि मेरी जानकारी का इस्तेमाल इसके हिसाब से हो: <a href="policies.html#privacy" target="_blank" rel="noopener">प्राइवेसी पॉलिसी</a>। लॉगिन करने पर आपके प्रैक्टिस ट्रेड आपके अकाउंट में सेव होते हैं, और हमारी टीम आपको सिखाने के लिए इन्हें देख सकती है।')}</span></label>` : ""}
    <label class="ck"><input type="checkbox" name="wa"${u.wa ? " checked" : ""}><span>${T("Optional: send me lessons and website news on WhatsApp. Never tips or buy and sell calls.", "ज़रूरी नहीं: मुझे WhatsApp पर सीखने की चीज़ें और वेबसाइट की खबर भेजें। कोई टिप या buy/sell कॉल नहीं।")}</span></label>
    <button class="btn primary" type="submit">${first ? T("Finish", "पूरा करें") : T("Save", "सेव करें")}</button><p class="cf-status bad" role="status"></p>${first ? "" : `<button class="aclk" type="button" data-a="home">${T("Go Back", "वापस")}</button>`}</form>`;
  const plans = [[1, 49], [3, 147], [6, 294], [12, 399]]; // the same in the Worker (PRICE) and _build/sale.py (YEAR)
  const payForm = () => `<form class="form" data-f="pay"><div class="acq"><img src="${HI ? "../" : ""}img/upi-qr.jpg" width="150" height="152" alt="${T("UPI QR code for paying Stock Market Guru Ji", "Stock Market Guru Ji का UPI QR कोड")}"><ol><li>${T("Scan this QR in any UPI app and pay for your plan.", "किसी भी UPI ऐप से यह QR स्कैन करें और अपने प्लान का पेमेंट करें।")}</li><li>${T("Copy the UTR number from the payment details.", "पेमेंट की जानकारी से UTR नंबर कॉपी करें।")}</li><li>${T("Enter it below. We check it and switch Premium on.", "उसे नीचे डालें। हम जाँचकर Premium चालू कर देते हैं।")}</li></ol></div>
    <a class="aclk" href="${HI ? "../" : ""}img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">${T("On your phone? Download the QR", "फ़ोन पर हैं? QR डाउनलोड करें")}</a>
    <label>${T("Plan", "प्लान")}<select name="months">${plans.map(([m, r]) => `<option value="${m}">${m} ${T(m > 1 ? "months" : "month", m > 1 ? "महीने" : "महीना")} · ₹${r}${r < m * 49 ? T(` (save ₹${m * 49 - r})`, ` (₹${m * 49 - r} की बचत)`) : ""}</option>`).join("")}</select></label>
    <label>${T("UTR / Transaction Number", "UTR / ट्रांज़ैक्शन नंबर")}<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="${T("12-digit number from your UPI app", "UPI ऐप से 12 अंकों का नंबर")}"></label>
    <button class="btn primary" type="submit">${T("Send for Checking", "जाँच के लिए भेजें")}</button><p class="cf-status bad" role="status"></p>
    <small>${T('Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>). Nothing renews automatically. Never share your UPI PIN or OTP.', 'पेमेंट नॉन-रिफंडेबल है (<a href="policies.html#refund">रिफंड पॉलिसी</a>)। कुछ भी अपने आप रिन्यू नहीं होता। अपना UPI PIN या OTP कभी न बताएँ।')}</small></form>`;
  // All 8 books and a year of Premium in one payment: only while it saves this member money. 999, and 699 in the sale (_build/sale.py)
  const packLine = u => { const p = [99, 149, 149, 199, 149, 149, 99, 199], rest = p.reduce((a, x, i) => a + ((i ? u.books?.[i + 1] : u.book)?.on ? 0 : x), 0), pk = document.documentElement.classList.contains("ny") ? 699 : 999; return rest + 399 > pk && u.combo?.st !== "wait" && u.pay?.st !== "wait" ? `<p><a href="${HI ? "../" : ""}pack.html">${pk < 999 ? T("Winter Sale: all 8 books and 1 year of the journal for ₹699", "विंटर सेल: सभी 8 किताबें और 1 साल का जर्नल ₹699 में") : T("With all 8 books: ₹999 for everything", "सभी 8 किताबों के साथ: सब कुछ ₹999 में")}</a></p>` : ""; };
  function home(u) {
    const p = u.premium, wait = u.pay?.st === "wait", st = p?.on ? ["ok", p.exp >= "2090" ? T("Active: Lifetime", "चालू: हमेशा के लिए") : T("Active Till ", "चालू है, ") + nice(p.exp) + T("", " तक")] : p ? ["", T("Ended on ", "खत्म हुआ: ") + nice(p.exp)] : ["", T("Not Active", "चालू नहीं")];
    const waiting = `<div class="acw"><b>${T("Payment Being Checked", "पेमेंट की जाँच हो रही है")}</b><br>UTR ${h(u.pay?.utr)}. ${T("Usually within 24 hours, Monday to Saturday. This page updates by itself. No code is needed.", "आम तौर पर 24 घंटे में, सोमवार से शनिवार। यह पेज अपने आप बदल जाएगा। किसी कोड की ज़रूरत नहीं।")}</div>`;
    const lost = u.pay?.st === "no" ? `<div class="acw bad">${T(`We could not find a payment with UTR ${h(u.pay.utr)}. Check the number and send it again, or <a href="contact.html">contact us</a>.`, `UTR ${h(u.pay.utr)} वाला पेमेंट नहीं मिला। नंबर जाँचकर फिर भेजें, या <a href="contact.html">हमसे संपर्क करें</a>।`)}</div>` : "";
    const row = (k, v) => `<div class="acr"><span>${k}</span><b>${v}</b></div>`;
    return `<div class="acg"><div class="card"><span class="acs ${st[0]}">${st[1]}</span><h2>${T("Trading Journal Premium", "ट्रेडिंग जर्नल Premium")}</h2>
      ${p?.on ? `<p>${T("The journal opens with this login. You do not need to log in again.", "जर्नल इसी लॉगिन से खुलता है। दोबारा लॉगिन करने की ज़रूरत नहीं।")}</p><a class="btn primary" href="https://journal.stockmarketguruji.co.in/#add">${T("Open the Journal", "जर्नल खोलें")}</a>` : `<p>${T("₹49 a month, or ₹399 for a year. No code: it opens with your account.", "₹49 महीना, या पूरे साल के ₹399। कोई कोड नहीं: आपके अकाउंट से खुलता है।")}</p>${packLine(u)}`}
      ${lost}${wait ? waiting : p?.on ? (p.exp >= "2090" ? "" : `<details class="acm" id="renew"${location.hash === "#renew" ? " open" : ""}><summary>${T("Add More Months", "और महीने जोड़ें")}</summary>${packLine(u)}${payForm()}</details>`) : payForm()}
      ${p?.on ? "" : `<details class="acm"><summary>${T("I Have an Access Code", "मेरे पास access code है")}</summary><form class="form" data-f="link"><label>${T("Access Code", "Access code")}<input name="code" maxlength="16" autocapitalize="characters" autocomplete="off" placeholder="SMG-XXXX-XXXX"></label><button class="btn ghost" type="submit">${T("Add to My Account", "मेरे अकाउंट में जोड़ें")}</button><p class="cf-status bad" role="status"></p></form></details>`}
      ${u.devices.length ? `<h3>${T("Journal Devices", "जर्नल वाले डिवाइस")} (${u.devices.length} / ${u.max})</h3>${u.devices.map(d => `<div class="acr"><span>${h(d.name)}<br><small>${T("Since ", "")}${nice(d.at)}${T("", " से")}</small></span><button class="aclk" type="button" data-a="unlink" data-id="${h(d.id)}">${T("Remove", "हटाएँ")}</button></div>`).join("")}` : ""}<p class="cf-status bad" id="acErr" role="status"></p></div>
      ${bookCard(u)}<div class="card"><h2>${T("My Details", "मेरी जानकारी")}</h2>${row(T("Name", "नाम"), h(u.name))}${row(T("Email", "ईमेल"), h(u.email))}${row("WhatsApp", h(u.phone))}${row(T("Lessons on WhatsApp", "WhatsApp पर सीखने की चीज़ें"), u.wa ? T("Yes", "हाँ") : T("No", "नहीं"))}
      <button class="aclk" type="button" data-a="edit">${T("Edit My Details", "मेरी जानकारी बदलें")}</button><button class="aclk" type="button" data-a="logout">${T("Log Out", "लॉग आउट", "Log out")}</button><p class="acn">${T('Want your account deleted? Write to us from this email at <a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a>.', 'अकाउंट डिलीट करवाना है? इसी ईमेल से हमें <a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a> पर लिखें।')}</p></div></div>`;
  }
  // The books this member has or paid for, and the way to all of them
  function bookCard(u) {
    if (!u.book) return "";
    const pre = HI ? "../" : "", list = Object.entries({ 1: { t: "Trading: Zero Se Discipline Tak", ...u.book }, ...u.books }).filter(([, b]) => b.on || b.pay?.st === "wait" && !b.pay.combo);
    const cw = u.combo?.st === "wait" ? `<div class="acr"><span><b>${u.combo.pack ? T("Pack: All 8 Books and the Journal", "पैक: सभी 8 किताबें और जर्नल") : T("Combo: All 8 Books", "कॉम्बो: सभी 8 किताबें")}</b><br><small>${T("Payment Being Checked", "पेमेंट की जाँच हो रही है")}</small></span><a class="aclk" href="${pre}${u.combo.pack ? "pack" : "combo"}.html">${T("See", "देखें")}</a></div>` : "";
    const one = ([k, b]) => `<div class="acr"><span><b>${h(b.t)}</b><br><small>${b.on ? T("Yours for Life", "हमेशा के लिए आपकी") : T("Payment Being Checked", "पेमेंट की जाँच हो रही है")}</small></span><a class="aclk" href="${pre}${k > 1 ? `book-${k}` : "book"}.html">${b.on ? T("Open", "खोलें") : T("See", "देखें")}</a></div>
      ${b.on && b.devices.length ? `<details class="acm"><summary>${T("Devices", "डिवाइस")} (${b.devices.length} / 2)</summary>${b.devices.map(d => `<div class="acr"><span>${h(d.name)}<br><small>${T("Since ", "")}${nice(d.at)}${T("", " से")}</small></span><button class="aclk" type="button" data-a="unlink" data-bk="${k}" data-id="${h(d.id)}">${T("Remove", "हटाएँ")}</button></div>`).join("")}</details>` : ""}`;
    return `<div class="card acb"><h2>${T("My Books", "मेरी किताबें")}</h2>${list.length || cw ? cw + list.map(one).join("") : `<p>${T("8 trading books with charts and quizzes, ₹99 to ₹199 each, one time. Chapter 1 of every book is free.", "चार्ट और क्विज़ के साथ ट्रेडिंग की 8 किताबें, हर एक ₹99 से ₹199, एक बार। हर किताब का चैप्टर 1 फ्री है।")}</p>`}<p class="cf-status bad" id="acErrB" role="status"></p><a class="btn ghost" href="${pre}books.html">${T("See All 8 Books", "सभी 8 किताबें देखें")}</a></div>`;
  }
  function draw(u) {
    U = u; clearTimeout(timer);
    if (!u) { box.innerHTML = `<div class="card" style="max-width:420px"><h2>${T("Log in or Sign Up", "लॉगिन या साइन अप", "Login ਜਾਂ sign up")}</h2><p>${T("One button for both. New here? Your account is made the first time.", "दोनों के लिए एक ही बटन। नए हैं? पहली बार में अकाउंट बन जाएगा।", "ਦੋਵਾਂ ਲਈ ਇੱਕੋ button। ਨਵੇਂ ਹੋ? ਪਹਿਲੀ ਵਾਰ ਵਿੱਚ account ਬਣ ਜਾਵੇਗਾ।")}</p>${signIn()}</div>`; gButton($(".gb", box), $(".cf-status", box), go); return; }
    box.innerHTML = u.done ? home(u) : `<div style="max-width:460px">${profile(u, true)}</div>`;
    if (u.pay?.st === "wait") timer = setTimeout(refresh, 45000);
  }
  function go(u) { if (u.done && next()) location.replace(next()); else { draw(u); if (location.hash === "#renew") $("#renew")?.scrollIntoView({ block: "center" }); } }
  // Redraw only when something changed and the visitor is not typing
  async function refresh() {
    clearTimeout(timer); if (!get()) return;
    if (document.hidden) { timer = setTimeout(refresh, 45000); return; }
    const o = await call("me");
    if (o.ok && JSON.stringify(o.user) !== JSON.stringify(U) && !box.contains(document.activeElement?.closest?.("form"))) draw(o.user);
    else if (U?.pay?.st === "wait") timer = setTimeout(refresh, 45000);
  }
  if (box) {
    box.addEventListener("submit", async e => {
      e.preventDefault(); const f = e.target, k = f.dataset.f, d = Object.fromEntries(new FormData(f)), st = $(".cf-status", f), b = $("[type=submit]", f);
      if (k === "profile") { d.wa = !!d.wa; d.agree = d.pn = !!d.agree; } if (k === "pay") d.months = +d.months;
      b.disabled = true; st.textContent = ""; const o = await call(k, d); b.disabled = false;
      if (!o.ok) { st.textContent = say(o.error); return; }
      go(o.user);
    });
    box.addEventListener("click", async e => {
      const b = e.target.closest("[data-a]"); if (!b) return; const a = b.dataset.a, err = t => { const x = $(b.dataset.bk ? "#acErrB" : "#acErr"); if (x) x.textContent = t; };
      if (a === "home") draw(U);
      if (a === "edit") box.innerHTML = `<div style="max-width:460px">${profile(U, false)}</div>`;
      if (a === "unlink") { b.disabled = true; const o = await call(b.dataset.bk ? `book${b.dataset.bk > 1 ? b.dataset.bk : ""}/unlink` : "unlink", { id: b.dataset.id }); b.disabled = false; o.ok ? draw(o.user) : err(say(o.error)); }
      if (a === "logout") { b.disabled = true; logout(); }
    });
    open = () => { if (get()) { box.innerHTML = `<p>${T("Loading Your Account…", "आपका अकाउंट खुल रहा है…")}</p>`; call("me").then(o => o.ok ? go(o.user) : o.error === "session" || (box.innerHTML = `<p>${say(o.error)}</p>`)); } else draw(null); }; open();
    document.addEventListener("visibilitychange", () => { if (!document.hidden && U) refresh(); });
  }
  document.querySelectorAll("[data-smg-login]").forEach(x => x.hidden = false);
  button();
  // Back on this page after a login, another account or a log out in the journal or in another tab
  function changed() {
    if (bound !== null && uid() !== bound) return location.reload();
    button(); if (open) open(); else if (get()) call("me");
  }
  const look = () => { if (!document.hidden && adopt()) changed(); };
  document.addEventListener("visibilitychange", look); addEventListener("pageshow", e => { if (e.persisted) look(); }); addEventListener("focus", look);
  addEventListener("storage", e => { if (e.key !== KEY) return; if (bound !== null && uid() !== bound) location.reload(); else button(); });
  // Premium ends within 7 days: a reminder to renew, on every second day at most and 4 times in all.
  // The journal app shows the same reminder. Both count in one cookie: end date|times shown|last day. The journal's index.html has the same code.
  const RC = "smg_renew", dayIn = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5), ist = () => new Date(Date.now() + 5.5 * 36e5).toISOString().slice(0, 10);
  const ends = exp => { const n = exp ? dayIn(ist(), exp) : -1; return n >= 0 && n <= 7 ? n : -1; };
  const seen = exp => { const [e, n, d] = ((new RegExp("(?:^|; )" + RC + "=([^;]*)").exec(document.cookie) || [])[1] || "").split("|"); return e === exp ? [+n || 0, d] : [0, ""]; };
  const due = exp => { const [n, d] = seen(exp); return ends(exp) >= 0 && n < 4 && !(d && dayIn(d, ist()) < 2); };
  async function renew() {
    const o = await call("me"), u = o.ok && o.user, exp = u && u.premium?.on ? u.premium.exp : ""; // renewed meanwhile, or the payment is being checked: no reminder
    if (!due(exp) || u.pay?.st === "wait" || u.combo?.st === "wait" && u.combo.pack) return;
    if (document.hidden || $("dialog[open]") || /INPUT|SELECT|TEXTAREA/.test(document.activeElement?.tagName)) return;
    document.cookie = `${RC}=${exp}|${seen(exp)[0] + 1}|${ist()}; path=/; max-age=1728000; samesite=lax${location.protocol === "https:" ? "; secure" : ""}${/(^|\.)stockmarketguruji\.co\.in$/.test(location.hostname) ? "; domain=stockmarketguruji.co.in" : ""}`;
    const n = ends(exp), d = document.createElement("dialog"); d.className = "acd"; d.setAttribute("aria-labelledby", "rnH");
    d.innerHTML = `<button class="acx" data-x type="button" aria-label="${T("Close", "बंद करें", "ਬੰਦ ਕਰੋ")}">×</button><h2 id="rnH" tabindex="-1" autofocus style="outline:0">${n > 1 ? T(`Your Journal ends in ${n} days`, `आपका जर्नल ${n} दिन में खत्म हो रहा है`, `ਤੁਹਾਡਾ journal ${n} ਦਿਨਾਂ ਵਿੱਚ ਖ਼ਤਮ ਹੋ ਰਿਹਾ ਹੈ`) : n ? T("Your Journal ends tomorrow", "आपका जर्नल कल खत्म हो रहा है", "ਤੁਹਾਡਾ journal ਕੱਲ੍ਹ ਖ਼ਤਮ ਹੋ ਰਿਹਾ ਹੈ") : T("Your Journal ends today", "आपका जर्नल आज खत्म हो रहा है", "ਤੁਹਾਡਾ journal ਅੱਜ ਖ਼ਤਮ ਹੋ ਰਿਹਾ ਹੈ")}</h2>
      <p>${T(`It is on till ${nice(exp)}. New months are added after that date, so you lose no days.`, `यह ${nice(exp)} तक चालू है। नए महीने उसके बाद जुड़ते हैं, इसलिए कोई दिन बेकार नहीं जाता।`, `ਇਹ ${nice(exp)} ਤੱਕ ਚਾਲੂ ਹੈ। ਨਵੇਂ ਮਹੀਨੇ ਉਸ ਤੋਂ ਬਾਅਦ ਜੁੜਦੇ ਹਨ, ਇਸ ਲਈ ਕੋਈ ਦਿਨ ਬੇਕਾਰ ਨਹੀਂ ਜਾਂਦਾ।`)}</p><p><b>${T("₹49 a month, or ₹399 for a year", "₹49 महीना, या पूरे साल के ₹399", "₹49 ਮਹੀਨਾ, ਜਾਂ ਪੂਰੇ ਸਾਲ ਦੇ ₹399")}</b></p>
      <a href="${accountUrl}#renew" style="display:flex;justify-content:center;align-items:center;min-height:50px;border-radius:8px;background:#0b2545;color:#fff;font-weight:700;text-decoration:none">${T("Renew", "रिन्यू करें", "Renew ਕਰੋ")}</a><button data-x type="button" style="display:block;min-height:44px;margin:8px auto 0;padding:0 14px;border:0;background:none;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">${T("Not Now", "अभी नहीं", "ਹੁਣੇ ਨਹੀਂ")}</button>`;
    document.body.append(d); d.addEventListener("close", () => d.remove()); d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-x]")) d.close(); }); d.showModal();
  }
  const pe = uid() && get().prem; SMG.ending = ends(pe) >= 0; // winter.js stays quiet in these days
  if (due(pe) && !box && /\/((hi|pa)\/)?((index|books|journal|tools)\.html)?$/.test(location.pathname)) setTimeout(renew, 2000);
  // Premium can start or end at any time: ask the server now and then
  const me = get(); if (me && !box && (uid() && !own() || me.at === undefined || Date.now() - me.at > (me.prem ? 6 * 36e5 : 6e5))) call("me");
})();
