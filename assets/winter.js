// The sale while it is on (_build/sale.py): a box with the offer, once a day, and snow and the countdown on pack.html. Loaded by site.js.
// The box comes on the home page, books, journal and tools only, after 6 seconds. Not for members who would save nothing. To see it at once: add ?sale=1.
// A phone gets a low card at the bottom, not a full screen: Google marks down pages that a box covers on a phone.
(() => {
  const END = window.SMGSALE, L = document.documentElement.lang, T = (en, hi, pa) => L === "hi" ? hi : L === "pa" ? pa : en, calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const root = document.querySelector('script[src*="assets/winter.js"]').src.replace(/assets\/winter\.js.*/, "");
  function count(el) {
    const s = Math.floor((END - Date.now()) / 1e3); if (s < 0) return location.reload();
    const v = { d: Math.floor(s / 86400), h: Math.floor(s / 3600) % 24, m: Math.floor(s / 60) % 60, s: s % 60 };
    el.querySelectorAll("[data-t]").forEach(b => { b.textContent = String(v[b.dataset.t]).padStart(2, "0"); }); if (el.isConnected) setTimeout(count, 1000, el);
  }
  function snow(c) {
    if (calm) return; const x = c.getContext("2d"); let P = [], last = 0;
    const size = () => { c.width = c.clientWidth; c.height = c.clientHeight; P = Array.from({ length: Math.min(70, c.width / 16) }, () => [Math.random() * c.width, Math.random() * c.height, 1 + Math.random() * 2.6, Math.random() * 6]); };
    size(); addEventListener("resize", size);
    (function draw(t) {
      if (!c.isConnected) return removeEventListener("resize", size); requestAnimationFrame(draw); if (t - last < 33) return; last = t;
      if (c.getBoundingClientRect().bottom < 0) return; x.clearRect(0, 0, c.width, c.height); x.fillStyle = "#fff";
      for (const p of P) { p[1] += p[2] * .45; p[0] += Math.sin(t / 1400 + p[3]) * .4; if (p[1] > c.height + 4) { p[1] = -4; p[0] = Math.random() * c.width; } x.globalAlpha = .35 + p[2] / 6; x.beginPath(); x.arc(p[0], p[1], p[2], 0, 7); x.fill(); }
    })(0);
  }
  const page = document.querySelector("[data-end]"); if (page) { count(page); snow(document.querySelector(".wsn")); return; }

  const ask = /[?&]sale=1/.test(location.search), day = new Date(Date.now() + 198e5).toISOString().slice(0, 10), KEY = "smg_ws";
  if (!/\/((hi|pa)\/)?((index|books|journal|tools)\.html)?$/.test(location.pathname)) return;
  try { if (!ask && localStorage.getItem(KEY) === day) return; } catch { return; }
  setTimeout(async () => {
    const S = window.SMG || {}; if (S.ending && !ask) return; // the journal ends this week: account.js reminds to renew, one box is enough
    if (S.uid?.()) { // a member: only if the pack saves them money and no payment is being checked
      const o = await S.call("me"); if (!o.ok) return; const u = o.user, P = [99, 149, 149, 199, 149, 149, 99, 199], rest = P.reduce((a, p, i) => a + ((i ? u.books?.[i + 1] : u.book)?.on ? 0 : p), 0);
      if (rest + 399 <= 699 || u.combo?.st === "wait") return;
    }
    if (document.querySelector("dialog[open]") || /INPUT|SELECT|TEXTAREA/.test(document.activeElement?.tagName)) return; // someone is typing: leave them alone
    show();
  }, ask ? 300 : 6000);

  function show() {
    try { localStorage.setItem(KEY, day); } catch {}
    const css = document.createElement("style"); css.textContent = `
.wd{position:fixed;inset:0;width:100%;height:100%;max-width:none;max-height:none;margin:0;padding:0;border:0;background:transparent;overflow:auto;color:#fff;font-family:inherit}.wd::backdrop{background:rgba(5,12,26,.74)}
.wd canvas{position:fixed;inset:0;width:100%;height:100%;pointer-events:none}.wd *{box-sizing:border-box}
.wd-o{min-height:100%;display:grid;place-items:center;padding:16px}.wd-b{position:relative;width:min(560px,100%);margin-top:130px;text-align:center}
.wd-b>img{position:absolute;height:auto;max-width:none}.wd-m{width:138px;left:34px;top:-142px}.wd-t{width:118px;right:44px;top:-146px}.wd-g{width:128px;right:-34px;bottom:-16px;z-index:3}.wd-h{width:116px;left:-38px;bottom:-16px;z-index:3;transform:scaleX(-1)}
.wd-c{position:relative;z-index:2;padding:40px 26px 30px;border-radius:30px;background:radial-gradient(420px 260px at 50% 24%,#dc2b33,transparent 72%),linear-gradient(180deg,#a8141d,#7d0d15);border:4px solid #f5c451;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.wd-s{position:absolute;left:-10px;right:-10px;top:-20px;width:calc(100% + 20px);height:48px}
.wd h2{margin:6px 0 2px;font-size:36px;line-height:1.15;font-weight:800;letter-spacing:-.5px;color:#ffd968;font-family:inherit}.wd p{margin:0;font-size:19px;line-height:1.35;color:#fff}
.wd-f{display:flex;justify-content:center;height:112px;margin:16px 0 8px}.wd-f img{width:70px;height:auto;align-self:flex-start;margin:0 -8px;border-radius:3px 6px 6px 3px;box-shadow:0 6px 14px rgba(0,0,0,.5)}
.wd .wd-p{display:flex;justify-content:center;align-items:center;gap:12px;font-size:25px}.wd-p s{opacity:.85}.wd-p b{font-size:76px;line-height:1;letter-spacing:-3px;font-weight:800}.wd-p i{padding:5px 10px 4px;border-radius:8px;background:#fff;color:#a8141d;font-style:normal;font-size:18px;font-weight:800}
.wd-k{display:flex;justify-content:center;gap:7px;margin:12px 0 16px}.wd-k span{min-width:58px;padding:6px 4px 5px;border-radius:8px;background:#4d070c;font-size:12.500px;line-height:1.3;color:#ffdcd6}.wd-k b{display:block;font-size:23px;line-height:1.15;color:#fff;font-variant-numeric:tabular-nums}
.wd-a{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:8px 34px;border-radius:999px;background:linear-gradient(180deg,#ffe07a,#f0a91c);color:#3a2100;font-size:20px;font-weight:800;text-decoration:none;box-shadow:0 5px 0 #a86a04}.wd-a:hover{filter:brightness(1.06)}
.wd small{display:block;margin-top:14px;font-size:14px;color:#ffe3dc}.wd-x{position:absolute;z-index:4;right:10px;top:16px;width:44px;height:44px;border:0;border-radius:50%;background:#4d070c;color:#fff;font-size:26px;line-height:1;cursor:pointer}.wd h2:focus{outline:none}.wd a:focus-visible,.wd button:focus-visible{outline:3px solid #fff;outline-offset:3px}
@media (prefers-reduced-motion:no-preference){.wd-b{animation:wdi .5s cubic-bezier(.2,1.3,.4,1)}@keyframes wdi{from{opacity:0;transform:scale(.7)}}.wd-a{animation:wda 2.400s 1s infinite}@keyframes wda{0%,70%,100%{transform:none}80%{transform:scale(1.05)}}}
@media (min-width:641px) and (max-height:740px){.wd-b{zoom:.8}}
@media (max-width:640px){.wd{inset:auto 0 0;height:auto;max-height:82vh;overflow:visible}.wd::backdrop{background:rgba(5,12,26,.45)}.wd canvas{display:none}.wd-o{display:block;min-height:0;padding:0}.wd-b{margin:0;width:100%}.wd-c{padding:26px 16px calc(18px + env(safe-area-inset-bottom));border-radius:22px 22px 0 0;border-width:3px 0 0}.wd-s{left:0;right:0;width:100%;height:36px;top:-16px}
.wd-m{width:84px;left:14px;top:-92px}.wd-t{width:74px;right:22px;top:-96px}.wd-g,.wd-h{display:none}.wd h2{font-size:27px}.wd p{font-size:17px}.wd-f{height:76px;margin:10px 0 4px}.wd-f img{width:46px;margin:0 -5px}.wd-p b{font-size:54px}.wd .wd-p{font-size:20px}.wd-p i{font-size:15px}.wd-k{margin:8px 0 12px}.wd-k b{font-size:19px}.wd-a{display:flex;min-height:50px}.wd small{margin-top:10px}@keyframes wdi{from{transform:translateY(100%)}}.wd-b{animation-timing-function:ease-out}}`;
    const d = document.createElement("dialog"); d.className = "wd"; d.setAttribute("aria-labelledby", "wdH"); const im = (f, c) => `<img class="${c}" src="${root}img/sale/${f}.svg" alt="">`;
    const fan = [1, 2, 3, 4, 5, 6, 7, 8].map(k => `<img src="${root}img/books/s${k}.webp" alt="" style="transform:translateY(${((k - 4.5) ** 2 * 1.1).toFixed(1)}px) rotate(${(k - 4.5) * 4}deg)">`).join("");
    const box = [["d", T("days", "दिन", "ਦਿਨ")], ["h", T("hours", "घंटे", "ਘੰਟੇ")], ["m", T("min", "मिनट", "ਮਿੰਟ")], ["s", T("sec", "सेकंड", "ਸਕਿੰਟ")]].map(([k, t]) => `<span><b data-t="${k}">00</b>${t}</span>`).join("");
    d.innerHTML = `<canvas aria-hidden="true"></canvas><div class="wd-o"><div class="wd-b">${im("snowman", "wd-m")}${im("pine", "wd-t")}<div class="wd-c"><svg class="wd-s" viewBox="0 0 580 48" preserveAspectRatio="none" aria-hidden="true"><path d="M6 24C4 8 30 2 60 8 110-4 170 4 215 8c60-10 120-6 165 0 50-8 100-6 140 0 34-6 58 2 54 18-4 14-26 16-38 8-10 18-34 16-44 2-16 12-40 10-52-2-18 20-46 16-58 0-22 12-56 12-76 0-14 18-40 18-54 2-20 12-44 10-60-2-12 16-38 16-50 0-14 12-36 10-46-2-16 12-88 14-90-8z" fill="#fff"/></svg>
<button class="wd-x" type="button" aria-label="${T("Close", "बंद करें", "ਬੰਦ ਕਰੋ")}">×</button><h2 id="wdH" tabindex="-1" autofocus>${T("Winter Sale", "विंटर सेल", "Winter Sale")}</h2><p>${T("8 books + Trading Journal for 1 year", "8 किताबें + 1 साल का Trading Journal", "8 ਕਿਤਾਬਾਂ + 1 ਸਾਲ ਦਾ Trading Journal")}</p><div class="wd-f" aria-hidden="true">${fan}</div>
<p class="wd-p"><s>₹999</s><b>₹699</b><i>${T("30% off", "30% कम", "30% ਘੱਟ")}</i></p><div class="wd-k">${box}</div><a class="wd-a" href="${root}pack.html">${T("Get the pack", "पैक खरीदें", "Pack ਖਰੀਦੋ")} →</a><small>${T("Till 31 January. One payment, nothing renews by itself.", "31 जनवरी तक। एक बार पेमेंट, कुछ भी अपने आप रिन्यू नहीं होता।", "31 ਜਨਵਰੀ ਤੱਕ। ਇੱਕ ਵਾਰ payment, ਕੁਝ ਵੀ ਆਪਣੇ ਆਪ renew ਨਹੀਂ ਹੁੰਦਾ।")}</small></div>${im("gift", "wd-h")}${im("gift", "wd-g")}</div></div>`;
    document.head.append(css); document.body.append(d); d.addEventListener("close", () => { d.remove(); css.remove(); });
    d.addEventListener("click", e => { if (e.target === d || e.target.matches(".wd-x, .wd-o, .wd-b")) d.close(); });
    d.showModal(); count(d); if (innerWidth > 640) snow(d.querySelector("canvas"));
  }
})();
