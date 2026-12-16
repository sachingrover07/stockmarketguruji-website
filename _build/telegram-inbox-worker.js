// Stock Market Guru Ji: website inbox → Telegram.
// Runs on Cloudflare Workers (free). Paste this whole file into the Worker editor.
//
// Needs two secrets in Cloudflare (Worker → Settings → Variables and Secrets):
//   BOT_TOKEN  the token of the NEW inbox bot from @BotFather (never put it in the website)
//   CHAT_ID    your own Telegram user ID (from @userinfobot)
//
// The website sends a form here; this Worker checks it and forwards it to your Telegram.

const ALLOWED_ORIGINS = [
  "https://stockmarketguruji.co.in",
  "https://www.stockmarketguruji.co.in",
  "https://journal.stockmarketguruji.co.in",
  "https://course.stockmarketguruji.co.in",
];
const LIMITS = { name: 80, email: 120, phone: 20, topic: 60, message: 2000, page: 120 };
const PER_IP_PER_HOUR = 5;
const recent = new Map(); // ip -> [timestamps] (per Worker instance; a light brake on repeats)

const cors = origin => ({
  "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Vary": "Origin",
});
const reply = (origin, status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...cors(origin) } });
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const clean = (v, max) => String(v ?? "").replace(/\s+$/g, "").slice(0, max).trim();

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method === "GET") return new Response("Stock Market Guru Ji inbox is running.", { headers: { "Content-Type": "text/plain" } });
    if (request.method !== "POST") return reply(origin, 405, { ok: false, error: "method" });
    if (!ALLOWED_ORIGINS.includes(origin)) return reply(origin, 403, { ok: false, error: "origin" });
    if (!env.BOT_TOKEN || !env.CHAT_ID) return reply(origin, 500, { ok: false, error: "setup" });

    let data;
    try { data = await request.json(); } catch { return reply(origin, 400, { ok: false, error: "format" }); }

    // Honeypot: a hidden field people never fill. Bots do. Pretend success.
    if (data.website) return reply(origin, 200, { ok: true });

    const f = {};
    for (const k in LIMITS) f[k] = clean(data[k], LIMITS[k]);
    if (!f.name || !f.message || f.message.length < 3) return reply(origin, 400, { ok: false, error: "missing" });
    if (!f.email && !f.phone) return reply(origin, 400, { ok: false, error: "contact" });
    if (f.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) return reply(origin, 400, { ok: false, error: "email" });
    if ((f.message.match(/https?:\/\//g) || []).length > 3) return reply(origin, 400, { ok: false, error: "links" });

    // Light rate limit per visitor.
    const ip = request.headers.get("CF-Connecting-IP") || "?", now = Date.now();
    const list = (recent.get(ip) || []).filter(t => now - t < 3600e3);
    if (list.length >= PER_IP_PER_HOUR) return reply(origin, 429, { ok: false, error: "slow" });
    list.push(now); recent.set(ip, list);
    if (recent.size > 5000) recent.clear();

    const when = new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata", dateStyle: "medium", timeStyle: "short" });
    const text =
      `📩 <b>New message from the website</b>\n` +
      `<b>Topic:</b> ${esc(f.topic || "General")}\n` +
      `<b>Name:</b> ${esc(f.name)}\n` +
      (f.email ? `<b>Email:</b> ${esc(f.email)}\n` : "") +
      (f.phone ? `<b>Phone:</b> ${esc(f.phone)}\n` : "") +
      `\n${esc(f.message)}\n\n` +
      `<i>${esc(when)}${f.page ? " · " + esc(f.page) : ""}</i>`;

    const tg = await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/sendMessage`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ chat_id: env.CHAT_ID, text, parse_mode: "HTML", disable_web_page_preview: true }),
    });
    if (!tg.ok) return reply(origin, 502, { ok: false, error: "telegram" });
    return reply(origin, 200, { ok: true });
  },
};
