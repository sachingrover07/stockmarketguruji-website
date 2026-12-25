// books.html: a book the member already has says so, and opens
(async () => {
  const S = window.SMG || {}; if (!S.uid?.()) return;
  const o = await S.call("me"); if (!o.ok) return;
  document.querySelectorAll("[data-b]").forEach(li => {
    const k = li.dataset.b, b = k === "1" ? o.user.book : o.user.books?.[k], wait = b?.pay?.st === "wait"; if (!b?.on && !wait) return;
    const p = li.querySelector(".bs-p"), a = li.querySelector(".bs-buy"), f = li.querySelector(".bs-free"), t = li.querySelector("h2").textContent;
    p.classList.add("own"); p.textContent = b.on ? "Yeh book aapki hai" : "Payment check ho raha hai";
    a.textContent = b.on ? "Padho" : "Dekho"; a.setAttribute("aria-label", a.textContent + ": " + t); if (b.on) { a.href = a.getAttribute("href").split("#")[0]; f.remove(); }
  });
})();
