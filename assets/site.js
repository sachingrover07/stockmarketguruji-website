// Stock Market Guru Ji: shared site script (menu, data, motion)
const EMAIL = "infocmstech24@gmail.com";
const mail = (subject, body) => "mailto:" + EMAIL + "?subject=" + encodeURIComponent(subject) + (body ? "&body=" + encodeURIComponent(body) : "");

// Social links: [type, label, handle, url]
const SOCIAL = [
  ["yt", "YouTube · Hindi", "@stockmarketguruji07", "https://www.youtube.com/@stockmarketguruji07"],
  ["ig", "Instagram · Hindi", "@stockmarketguruji", "https://www.instagram.com/stockmarketguruji/"],
  ["yt", "YouTube · Punjabi", "@sptraderpunjabi", "https://www.youtube.com/@sptraderpunjabi"],
  ["ig", "Instagram · Punjabi", "@sptraderpunjabi", "https://www.instagram.com/sptraderpunjabi/"]
];
const ICON = {
  yt: '<path d="M9.5 8.5v7l6-3.5z"/>',
  ig: '<path d="M12 8.2a3.8 3.8 0 100 7.6 3.8 3.8 0 000-7.6zm0 6.2a2.4 2.4 0 110-4.8 2.4 2.4 0 010 4.8zM16.1 7a.9.9 0 100 1.8.9.9 0 000-1.8zM12 4c-2.2 0-2.5 0-3.3.1C6 4.2 4.2 6 4.1 8.7 4 9.5 4 9.8 4 12s0 2.5.1 3.3c.1 2.7 1.9 4.5 4.6 4.6.8.1 1.1.1 3.3.1s2.5 0 3.3-.1c2.7-.1 4.5-1.9 4.6-4.6.1-.8.1-1.1.1-3.3s0-2.5-.1-3.3C19.8 6 18 4.2 15.3 4.1 14.5 4 14.2 4 12 4zm0 1.4c2.1 0 2.4 0 3.2.1 2 .1 3.2 1.3 3.3 3.3.1.8.1 1.1.1 3.2s0 2.4-.1 3.2c-.1 2-1.3 3.2-3.3 3.3-.8.1-1.1.1-3.2.1s-2.4 0-3.2-.1c-2-.1-3.2-1.3-3.3-3.3-.1-.8-.1-1.1-.1-3.2s0-2.4.1-3.2c.1-2 1.3-3.2 3.3-3.3.8-.1 1.1-.1 3.2-.1z"/>'
};

// Courses. status: "soon" = launching next, "plan" = being prepared.
// price/old: leave empty until the price is decided.
const COURSES = [
  { id: "options", tag: "OPTIONS", sub: "FOUNDATIONS", c1: "#0b2545", c2: "#1d4ed8",
    title: "Options Trading Foundations", status: "soon", price: "₹499",
    desc: "Calls, puts, strike prices, the option chain, open interest and how to build a rule-based plan.",
    learn: ["Call and put options in depth", "Option Greeks made simple", "Option chain and open interest", "Risk management and your trading plan"],
    meta: ["8 modules", "Hindi"], link: "https://course.stockmarketguruji.co.in/" },
  { id: "beginner", tag: "BEGINNER", sub: "STOCK MARKET BASICS", c1: "#14532d", c2: "#16a34a",
    title: "Stock Market for Beginners", status: "plan",
    desc: "How the market works, order types, reading candlesticks, support and resistance.",
    learn: ["How NSE, BSE, brokers and demat accounts work", "Market, limit and stop-loss orders", "Reading candlestick charts", "Support and resistance"],
    meta: ["Beginner", "Hindi"] },
  { id: "technical", tag: "TECHNICAL", sub: "ANALYSIS", c1: "#312e81", c2: "#6366f1",
    title: "Technical Analysis", status: "plan",
    desc: "Chart reading, price action, trends and market structure, step by step.",
    learn: ["Trends and market structure", "Price action and chart patterns", "Volume and key indicators", "Planning entries, exits and stops"],
    meta: ["Intermediate", "Hindi"] },
  { id: "risk", tag: "RISK", sub: "& PSYCHOLOGY", c1: "#7c2d12", c2: "#ea580c",
    title: "Risk Management & Trading Psychology", status: "plan",
    desc: "Position sizing, stop losses, protecting your capital and controlling emotions.",
    learn: ["Position sizing and the 1% rule", "Stop losses and risk : reward", "Handling losses, fear and greed", "Keeping a trading journal"],
    meta: ["All levels", "Hindi"] }
];
const CANDLES = '<svg class="bgc" viewBox="0 0 120 90" aria-hidden="true"><g fill="#fff"><rect x="6" y="52" width="12" height="26" rx="2"/><rect x="28" y="40" width="12" height="30" rx="2"/><rect x="50" y="46" width="12" height="18" rx="2"/><rect x="72" y="24" width="12" height="32" rx="2"/><rect x="94" y="8" width="12" height="30" rx="2"/></g><g stroke="#fff" stroke-width="2"><path d="M12 44v42M34 32v44M56 40v30M78 16v46M100 2v42"/></g></svg>';

function courseCard(c, full) {
  const chip = c.status === "soon" ? '<span class="chip soon">Launching first · waitlist open</span>' : '<span class="chip plan">Planned · date not set</span>';
  const price = c.price ? `<span class="pr">${c.price}</span><span class="chip">Planned launch price</span>` : '<span class="chip">Price to be announced</span>';
  const wl = `<a class="btn ${c.link ? "ghost" : "primary"} sm" href="courses.html?c=${c.id}#waitlist" data-wl="${c.id}">Join waitlist</a>`;
  const btn = c.link ? `<a class="btn primary sm" href="${c.link}">View course</a>${full ? wl : ""}` : wl;
  return `<article class="cc" id="c-${c.id}">
    <div class="th" style="background:linear-gradient(140deg,${c.c1},${c.c2})">${CANDLES}<b>${c.tag}</b><small>${c.sub}</small></div>
    <div class="bd"><h3>${c.title}</h3><p>${c.desc}</p>
      ${full ? `<ul>${c.learn.map(x => `<li>${x}</li>`).join("")}</ul>` : ""}
      <div class="meta">${chip}${c.meta.map(m => `<span class="chip">${m}</span>`).join("")}</div>
      <div class="row">${full ? price : ""}${btn}</div></div></article>`;
}

document.querySelectorAll("[data-courses]").forEach(el => {
  const full = el.dataset.courses === "full";
  el.innerHTML = COURSES.map(c => courseCard(c, full)).join("");
});
// Waitlist form (courses page): pick the course from ?c=… or from the button tapped on this page
const wlForm = document.getElementById("wlForm");
if (wlForm) {
  const sel = wlForm.querySelector("select[name=course]");
  sel.innerHTML = COURSES.map(c => `<option value="${c.title}">${c.title}</option>`).join("") + '<option value="Any course">Any course</option>';
  const pick = id => { const c = COURSES.find(x => x.id === id); if (c) sel.value = c.title; };
  pick(new URLSearchParams(location.search).get("c"));
  document.addEventListener("click", e => {
    const a = e.target.closest("a[data-wl]"); if (!a) return;
    e.preventDefault(); pick(a.dataset.wl);
    document.getElementById("waitlist").scrollIntoView({ behavior: "smooth" }); wlForm.querySelector("input[name=name]").focus({ preventScroll: true });
  });
}
document.querySelectorAll("[data-social]").forEach(el => {
  el.innerHTML = SOCIAL.map(([t, l, h, u]) =>
    `<a href="${u}" target="_blank" rel="noopener"><span class="l ${t}"><svg viewBox="0 0 24 24">${ICON[t]}</svg></span><div><b>${l}</b><small>${h}</small></div></a>`).join("");
});

// Contact form: opens the visitor's email app with the message filled in
// Forms marked data-inbox (contact form, journal access request) go to the owner's Telegram through a
// small Cloudflare Worker (the bot token stays there, never in this public file). If that fails, the
// visitor's email app opens instead so no message is lost.
const INBOX = "https://smg-inbox.stockmarketguruji.workers.dev";
const asText = (form, f) => {
  const extra = [...f.entries()].filter(([k, v]) => v && !["name", "email", "phone", "topic", "message", "website"].includes(k));
  return [...extra.map(([k, v]) => (k === "utr" ? "UTR" : k[0].toUpperCase() + k.slice(1)) + ": " + v), f.get("message") || ""].filter(Boolean).join("\n");
};
document.querySelectorAll("form[data-inbox]").forEach(form => {
  const note = document.getElementById("cfNote");
  if (note && form.contains(note)) note.textContent = "Your message comes straight to our team. We usually reply within 48 hours.";
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const f = new FormData(form), st = form.querySelector(".cf-status"), btn = form.querySelector("button[type=submit]");
    const topic = form.dataset.topic || f.get("topic") || "Website enquiry", message = asText(form, f);
    const say = (t, ok) => { st.textContent = t; st.className = "cf-status " + (ok ? "ok" : "bad"); };
    const fallback = () => location.href = mail(topic + ": " + (f.get("name") || ""),
      message + "\n\nName: " + f.get("name") + (f.get("email") ? "\nEmail: " + f.get("email") : "") + (f.get("phone") ? "\nPhone: " + f.get("phone") : ""));
    if (!f.get("email") && !f.get("phone")) return say("Please add your email or phone so we can reply.", false);
    // Access requests: WhatsApp number is needed; add a tap-to-chat link for the owner.
    let wa = "";
    if ("wa" in form.dataset) {
      let d = String(f.get("phone") || "").replace(/\D/g, "");
      if (d.length === 11 && d[0] === "0") d = d.slice(1);
      if (d.length === 10) d = "91" + d;
      if (d.length < 11 || d.length > 15) return say("Please enter a valid WhatsApp number, for example 98765 43210.", false);
      wa = "WhatsApp chat: https://wa.me/" + d;
    }
    btn.disabled = true; say("Sending…", true);
    try {
      const res = await fetch(INBOX, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: f.get("name"), email: f.get("email"), phone: f.get("phone"), website: f.get("website"),
          topic, message: [message, wa].filter(Boolean).join("\n") || "(no message)", page: location.pathname }) });
      const out = await res.json().catch(() => ({}));
      if (res.ok && out.ok) { const keep = form.querySelector("select[name=course]")?.value; form.reset(); if (keep) form.querySelector("select[name=course]").value = keep;
        say(form.dataset.ok || (form.dataset.topic ? "✓ Request sent. We will check your payment and send your code on WhatsApp soon." : "✓ Message sent. We will reply soon."), true); }
      else if (out.error === "slow") say("You have sent several messages. Please try again in an hour.", false);
      else if (out.error === "email") say("Please check your email address.", false);
      else throw new Error(out.error || res.status);
    } catch {
      say("Could not send right now. Opening your email app instead…", false);
      setTimeout(fallback, 1200);
    } finally { btn.disabled = false; }
  });
});

// Menu, footer year
const yr = document.getElementById("yr"); if (yr) yr.textContent = new Date().getFullYear();
// Language choice (EN | हिंदी). Only a visitor who picked Hindi is moved; search engines see each page as it is.
document.addEventListener("click", e => { const a = e.target.closest && e.target.closest(".langbtn"); if (a) try { localStorage.setItem("smg_lang", a.dataset.lang); } catch (_) {} });
(() => { const h = document.documentElement, alt = h.dataset.alt; let pref = null; try { pref = localStorage.getItem("smg_lang"); } catch (_) {}
  if (alt && h.lang === "en" && pref === "hi") location.replace(alt + location.search + location.hash); })();
const links = document.getElementById("links");
document.getElementById("menuBtn").onclick = () => links.classList.toggle("open");
links.addEventListener("click", e => { if (e.target.tagName === "A") links.classList.remove("open"); });

// Motion: reveal on scroll, chart draw, count-up
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll(".draw").forEach(p => { try { p.style.setProperty("--len", Math.ceil(p.getTotalLength())); } catch {} });
  const sel = ".sh, .card, .cc, .syl, .course > div:first-child, .steps > div, .soc a, .about > *, .faq details, .cta, .risk, .lesson, .rules > div, .tgroup > h2, .two > *";
  const els = [...document.querySelectorAll(sel)];
  if (reduce || !("IntersectionObserver" in window)) return;
  els.forEach(el => { el.classList.add("rv"); const sib = [...el.parentElement.children].filter(x => x.matches(sel)); el.style.transitionDelay = (Math.min(sib.indexOf(el), 5) * 80) + "ms"; });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); setTimeout(() => e.target.style.transitionDelay = "", 1500); } }), { threshold: .1, rootMargin: "0px 0px -30px 0px" });
  els.forEach(el => io.observe(el));
  document.querySelectorAll("[data-count]").forEach(el => {
    const end = parseFloat(el.dataset.count), pre = el.dataset.pre || "", suf = el.dataset.suf || "", dec = (el.dataset.count.split(".")[1] || "").length;
    const t0 = performance.now() + 700, dur = 1600;
    const step = t => { const k = Math.min(1, Math.max(0, (t - t0) / dur)), v = end * (1 - Math.pow(1 - k, 3)); el.textContent = pre + v.toFixed(dec) + suf; if (k < 1) requestAnimationFrame(step); };
    el.textContent = pre + (0).toFixed(dec) + suf; requestAnimationFrame(step);
  });
  // ---------- Home: live SIP / lump sum / step-up SIP calculator ----------
  document.querySelectorAll("[data-sipcalc]").forEach(root => {
    const J = "https://journal.stockmarketguruji.co.in/";
    const HI = document.documentElement.lang === "hi";
    const MODES = {
      sip:  { amt: [HI ? "हर महीने निवेश" : "Monthly investment", 500, 100000, 500, 5000], link: "#sip" },
      lump: { amt: [HI ? "एक बार में निवेश" : "One-time investment", 5000, 5000000, 5000, 100000], link: "#lump" },
      step: { amt: [HI ? "पहले साल की मासिक SIP" : "Monthly SIP in year 1", 500, 100000, 500, 5000], link: "#step" }
    };
    const q = s => root.querySelector(s), F = k => q(`[data-f="${k}"]`);
    const inr = n => "₹" + Math.round(n).toLocaleString("en-IN");
    const short = n => n >= 1e7 ? "₹" + (n / 1e7).toFixed(2) + " Cr" : n >= 1e5 ? "₹" + (n / 1e5).toFixed(2) + " L" : inr(n);
    let mode = "sip", shown = 0, anim = 0;
    const val = k => { const f = F(k), r = f.querySelector("input[type=range]"); let v = parseFloat(f.querySelector(".cx-box input").value.replace(/[^0-9.]/g, "")); if (isNaN(v)) v = +r.min; return Math.min(+r.max, Math.max(+r.min, v)); };
    const paint = r => r.style.setProperty("--p", ((r.value - r.min) / (r.max - r.min) * 100) + "%");
    const setF = (k, v) => { const f = F(k), r = f.querySelector("input[type=range]"); r.value = v; f.querySelector(".cx-box input").value = (+v).toLocaleString("en-IN"); paint(r); };
    const grow = (lump, sip, step, rate, yrs) => {
      const m = Math.pow(1 + rate / 100, 1 / 12) - 1, ys = []; let v = lump, inv = lump;
      for (let i = 0; i < yrs * 12; i++) { if (i && i % 12 === 0) sip *= 1 + step / 100; v += sip; inv += sip; v *= 1 + m; if ((i + 1) % 12 === 0) ys.push({ inv, v }); }
      return { v, inv, ys, sip };
    };
    // Big number: first view and hidden tab / reduced motion show the final value at once.
    // Only a change the visitor makes gets a short count, and it always ends on the exact value.
    let ready = false;
    const tween = to => {
      cancelAnimationFrame(anim); clearTimeout(tween.t);
      const big = q(".cx-total b");
      if (!ready || document.hidden || matchMedia("(prefers-reduced-motion: reduce)").matches) { shown = to; big.textContent = inr(to); return; }
      const from = shown, t0 = performance.now();
      const tick = t => { const k = Math.min(1, (t - t0) / 450); shown = from + (to - from) * (1 - Math.pow(1 - k, 3)); q(".cx-total b").textContent = inr(shown); if (k < 1) anim = requestAnimationFrame(tick); };
      anim = requestAnimationFrame(tick);
      clearTimeout(tween.t); tween.t = setTimeout(() => { cancelAnimationFrame(anim); shown = to; q(".cx-total b").textContent = inr(to); }, 500);
    };
    function calc() {
      const M = MODES[mode], amt = val("amt"), rate = val("rate"), yrs = Math.round(val("yrs")), step = mode === "step" ? val("step") : 0;
      const r = mode === "lump" ? grow(amt, 0, 0, rate, yrs) : grow(0, amt, step, rate, yrs), gain = r.v - r.inv;
      tween(r.v);
      q(".cx-total em").textContent = HI ? `आपके निवेश का ${(r.v / r.inv).toFixed(2)}×` : `${(r.v / r.inv).toFixed(2)}× of what you invest`;
      q("[data-o=inv]").textContent = short(r.inv); q("[data-o=gain]").textContent = short(gain); q("[data-o=tot]").textContent = short(r.v);
      const C = 2 * Math.PI * 50, share = Math.max(0, Math.min(1, gain / r.v));
      q(".cx-donut .b").style.strokeDasharray = `${share * C} ${C}`;
      let extra = "";
      if (mode === "step") { const flat = grow(0, amt, 0, rate, yrs); extra = HI ? `साल ${yrs} तक SIP बढ़कर ${inr(r.sip)} महीना हो जाती है। Step-up सामान्य SIP से <b>${short(r.v - flat.v)}</b> ज़्यादा जोड़ता है।` : `SIP grows to ${inr(r.sip)} a month by year ${yrs}. Step-up adds <b>${short(r.v - flat.v)}</b> over a plain SIP.`; }
      else if (mode === "lump" && rate > 0) { const dbl = (Math.log(2) / Math.log(1 + rate / 100)).toFixed(1); extra = HI ? `${rate}% सालाना पर पैसा लगभग <b>${dbl} साल</b> में दोगुना होता है।` : `At ${rate}% a year, money doubles in about <b>${dbl} years</b>.`; }
      else if (mode === "sip") extra = HI ? `${inr(amt)} महीना, ${yrs} साल तक = कुल ${short(r.inv)} का निवेश।` : `${inr(amt)} a month for ${yrs} years = ${short(r.inv)} invested in total.`;
      q(".cx-extra").innerHTML = extra;
      // yearly bars: invested (blue) + growth (green)
      const svg = q(".cx-bars"), W = 300, H = 120, n = r.ys.length, gap = n > 25 ? 1 : 3, bw = (W - gap * (n - 1)) / n, max = Math.max(...r.ys.map(y => y.v));
      svg.innerHTML = r.ys.map((y, i) => { const x = i * (bw + gap), hv = y.v / max * (H - 4), hi = Math.min(hv, y.inv / max * (H - 4));
        return `<rect x="${x}" y="${H - hv}" width="${bw}" height="${hv - hi}" rx="1.5" fill="#22c55e"/><rect x="${x}" y="${H - hi}" width="${bw}" height="${hi}" rx="1.5" fill="#1d4ed8"><title>${HI ? "साल" : "Year"} ${i + 1}: ${inr(y.v)}</title></rect>`; }).join("");
      q(".cx-cap span:last-child").textContent = `${HI ? "साल" : "Year"} ${yrs}`;
      q(".cx-open").href = J + M.link;
    }
    function setMode(m) {
      mode = m; const a = MODES[m].amt, f = F("amt"), r = f.querySelector("input[type=range]");
      root.querySelectorAll(".cx-tabs button").forEach(b => { b.classList.toggle("on", b.dataset.m === m); b.setAttribute("aria-selected", b.dataset.m === m); });
      f.querySelector("label").textContent = a[0]; r.min = a[1]; r.max = a[2]; r.step = a[3]; setF("amt", a[4]);
      F("step").hidden = m !== "step"; calc();
    }
    root.querySelectorAll(".cx-f").forEach(f => {
      const r = f.querySelector("input[type=range]"), box = f.querySelector(".cx-box input");
      r.addEventListener("input", () => { box.value = (+r.value).toLocaleString("en-IN"); paint(r); calc(); });
      box.addEventListener("input", () => { const v = parseFloat(box.value.replace(/[^0-9.]/g, "")); if (!isNaN(v)) { r.value = v; paint(r); calc(); } });
      box.addEventListener("blur", () => setF(f.dataset.f, val(f.dataset.f)));
      paint(r);
    });
    q(".cx-tabs").addEventListener("click", e => { const b = e.target.closest("button"); if (b) setMode(b.dataset.m); });
    setMode("sip"); ready = true;
  });

})();
