// combo.html: all 8 books in one payment. The payment goes to the Worker (/acc/pay, plan "combo"); the owner checks it and opens the books.
(async () => {
  const C = window.SMGCOMBO, S = window.SMG || {}, el = document.getElementById("cbPay"), first = el.innerHTML; let timer, user;
  const h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";"), inr = n => "₹" + n.toLocaleString("en-IN"), $ = i => document.getElementById(i);
  const say = e => ({ net: "Internet nahi chal raha. Dekhkar phir koshish karo.", slow: "Bahut baar koshish hui. Thodi der baad phir karo.", session: "Phir se login karo.", utr: "UTR number dekho. Yeh aam taur par 12 ank ka hota hai.", used: "Yeh UTR pehle hi istemaal ho chuka hai." })[e] || "Kuch gadbad hui. Thodi der baad phir koshish karo.";
  const has = i => !!(i ? user?.books?.[i + 1] : user?.book)?.on;
  function draw() {
    const n = C.all.filter((_, i) => has(i)).length, rest = C.all.reduce((a, p, i) => a + (has(i) ? 0 : p), 0), y = user?.combo;
    document.querySelectorAll(".cb-l li").forEach((li, i) => { if (has(i)) li.querySelector("b").textContent = "Aapki hai"; });
    if (!user) { el.innerHTML = first + `<p><b>Pehle Google se login karo:</b></p><div id="cbG"></div><p class="cb-e" id="cbE" role="status"></p>`; return S.login?.($("cbG"), $("cbE"), "combo.html"); }
    if (!user.done) { el.innerHTML = first + `<a class="btn primary" href="account.html?next=combo.html">Apni jaankari poori karo</a>`; return; }
    if (n === C.all.length) { el.innerHTML = `<h2>Aathon books aapki hain</h2><p>Kisi bhi book par tap karke padho.</p><a class="btn primary" href="books.html">Books kholo</a>`; return; }
    if (y?.st === "wait") { el.innerHTML = `<h2>Payment check ho raha hai</h2><p>UTR ${h(y.utr)}. Aam taur par 24 ghante mein, Somvaar se Shanivaar. Yeh page apne aap badal jayega.</p>`; clearTimeout(timer); timer = setTimeout(check, 45000); return; }
    if (rest <= C.p) { el.innerHTML = `<h2>Aapke liye combo mehnga padega</h2><p>Aapke paas ${n} books pehle se hain. Baaki ${C.all.length - n} alag se lene par sirf ${inr(rest)} lagenge.</p><a class="btn primary" href="books.html">Baaki books dekho</a>`; return; }
    el.innerHTML = first + (n ? `<p class="cb-w">Aapke paas ${n === 1 ? "1 book" : n + " books"} pehle se ${n === 1 ? "hai" : "hain"}. Baaki ${C.all.length - n} alag se: ${inr(rest)}. Combo se bachat: ${inr(rest - C.p)}.</p>` : "") +
      (y?.st === "no" ? `<p class="cb-w bad">UTR ${h(y.utr)} wala payment nahi mila. Number dekhkar phir bhejo, ya <a href="contact.html">humse sampark karo</a>.</p>` : "") +
      `<div class="cb-q"><img src="img/upi-qr.jpg" width="150" height="152" alt="Stock Market Guru Ji ka UPI QR code"><ol><li>Kisi bhi UPI app se scan karke <b>${inr(C.p)}</b> bhejo.</li><li>Payment ki jaankari se UTR number copy karo.</li><li>Neeche daalo. Hum check karke aathon books khol dete hain.</li></ol></div><a class="cb-d" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">Phone par ho? QR download karo</a>
      <form class="form" id="cbF"><label>UTR / transaction number<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="UPI app se 12 ank ka number"></label><button class="btn primary" type="submit">Check ke liye bhejo</button><p class="cb-e" id="cbE" role="status"></p></form><small>UPI PIN ya OTP kabhi kisi ko mat batao.</small>`;
  }
  async function check() {
    if (document.hidden) { timer = setTimeout(check, 45000); return; }
    const o = await S.call("me"); if (o.ok) { user = o.user; draw(); } else { clearTimeout(timer); timer = setTimeout(check, 45000); }
  }
  el.addEventListener("submit", async e => {
    e.preventDefault(); const f = e.target, b = f.querySelector("button"); b.disabled = true; $("cbE").textContent = "";
    const o = await S.call("pay", { plan: "combo", utr: f.utr.value }); b.disabled = false;
    if (o.user) { user = o.user; draw(); } else $("cbE").textContent = say(o.error);
  });
  el.addEventListener("click", e => { if (e.target.id === "cbAgain") start(); });
  async function start() {
    if (!S.uid?.()) return draw();
    const o = await S.call("me"); if (o.ok) { user = o.user; draw(); } else if (o.error === "session") draw();
    else el.innerHTML = first + `<p class="cb-w bad">${say(o.error)}</p><button class="btn primary" id="cbAgain" type="button">Phir koshish karo</button>`;
  }
  start();
})();
