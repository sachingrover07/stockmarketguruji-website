// books.html: a book the member already has says so, and opens. The combo shows only while it saves this member money.
(async () => {
  const S = window.SMG || {}; if (!S.uid?.()) return;
  const o = await S.call("me"); if (!o.ok) return; const u = o.user, of = k => k === "1" ? u.book : u.books?.[k];
  document.querySelectorAll("[data-b]").forEach(li => {
    const b = of(li.dataset.b), wait = b?.pay?.st === "wait"; if (!b?.on && !wait) return;
    const p = li.querySelector(".bs-p"), a = li.querySelector(".bs-buy"), f = li.querySelector(".bs-free"), t = li.querySelector("h2").textContent;
    p.classList.add("own"); p.textContent = b.on ? "You have this book" : "Checking your payment";
    a.textContent = b.on ? "Read" : "View"; a.setAttribute("aria-label", a.textContent + ": " + t); li.querySelector(".bs-add")?.remove(); window.SMGCart?.del(+li.dataset.b); if (b.on) { a.href = a.getAttribute("href").split("#")[0]; f.remove(); }
  });
  const W = document.documentElement.classList.contains("ny"), c = JSON.parse(document.getElementById("combo").dataset.c), el = document.getElementById(W ? "sale" : "combo"); // in the sale: the pack, with a year of the journal (_build/sale.py)
  if (W) c.p = c.s;
  const left = c.all.filter((_, i) => !of(String(i + 1))?.on), rest = left.reduce((a, b) => a + b, 0), all = rest + (W ? c.y : 0), inr = n => "₹" + n.toLocaleString("en-IN");
  if (u.combo?.st === "wait" || rest <= 600) document.getElementById("pack")?.remove(); // the pack saves nothing for someone who has most books (_build/sale.py: PACK - YEAR)
  if (u.combo?.st === "wait" && left.length) { el.querySelector("p").textContent = "We are checking your payment. Usually within 24 hours, Monday to Saturday."; el.querySelector(".bs-p").remove(); el.querySelector(".btn").textContent = "View"; }
  else if (!left.length || all <= c.p) el.remove();
  else if (left.length < c.all.length) el.querySelector(".bs-p").textContent = inr(c.p), el.querySelector("p").textContent = `The other ${left.length === 1 ? "book costs" : left.length + " books cost"} ${inr(rest)}${W ? ` and a year of the journal ${inr(c.y)}` : " one by one"}. You save ${inr(all - c.p)}.`;
})();
