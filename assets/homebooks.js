// The books on the home page (English and Hindi): a member sees "Read" in place of the price on the books they have, and no "Buy the Combo" when it is of no use to them.
(async () => {
  const S = window.SMG || {}, box = document.getElementById("books"), me = S.uid?.(); if (!box || !me) return;
  const HI = document.documentElement.lang === "hi", PA = document.documentElement.lang === "pa", T = (en, hi, pa) => HI ? hi : PA && pa || en, C = JSON.parse(box.dataset.c), KEY = "smg_own", inr = n => "₹" + n.toLocaleString("en-IN");
  if (document.documentElement.classList.contains("ny")) C.p = C.s; // the New Year sale (_build/sale.py)
  const strip = box.querySelector(".hbk-c"), sale = document.getElementById("nySale"), show = (k, v) => document.querySelectorAll(".nyh").forEach(e => { e.style[k] = v; }), text = strip.querySelector("p"), btn = strip.querySelector("a"), price = [...box.querySelectorAll("[data-h] b")].map(b => b.textContent);
  const go = (a, words, to) => { a.textContent = words; a.href = a.getAttribute("href").replace(/[^/]*$/, to); }; // the Hindi page is one folder down: keep "../"
  const h2 = box.querySelector("h2"), first = [h2.innerHTML, text.innerHTML, btn.textContent];
  function draw({ has, wait }) {
    h2.innerHTML = first[0]; text.innerHTML = first[1]; go(btn, first[2], "combo.html");
    box.querySelectorAll("[data-h]").forEach((li, i) => { li.querySelector("b").textContent = has.includes(i + 1) ? T("Read", "पढ़ें", "ਪੜ੍ਹੋ") : price[i]; });
    box.querySelectorAll(".hbd").forEach(e => { e.style.display = has.length || wait ? "none" : ""; }); // the price for each book is for all 8
    const n = C.all.length - has.length, rest = C.all.reduce((a, p, i) => a + (has.includes(i + 1) ? 0 : p), 0); strip.style.display = ""; if (sale) { show("display", wait || rest <= C.p ? "none" : ""); if (has.length) sale.querySelector(".pt").innerHTML = `<b>${inr(C.p)}</b>`; }
    if (!n) { h2.textContent = T("Your Trading Books", "आपकी ट्रेडिंग की किताबें", "ਤੁਹਾਡੀਆਂ Trading ਦੀਆਂ ਕਿਤਾਬਾਂ"); text.textContent = T("You have all 8 books.", "आपके पास सभी 8 किताबें हैं।", "ਤੁਹਾਡੇ ਕੋਲ ਸਾਰੀਆਂ 8 ਕਿਤਾਬਾਂ ਹਨ।"); go(btn, T("Open My Books", "मेरी किताबें खोलें", "ਮੇਰੀਆਂ ਕਿਤਾਬਾਂ ਖੋਲ੍ਹੋ"), "books.html"); }
    else if (wait) { text.textContent = T("We are checking your payment for the combo.", "हम आपके कॉम्बो की पेमेंट चेक कर रहे हैं।", "ਅਸੀਂ ਤੁਹਾਡੀ combo ਦੀ payment check ਕਰ ਰਹੇ ਹਾਂ।"); go(btn, T("View", "देखें", "ਦੇਖੋ"), "combo.html"); }
    else if (rest <= C.p) strip.style.display = "none";
    else if (has.length) text.innerHTML = T(`All 8 books together: <b>${inr(C.p)}</b>. The other ${n} cost ${inr(rest)} one by one.`, `सभी 8 किताबें एक साथ: <b>${inr(C.p)}</b>। बाकी ${n} अलग-अलग ${inr(rest)} की हैं।`, `ਸਾਰੀਆਂ 8 ਕਿਤਾਬਾਂ ਇਕੱਠੀਆਂ: <b>${inr(C.p)}</b>। ਬਾਕੀ ${n} ਵੱਖ-ਵੱਖ ${inr(rest)} ਦੀਆਂ ਹਨ।`);
  }
  // The last answer is kept in the browser, so the prices do not show first on every visit
  let was = ""; try { const k = JSON.parse(localStorage.getItem(KEY)); if (k?.u === me && Array.isArray(k.has)) { draw(k); was = JSON.stringify(k); } } catch {}
  if (!was) { strip.style.visibility = "hidden"; show("visibility", "hidden"); }
  const o = await S.call("me"); strip.style.visibility = ""; show("visibility", ""); if (!o.ok) return;
  const u = o.user, now = { u: me, has: C.all.map((_, i) => i + 1).filter(k => (k === 1 ? u.book : u.books?.[k])?.on), wait: u.combo?.st === "wait" };
  if (JSON.stringify(now) === was) return;
  draw(now); put(now);
  function put(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch {} }
})();
