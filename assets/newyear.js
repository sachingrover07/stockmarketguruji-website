// Happy New Year greeting: gold balloon numbers and confetti over the page for a few seconds.
// Loaded by site.js from 1 to 5 January (India time), once per visitor. To see it any day: add ?newyear=2027 to the address.
(() => {
  const Y = String(window.SMGNY || 2027), L = document.documentElement.lang;
  const MSG = L === "hi" ? ["नया साल मुबारक", "खूब सीखो, रिस्क संभालकर चलो।", "बंद करें"] : L === "pa" ? ["ਨਵਾਂ ਸਾਲ ਮੁਬਾਰਕ", "ਖੂਬ ਸਿੱਖੋ, ਰਿਸਕ ਸੰਭਾਲ ਕੇ ਚੱਲੋ।", "ਬੰਦ ਕਰੋ"] : ["Happy New Year", "Learn well, and keep your risk small.", "Close"];
  const D = ["M30 14a17 20 0 0 1 17 20v32a17 20 0 0 1-34 0v-32a17 20 0 0 1 17-20z", "M17 30L33 15v71", "M13 33a17 18 0 1 1 31 11L14 86h34", "M14 15h31L28 42a19 22 0 1 1-15 36", "M39 86V15L12 64h37", "M45 15H19l-3 31a19 20 0 1 1-3 32", "M40 14C20 30 13 48 13 66a17 19 0 1 0 17-19c-9 0-15 6-17 14", "M13 15h34L25 86", "M30 14a14 15 0 1 0 .1 0zM30 48a18 19 0 1 0 .1 0z", "M20 86c20-16 27-34 27-52a17 19 0 1 0-17 19c9 0 15-6 17-14"];
  const st = document.createElement("style");
  st.textContent = `.hny{position:fixed;inset:0;z-index:9000;display:grid;place-content:center;justify-items:center;text-align:center;color:#fff;cursor:pointer;background:radial-gradient(ellipse 75% 45% at 50% 50%,#3b2a10f2,#0a1430f2 70%,#050b1cf5);animation:hnyA .35s;transition:opacity .5s;font-family:inherit}
.hny.out{opacity:0;pointer-events:none}.hny canvas{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.hny-n{display:flex;gap:min(1vw,10px);position:relative}.hny-n svg{width:min(23vw,190px);height:auto;overflow:visible;animation:hnyU 1s var(--d) cubic-bezier(.2,1.25,.4,1) both}.hny-n g.w{transform-origin:30px 50px;animation:hnyW 3s var(--d) infinite ease-in-out alternate}
.hny b{position:relative;font-size:clamp(30px,7vw,58px);line-height:1.2;letter-spacing:-.5px;font-weight:800;margin-top:min(9vw,64px);animation:hnyA .6s .7s both}.hny p{position:relative;margin:8px 18px 0;font-size:clamp(17px,2.4vw,21px);color:#f3e6c4;animation:hnyA .6s 1s both}
.hny button{position:absolute;top:12px;right:12px;width:48px;height:48px;border:0;border-radius:50%;background:#ffffff1f;color:#fff;font-size:26px;line-height:1;cursor:pointer;z-index:1}
@keyframes hnyA{from{opacity:0}}@keyframes hnyU{from{transform:translateY(90vh) rotate(8deg)}}@keyframes hnyW{from{transform:rotate(-3deg) translateY(-3px)}to{transform:rotate(3deg) translateY(4px)}}`;
  const box = document.createElement("div");
  box.className = "hny"; box.setAttribute("role", "status");
  const digit = (n, i) => `<svg viewBox="0 0 60 118" style="--d:${i * .13}s" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="w"><path d="M30 92c-5 10 5 14 0 26" stroke="#e8c77a" stroke-width="1" opacity=".7"/><path d="${D[n]}" stroke="#7a4505" stroke-width="25"/><path d="${D[n]}" stroke="url(#hnyG)" stroke-width="22.5"/><path d="${D[n]}" stroke="#ffe27a" stroke-width="11" filter="url(#hnyB)"/><path d="${D[n]}" stroke="#fffbe6" stroke-width="3" transform="translate(-4.5 -5)" filter="url(#hnyC)" opacity=".95"/></g></svg>`;
  box.innerHTML = `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="hnyG" x1="0" y1="0" x2="46" y2="100" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffd24a"/><stop offset=".45" stop-color="#f0a818"/><stop offset=".75" stop-color="#c97a08"/><stop offset="1" stop-color="#f2b52c"/></linearGradient><filter id="hnyB" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.6"/></filter><filter id="hnyC" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=".7"/></filter></defs></svg><canvas aria-hidden="true"></canvas><button type="button" aria-label="${MSG[2]}">×</button><div class="hny-n" role="img" aria-label="${Y}">${[...Y].map(digit).join("")}</div><b>${MSG[0]}</b><p>${MSG[1]}</p>`;
  document.head.append(st); document.body.append(box);

  // confetti: two bursts from the sides, then a light fall
  const c = box.querySelector("canvas"), x = c.getContext("2d"), K = ["#f5c451", "#4ade80", "#22b8ff", "#e01fb0", "#ff8a2b", "#6d3bff"], R = Math.random, k = Math.min(devicePixelRatio || 1, 2);
  let W, H, P = [], on = 1, last = performance.now(), fall = 0;
  const size = () => { W = innerWidth; H = innerHeight; c.width = W * k; c.height = H * k; x.setTransform(k, 0, 0, k, 0, 0); };
  const add = (X, Y0, vx, vy) => P.push({ X, Y: Y0, vx, vy, r: 5 + R() * 6, a: R() * 6.3, s: (R() - .5) * 9, f: R() * 6.3, c: K[R() * 6 | 0], t: R() * 3 | 0 });
  const burst = () => { const n = W < 700 ? 45 : 80; for (let i = 0; i < n; i++) { const l = i % 2, v = (.55 + R() * .75) * Math.max(H, 600); add(l ? -10 : W + 10, H * .62, (l ? 1 : -1) * W * (.15 + R() * .75), -v); } };
  function draw(now) {
    if (!on) return; requestAnimationFrame(draw);
    const d = Math.min(.04, (now - last) / 1000); last = now; fall += d;
    if (fall > .09) { fall = 0; if (P.length < 190) add(R() * W, -12, (R() - .5) * 60, 60 + R() * 90); }
    x.clearRect(0, 0, W, H); P = P.filter(p => p.Y < H + 20);
    for (const p of P) {
      p.vx *= 1 - 1.3 * d; p.vy += (p.vy < 0 ? 900 : 260) * d; if (p.vy > 190) p.vy = 190; p.X += p.vx * d; p.Y += p.vy * d; p.a += p.s * d; p.f += 7 * d;
      x.save(); x.translate(p.X, p.Y); x.rotate(p.a); x.scale(1, .35 + .65 * Math.abs(Math.cos(p.f))); x.fillStyle = p.c; x.beginPath();
      if (p.t === 0) x.ellipse(0, 0, p.r, p.r * .7, 0, 0, 7); else if (p.t === 1) x.rect(-p.r, -p.r * .35, p.r * 2, p.r * .7); else for (let i = 0; i < 10; i++) { const q = i * .6283, z = i % 2 ? p.r * .5 : p.r * 1.2; x.lineTo(Math.sin(q) * z, -Math.cos(q) * z); }
      x.fill(); x.restore();
    }
  }
  const esc = e => { if (e.key === "Escape") close(); };
  function close() { box.classList.add("out"); removeEventListener("keydown", esc); setTimeout(() => { on = 0; removeEventListener("resize", size); box.remove(); st.remove(); }, 520); }
  size(); addEventListener("resize", size); addEventListener("keydown", esc); box.addEventListener("click", close);
  burst(); setTimeout(() => on && burst(), 1300); requestAnimationFrame(draw); setTimeout(close, 6000);
})();
