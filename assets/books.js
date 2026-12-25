// books.html: a book the member already has says so, and opens. The combo shows only while it saves this member money.
(async () => {
  const S = window.SMG || {}; if (!S.uid?.()) return;
  const o = await S.call("me"); if (!o.ok) return; const u = o.user, of = k => k === "1" ? u.book : u.books?.[k];
  document.querySelectorAll("[data-b]").forEach(li => {
    const b = of(li.dataset.b), wait = b?.pay?.st === "wait"; if (!b?.on && !wait) return;
    const p = li.querySelector(".bs-p"), a = li.querySelector(".bs-buy"), f = li.querySelector(".bs-free"), t = li.querySelector("h2").textContent;
    p.classList.add("own"); p.textContent = b.on ? "Yeh book aapki hai" : "Payment check ho raha hai";
    a.textContent = b.on ? "Padho" : "Dekho"; a.setAttribute("aria-label", a.textContent + ": " + t); if (b.on) { a.href = a.getAttribute("href").split("#")[0]; f.remove(); }
  });
  const el = document.getElementById("combo"), c = JSON.parse(el.dataset.c), left = c.all.filter((_, i) => !of(String(i + 1))?.on), rest = left.reduce((a, b) => a + b, 0), inr = n => "₹" + n.toLocaleString("en-IN");
  if (u.combo?.st === "wait" && left.length) { el.querySelector("p").textContent = "Aapka payment check ho raha hai. Aam taur par 24 ghante mein, Somvaar se Shanivaar."; el.querySelector(".bs-p").remove(); el.querySelector(".btn").textContent = "Dekho"; }
  else if (rest <= c.p) el.remove();
  else if (left.length < c.all.length) el.querySelector("p").textContent = `Baaki ${left.length} books alag-alag ${inr(rest)}. Combo mein ${inr(rest - c.p)} ki bachat.`;
})();
