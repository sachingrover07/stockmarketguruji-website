// The book cart: some books in one payment. Kept in this browser (smg_cart); prices come from the page (SMGSHOP, _build/book.py).
// books.html: add buttons and a bar at the bottom. book pages: book.js asks SMGCart. cart.html: the list and the payment (/acc/pay, plan "cart").
(() => {
  const D = window.SMGSHOP, KEY = "smg_cart", S = window.SMG || {}, B = D.b; // B: [name, price, page], book 1 first
  const W = document.documentElement.classList.contains("ny"), comboP = W ? D.s : D.p, ALL = W ? "all 8 books and the Trading Journal for 1 year" : "all 8 books", LINK = W ? "pack.html" : "combo.html", // in the sale the pack costs less than the combo (_build/sale.py)
    inr = n => "₹" + n.toLocaleString("en-IN");
  const h = s => String(s ?? "").replace(/[&<>"']/g, c => "&#" + c.charCodeAt(0) + ";"), many = n => n === 1 ? "1 book" : n + " books";
  let mem = null; // when the browser does not let us keep anything
  const get = () => { let v = mem; if (!v) try { v = JSON.parse(localStorage.getItem(KEY)); } catch {} return Array.isArray(v) ? [...new Set(v)].filter(k => Number.isInteger(k) && B[k - 1]).sort((a, b) => a - b) : []; };
  const put = v => { try { localStorage.setItem(KEY, JSON.stringify(v)); mem = null; } catch { mem = v; } paint(); };
  const add = k => put([...get(), k]), del = k => { if (get().includes(k)) put(get().filter(x => x !== k)); }, sum = (v = get()) => v.reduce((a, k) => a + B[k - 1][1], 0);
  window.SMGCart = { get, add, del, sum, text: () => `${many(get().length)}, ${inr(sum())}` };

  // ---------- books.html ----------
  let bar;
  function paint() {
    const v = get(), btns = document.querySelectorAll("[data-add]");
    btns.forEach(b => { const on = v.includes(+b.dataset.add); b.textContent = on ? "✓ In cart. Remove" : "Add to cart"; b.classList.toggle("on", on); b.setAttribute("aria-label", `${on ? "Remove from cart" : "Add to cart"}: ${B[b.dataset.add - 1][0]}`); });
    if (!btns.length) return;
    if (!bar) { bar = document.createElement("div"); bar.className = "ctb"; bar.setAttribute("role", "status"); document.body.append(bar); }
    bar.hidden = !v.length; document.body.classList.toggle("has-ctb", !!v.length);
    if (v.length) bar.innerHTML = `<span><b>${many(v.length)} · ${inr(sum())}</b>${sum() > comboP ? `<small>${W ? "All 8 + journal" : "All 8 cost"} only ${inr(comboP)}</small>` : ""}</span><a class="btn primary" href="cart.html">View cart</a>`;
  }
  document.addEventListener("click", e => { const b = e.target.closest?.("[data-add]"); if (!b) return; const k = +b.dataset.add; get().includes(k) ? del(k) : add(k); });
  addEventListener("storage", e => { if (e.key === KEY) { paint(); draw?.(); } }); addEventListener("pageshow", e => { if (e.persisted) { paint(); draw?.(); } });
  let draw; paint();

  // ---------- cart.html ----------
  const el = document.getElementById("cart"); if (!el) return;
  let user = null, fail = "", timer; const $ = i => document.getElementById(i), of = k => k === 1 ? user?.book : user?.books?.[k];
  const say = e => ({ net: "No internet connection. Please check it and try again.", slow: "Too many tries. Please wait a while and try again.", session: "Please log in again.", utr: "Please check the UTR number. It is usually 12 digits.", used: "This UTR has already been used.", have: "You already have one of these books. We took it out of the cart. Please check the new total.", combo: "All 8 books together cost less than this cart. Please see the offer on the Books page." })[e] || "Something went wrong. Please try again after some time.";
  const img = k => `<img src="img/books/s${k}.webp" width="464" height="656" alt="">`;
  const row = (k, end) => `<li>${img(k)}<a href="${B[k - 1][2]}">${h(B[k - 1][0])}<small>Book ${k}</small></a><b>${inr(B[k - 1][1])}</b>${end}</li>`;
  const byUtr = st => { const g = new Map(); B.forEach((_, i) => { const b = of(i + 1); if (b && !b.on && b.pay?.st === st && !b.pay.combo) g.set(b.pay.utr, [...g.get(b.pay.utr) || [], i + 1]); }); return [...g]; };
  draw = (note = "") => {
    clearTimeout(timer); const typed = $("ctF")?.utr.value || "";
    const busy = k => of(k)?.on || of(k)?.pay?.st === "wait"; for (const k of get()) if (busy(k)) del(k); // bought already, or its payment is being checked
    const v = get(), t = sum(v), rest = B.map((_, i) => i + 1).filter(k => !v.includes(k) && !busy(k)), wait = byUtr("wait"), lost = byUtr("no").filter(([, ks]) => ks.some(k => !v.includes(k)));
    const top = wait.map(([u, ks]) => `<div class="cb-w"><b>We are checking your payment</b><br>UTR ${h(u)}: ${ks.map(k => h(B[k - 1][0])).join(", ")}. Usually within 24 hours, Monday to Saturday. This page will update by itself.</div>`).join("") +
      (user?.combo?.st === "wait" ? `<div class="cb-w"><b>We are checking your payment for all 8 books</b><br>UTR ${h(user.combo.utr)}. Usually within 24 hours, Monday to Saturday.</div>` : "") +
      lost.map(([u, ks]) => `<div class="cb-w bad">We could not find the payment with UTR ${h(u)} (${ks.map(k => h(B[k - 1][0])).join(", ")}). Check the number and send it again, or <a href="contact.html">contact us</a>. <button class="ctl" type="button" data-back="${ks.join()}">Put back in the cart</button></div>`).join("");
    const list = v.length ? `<ul class="cb-l">${v.map(k => row(k, `<button class="ctl" type="button" data-del="${k}" aria-label="Remove: ${h(B[k - 1][0])}">Remove</button>`)).join("")}</ul><dl class="cb-t ctt"><dt>${many(v.length)}</dt><dd><b>${inr(t)}</b></dd></dl>` : `<p>${wait.length || user?.combo?.st === "wait" ? "Nothing else is in your cart." : "Your cart is empty."} <a href="books.html">See all books</a></p>`;
    const more = rest.length ? `<h2 class="ctm">Add another book</h2><ul class="cb-l">${rest.map(k => row(k, `<button class="ctl" type="button" data-put="${k}" aria-label="Add: ${h(B[k - 1][0])}">Add</button>`)).join("")}</ul>` : "";
    const left = comboP - t; let pay = "";
    if (v.length) {
      if (left < 0) pay = `<div class="card"><h2>All 8 books cost less</h2><p>Your cart is ${inr(t)}. ${W ? "In the Winter Sale, all 8 books and the Trading Journal for 1 year" : "All 8 books together"} are only <b>${inr(comboP)}</b>.</p><a class="btn primary" href="${LINK}">${W ? "Get the pack" : "Buy all 8"} for ${inr(comboP)}</a></div>`;
      else pay = `<div class="card"><div class="cb-pr">${inr(t)}</div><p>One payment for ${many(v.length)}. <b>Lifetime access.</b></p>${v.length > 1 && left <= 260 ? `<p class="cb-w">${left ? `For ${inr(left)} more` : "For the same price"} you get <a href="${LINK}">${ALL}</a>.</p>` : ""}` +
        (!S.uid?.() ? `<p><b>First, log in with Google:</b></p><div id="ctG"></div><p class="cb-e" id="ctE" role="status"></p>`
        : !user ? fail ? `<p class="cb-w bad">${say(fail)}</p><button class="btn primary" type="button" data-again>Try again</button>` : "<p>Opening your account…</p>"
        : !user.done ? `<a class="btn primary" href="account.html?next=cart.html">Finish your details</a>`
        : `<div class="cb-q"><img src="img/upi-qr.jpg" width="150" height="152" alt="UPI QR code of Stock Market Guru Ji"><ol><li>Scan with any UPI app and pay <b>${inr(t)}</b>.</li><li>Copy the UTR number from the payment details.</li><li>Enter it below. We check it and open ${v.length > 1 ? `these ${v.length} books` : "the book"} for you.</li></ol></div><a class="cb-d" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">On a phone? Download the QR code</a>
          <form class="form" id="ctF"><label>UTR / transaction number<input name="utr" inputmode="numeric" maxlength="26" autocomplete="off" placeholder="12-digit number from your UPI app" value="${h(typed)}"></label><button class="btn primary" type="submit">Send for checking</button><p class="cb-e" id="ctE" role="status"></p></form><small>Pay the full total in one payment. Never tell anyone your UPI PIN or OTP.</small>`) + "</div>";
    }
    el.innerHTML = `<div>${top}${v.length ? "<h2>Your books</h2>" : ""}${list}${v.length ? "" : more}</div><div class="cb-p">${pay}${v.length ? more : ""}</div>`;
    if ($("ctG")) S.login?.($("ctG"), $("ctE"), "cart.html"); if (note && $("ctE")) $("ctE").textContent = note;
    if (wait.length || user?.combo?.st === "wait") timer = setTimeout(check, 45000);
  };
  async function check() {
    if (document.hidden || el.contains(document.activeElement?.closest?.("form"))) { timer = setTimeout(check, 45000); return; }
    const o = await S.call("me"); if (o.ok) user = o.user; draw();
  }
  el.addEventListener("click", e => {
    const b = e.target.closest("button"), d = b?.dataset; if (!d) return;
    if (d.del) del(+d.del); else if (d.put) add(+d.put); else if (d.back) put([...get(), ...d.back.split(",").map(Number)]); else if ("again" in d) return start(); else return;
    draw(); // the list is drawn new: keep the keyboard where it was useful
    (el.querySelector(d.put ? `[data-del="${d.put}"]` : d.del ? `[data-put="${d.del}"]` : "[data-del]") || el.querySelector("a"))?.focus({ preventScroll: true });
  });
  el.addEventListener("submit", async e => {
    e.preventDefault(); const f = e.target, b = f.querySelector("button"), v = get(); b.disabled = true; $("ctE").textContent = "";
    const o = await S.call("pay", { plan: "cart", books: v, utr: f.utr.value }); b.disabled = false;
    if (o.user) user = o.user;
    if (o.ok) { f.reset(); put(get().filter(k => !v.includes(k))); draw(); scrollTo({ top: 0 }); } else if (o.user) draw(say(o.error)); else $("ctE").textContent = say(o.error);
  });
  async function start() { fail = ""; draw(); if (!S.uid?.()) return; const o = await S.call("me"); if (o.ok) user = o.user; else fail = o.error; draw(); }
  start();
})();
