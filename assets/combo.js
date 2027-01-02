// combo.html: all 8 books in one payment. pack.html: the same and a year of the journal. The payment goes to the Worker (/acc/pay, plan "combo" or "pack"); the owner checks it and opens the books.
(async () => {
  const C = window.SMGCOMBO, W = document.documentElement.classList.contains("ny"), S = window.SMG || {}, el = document.getElementById("cbPay"), first = el.innerHTML; let timer, user;
  const PK = C.plan === "pack", PG = PK ? "pack.html" : "combo.html", YR = C.year || (W ? C.y : 0); // YR: the price of the year in the pack
  if (W) C.p = C.s; // the sale on the pack (_build/sale.py). combo.html then sends people to the pack, which costs less
  const h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";"), inr = n => "₹" + n.toLocaleString("en-IN"), $ = i => document.getElementById(i);
  const say = e => ({ net: "No internet connection. Please check it and try again.", slow: "Too many tries. Please wait a while and try again.", session: "Please log in again.", utr: "Please check the UTR number. It is usually 12 digits.", used: "This UTR has already been used." })[e] || "Something went wrong. Please try again after some time.";
  const has = i => !!(i ? user?.books?.[i + 1] : user?.book)?.on;
  function draw() {
    const n = C.all.filter((_, i) => has(i)).length, rest = C.all.reduce((a, p, i) => a + (has(i) ? 0 : p), 0), y = user?.combo;
    document.querySelectorAll(".cb-l li").forEach((li, i) => { if (has(i)) li.querySelector("b").textContent = "You have it"; });
    if (W && !PK && !user) { el.innerHTML = first; return; }
    if (!user) { el.innerHTML = first + `<p><b>First, log in with Google:</b></p><div id="cbG"></div><p class="cb-e" id="cbE" role="status"></p>`; return S.login?.($("cbG"), $("cbE"), PG); }
    if (!user.done && (PK || !W)) { el.innerHTML = first + `<a class="btn primary" href="account.html?next=${PG}">Finish your details</a>`; return; }
    if (n === C.all.length) { el.innerHTML = `<h2>You have all 8 books</h2><p>${PK ? `For the journal alone, choose 12 months for ${inr(YR)} on <a href="account.html">your account page</a>.` : "Tap any book to read it."}</p><a class="btn primary" href="books.html">Open my books</a>`; return; }
    if (y?.st === "wait") { el.innerHTML = `<h2>We are checking your payment</h2><p>UTR ${h(y.utr)}. Usually within 24 hours, Monday to Saturday. This page will update by itself.</p>`; clearTimeout(timer); timer = setTimeout(check, 45000); return; }
    if (rest + YR <= C.p) { el.innerHTML = `<h2>Buying separately is cheaper for you</h2><p>You already have ${n} books. The other ${C.all.length - n} cost only ${inr(rest)} one by one${YR ? `, and a year of the journal ${inr(YR)}` : ""}.</p><a class="btn primary" href="books.html">See the other books</a>`; return; }
    const lost = y?.st === "no" && (!y.pack === !PK || W) ? `<p class="cb-w bad">We could not find the payment with UTR ${h(y.utr)}. Check the number and send it again, or <a href="contact.html">contact us</a>.</p>` : "";
    if (W && !PK) { el.innerHTML = first + lost; return; }
    const pr = PK && user.premium?.on ? user.premium.exp : ""; // a running journal: the Worker adds the 12 months after its last day (addMonthsTo)
    const run = !pr ? "" : `<p class="cb-w">${pr >= "2090" ? "Your Journal is already yours for life, so this pack only adds the books." : `Your Journal is on till ${new Date(pr + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })}. The 12 months are added after that, so you lose nothing.`}</p>`;
    el.innerHTML = first + (n ? `<p class="cb-w">You already have ${n === 1 ? "1 book" : n + " books"}. The other ${C.all.length - n} cost ${inr(rest)} one by one${PK ? `, and a year of the journal ${inr(YR)}` : ""}. You save ${inr(rest + YR - C.p)} with ${PK ? "this pack" : "the combo"}.</p>` : "") +
      run + lost +
      `<div class="cb-q"><img src="img/upi-qr.jpg" width="150" height="152" alt="UPI QR code of Stock Market Guru Ji"><ol><li>Scan with any UPI app and pay <b>${inr(C.p)}</b>.</li><li>Copy the UTR number from the payment details.</li><li>Enter it below. We check it and open all 8 books${PK ? " and the journal" : ""} for you.</li></ol></div><a class="cb-d" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">On a phone? Download the QR code</a>
      <form class="form" id="cbF"><label>UTR / transaction number<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="12-digit number from your UPI app"></label><button class="btn primary" type="submit">Send for checking</button><p class="cb-e" id="cbE" role="status"></p></form><small>Never tell anyone your UPI PIN or OTP.</small>`;
    if (n) el.querySelector(".cb-pr").textContent = inr(C.p); // the "% off" is for someone without any of the books
  }
  async function check() {
    if (document.hidden) { timer = setTimeout(check, 45000); return; }
    const o = await S.call("me"); if (o.ok) { user = o.user; draw(); } else { clearTimeout(timer); timer = setTimeout(check, 45000); }
  }
  el.addEventListener("submit", async e => {
    e.preventDefault(); const f = e.target, b = f.querySelector("button"); b.disabled = true; $("cbE").textContent = "";
    const o = await S.call("pay", { plan: PK ? "pack" : "combo", utr: f.utr.value }); b.disabled = false;
    if (o.user) { user = o.user; draw(); } else $("cbE").textContent = say(o.error);
  });
  el.addEventListener("click", e => { if (e.target.id === "cbAgain") start(); });
  async function start() {
    if (!S.uid?.()) return draw();
    const o = await S.call("me"); if (o.ok) { user = o.user; draw(); } else if (o.error === "session") draw();
    else el.innerHTML = first + `<p class="cb-w bad">${say(o.error)}</p><button class="btn primary" id="cbAgain" type="button">Try again</button>`;
  }
  start();
})();
