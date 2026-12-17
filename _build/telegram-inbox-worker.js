// Stock Market Guru Ji: website inbox + Trading Journal access codes.
// Runs on Cloudflare Workers (free). Paste this whole file into the Worker editor and Deploy.
//
// Needs, in the Worker's Settings:
//   Secret  BOT_TOKEN  token of the "SMG Inbox" bot from @BotFather (never put it in the website)
//   Secret  CHAT_ID    your own Telegram user ID (from @userinfobot)
//   Binding CODES      a KV namespace (Storage & databases → KV), bound with the name CODES
//
// What it does:
//   POST /         contact and access-request forms → message to your Telegram
//   POST /check    the journal app checks an access code (one code = one phone)
//   POST /tg       Telegram sends your bot commands here (/code, /renew, /off, /reset, /list, /add)
//   GET  /setup    connects the bot to this Worker (open it once after deploying)

const ALLOWED_ORIGINS = [
  "https://stockmarketguruji.co.in",
  "https://www.stockmarketguruji.co.in",
  "https://journal.stockmarketguruji.co.in",
  "https://course.stockmarketguruji.co.in",
  "http://localhost:8766",
  "http://localhost:8768",
];
const LIMITS = { name: 80, email: 120, phone: 20, topic: 60, message: 2000, page: 120 };
const FORMS_PER_IP_PER_HOUR = 5, CHECKS_PER_IP_PER_HOUR = 30;
const ABC = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
const LIFETIME = "2099-12-31";
const hits = new Map(); // "kind:ip" -> [timestamps] (per Worker instance; a light brake on repeats)

// ---------- helpers ----------
const cors = origin => ({
  "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Vary": "Origin",
});
const reply = (origin, status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json", ...cors(origin) } });
const esc = s => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const clean = (v, max) => String(v ?? "").slice(0, max).trim();
const norm = c => String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
const pretty = n => `${n.slice(0, 3)}-${n.slice(3, 7)}-${n.slice(7, 11)}`;
const todayIST = () => new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
const addDays = (ymd, n) => { const d = new Date(ymd + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const addMonths = (ymd, n) => { const d = new Date(ymd + "T00:00:00Z"); d.setUTCMonth(d.getUTCMonth() + n); d.setUTCDate(d.getUTCDate() - 1); return d.toISOString().slice(0, 10); };
const nice = ymd => ymd >= LIFETIME ? "lifetime" : new Date(ymd + "T00:00:00Z").toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
async function sha256(t) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join(""); }
function limited(kind, ip, max) {
  const k = kind + ":" + ip, now = Date.now(), list = (hits.get(k) || []).filter(t => now - t < 3600e3);
  if (list.length >= max) return true;
  list.push(now); hits.set(k, list); if (hits.size > 5000) hits.clear();
  return false;
}
async function tg(env, method, body) {
  return fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/${method}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
}
const send = (env, text) => tg(env, "sendMessage", { chat_id: env.CHAT_ID, text, parse_mode: "HTML", disable_web_page_preview: true });

// ---------- access codes (stored in KV as  c:<CODE>  →  {exp, dev, note, made}) ----------
const key = n => "c:" + n;
async function getCode(env, n) { const v = await env.CODES.get(key(n)); return v ? JSON.parse(v) : null; }
async function putCode(env, n, rec) {
  await env.CODES.put(key(n), JSON.stringify(rec), { metadata: { exp: rec.exp, note: rec.note || "", dev: !!rec.dev } });
}
async function newCode(env) {
  for (let i = 0; i < 10; i++) {
    const r = crypto.getRandomValues(new Uint32Array(8));
    const n = "SMG" + [...r].map(x => ABC[x % ABC.length]).join("");
    if (!(await getCode(env, n))) return n;
  }
  throw new Error("could not make a code");
}
const parsePlan = p => {
  const s = String(p || "").toLowerCase();
  if (["life", "lifetime", "0"].includes(s)) return 0;
  const n = parseInt(s, 10);
  return n >= 1 && n <= 24 ? n : null;
};
const customerMessage = (code, exp) =>
`Thank you for subscribing to the Trading Journal.

Your access code: ${code}
Valid till: ${nice(exp)}

How to unlock:
1. Open https://journal.stockmarketguruji.co.in
2. Tap "Trading Journal"
3. Enter the code and tap Unlock

The code works on one phone only. Please do not share it.
Stock Market Guru Ji`;

const HELP =
`<b>Trading Journal codes</b>
/code 1 — new code for 1 month (use 3, 6, 12 or life)
/code 1 C-001 — same, with a short note
/renew CODE 1 — add 1 month to a code
/off CODE — switch a code off
/reset CODE — allow the code on a new phone
/info CODE — see a code's details
/list — all codes
/add CODE life — add an existing code (for example your own)`;

async function command(env, text) {
  const parts = text.trim().split(/\s+/), cmd = parts[0].toLowerCase().replace(/@.*$/, "");
  const today = todayIST();
  if (!env.CODES) return "⚠️ The CODES storage is not connected to this Worker yet.";

  if (cmd === "/start" || cmd === "/help") return HELP;

  if (cmd === "/code") {
    const m = parsePlan(parts[1] ?? "1");
    if (m === null) return "Use: /code 1   (or 3, 6, 12, life)";
    const note = parts.slice(2).join(" ").slice(0, 30);
    const n = await newCode(env), exp = m ? addMonths(today, m) : LIFETIME;
    await putCode(env, n, { exp, dev: "", note, made: today });
    await send(env, `✅ <b>New code</b>: <code>${pretty(n)}</code>\nValid till <b>${nice(exp)}</b>${note ? `\nNote: ${esc(note)}` : ""}\n\nForward the next message to the customer on WhatsApp 👇`);
    return esc(customerMessage(pretty(n), exp));
  }

  if (cmd === "/add") {
    const n = norm(parts[1]), m = parsePlan(parts[2] ?? "life");
    if (n.length !== 11 || !n.startsWith("SMG") || m === null) return "Use: /add SMG-XXXX-XXXX life   (or a number of months)";
    if (await getCode(env, n)) return `This code already exists. Use /info ${pretty(n)}`;
    const exp = m ? addMonths(today, m) : LIFETIME;
    await putCode(env, n, { exp, dev: "", note: parts.slice(3).join(" ").slice(0, 30), made: today });
    return `✅ Added <code>${pretty(n)}</code>, valid till <b>${nice(exp)}</b>.`;
  }

  if (["/renew", "/off", "/reset", "/info"].includes(cmd)) {
    const n = norm(parts[1]);
    if (!n) return `Use: ${cmd} SMG-XXXX-XXXX`;
    const rec = await getCode(env, n);
    if (!rec) return `❌ Code <code>${esc(pretty(n))}</code> not found.`;
    if (cmd === "/info")
      return `<code>${pretty(n)}</code>\nValid till: <b>${nice(rec.exp)}</b>${rec.exp < today ? " (ended)" : ""}\nPhone: ${rec.dev ? "linked" : "not used yet"}\nMade: ${nice(rec.made || today)}${rec.note ? `\nNote: ${esc(rec.note)}` : ""}`;
    if (cmd === "/off") { await env.CODES.delete(key(n)); return `🚫 Code <code>${pretty(n)}</code> switched off.`; }
    if (cmd === "/reset") { rec.dev = ""; await putCode(env, n, rec); return `🔄 Code <code>${pretty(n)}</code> can now be used on a new phone.`; }
    const m = parsePlan(parts[2] ?? "1");
    if (m === null) return "Use: /renew SMG-XXXX-XXXX 1   (or 3, 6, 12, life)";
    const base = rec.exp >= today ? addDays(rec.exp, 1) : today;
    rec.exp = m ? addMonths(base, m) : LIFETIME;
    await putCode(env, n, rec);
    return `✅ <code>${pretty(n)}</code> renewed. Valid till <b>${nice(rec.exp)}</b>.\n\nYou can tell the customer: "Your Trading Journal is renewed till ${nice(rec.exp)}. Open the app once with internet."`;
  }

  if (cmd === "/list") {
    const rows = [];
    let cursor;
    do {
      const page = await env.CODES.list({ prefix: "c:", cursor });
      for (const k of page.keys) rows.push({ n: k.name.slice(2), ...(k.metadata || {}) });
      cursor = page.list_complete ? null : page.cursor;
    } while (cursor && rows.length < 500);
    if (!rows.length) return "No codes yet. Make one with /code 1";
    rows.sort((a, b) => (a.exp || "").localeCompare(b.exp || ""));
    const active = rows.filter(r => r.exp >= today).length;
    const lines = rows.slice(0, 60).map(r => `${r.exp >= today ? "🟢" : "⚪"} <code>${pretty(r.n)}</code> ${nice(r.exp)}${r.dev ? " 📱" : ""}${r.note ? " · " + esc(r.note) : ""}`);
    return `<b>${rows.length} codes</b> (${active} active). 📱 = linked to a phone\n\n${lines.join("\n")}${rows.length > 60 ? "\n…" : ""}`;
  }

  return "I did not understand that. Send /help to see the commands.";
}

// ---------- routes ----------
export default {
  async fetch(request, env) {
    const url = new URL(request.url), path = url.pathname.replace(/\/+$/, "") || "/";
    const origin = request.headers.get("Origin") || "";
    const ip = request.headers.get("CF-Connecting-IP") || "?";
    if (!env.BOT_TOKEN || !env.CHAT_ID) return new Response("Setup needed: add BOT_TOKEN and CHAT_ID.", { status: 500 });
    const hookSecret = (await sha256("tg-hook:" + env.BOT_TOKEN)).slice(0, 48);

    // Connect the bot to this Worker. Safe to open more than once.
    if (path === "/setup" && request.method === "GET") {
      const res = await (await tg(env, "setWebhook", { url: url.origin + "/tg", secret_token: hookSecret, allowed_updates: ["message"], drop_pending_updates: true })).json();
      await tg(env, "setMyCommands", { commands: [
        { command: "code", description: "New code: /code 1 (or 3, 6, 12, life)" },
        { command: "renew", description: "Renew: /renew CODE 1" },
        { command: "off", description: "Switch off: /off CODE" },
        { command: "reset", description: "New phone: /reset CODE" },
        { command: "info", description: "Details: /info CODE" },
        { command: "list", description: "All codes" },
        { command: "help", description: "Help" },
      ] });
      return new Response(res.ok ? "✅ Bot connected. Open your SMG Inbox bot in Telegram and send /help" : "❌ Could not connect: " + (res.description || "unknown error"),
        { headers: { "Content-Type": "text/plain; charset=utf-8" } });
    }

    // Telegram → bot commands (only from you).
    if (path === "/tg" && request.method === "POST") {
      if (request.headers.get("X-Telegram-Bot-Api-Secret-Token") !== hookSecret) return new Response("forbidden", { status: 403 });
      const upd = await request.json().catch(() => ({}));
      const msg = upd.message;
      if (msg && String(msg.chat?.id) === String(env.CHAT_ID) && typeof msg.text === "string" && msg.text.startsWith("/")) {
        let out;
        try { out = await command(env, msg.text); } catch (e) { out = "⚠️ Error: " + esc(e.message || e); }
        if (out) await send(env, out);
      }
      return new Response("ok");
    }

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method === "GET") return new Response("Stock Market Guru Ji inbox is running.", { headers: { "Content-Type": "text/plain" } });
    if (request.method !== "POST") return reply(origin, 405, { ok: false, error: "method" });
    if (!ALLOWED_ORIGINS.includes(origin)) return reply(origin, 403, { ok: false, error: "origin" });

    // Journal app: check a code and link it to one phone.
    if (path === "/check") {
      if (!env.CODES) return reply(origin, 500, { ok: false, error: "setup" });
      if (limited("check", ip, CHECKS_PER_IP_PER_HOUR)) return reply(origin, 429, { ok: false, error: "slow" });
      const data = await request.json().catch(() => ({}));
      const n = norm(data.code), dev = clean(data.device, 64);
      if (n.length !== 11 || !/^[a-z0-9-]{16,64}$/i.test(dev)) return reply(origin, 400, { ok: false, error: "invalid" });
      const rec = await getCode(env, n);
      if (!rec) return reply(origin, 200, { ok: false, error: "invalid" });
      if (rec.exp < todayIST()) return reply(origin, 200, { ok: false, error: "expired", exp: rec.exp });
      if (rec.dev && rec.dev !== dev) return reply(origin, 200, { ok: false, error: "device" });
      if (!rec.dev) { rec.dev = dev; await putCode(env, n, rec); }
      return reply(origin, 200, { ok: true, exp: rec.exp });
    }

    // Website forms → your Telegram.
    if (path !== "/") return reply(origin, 404, { ok: false, error: "path" });
    let data;
    try { data = await request.json(); } catch { return reply(origin, 400, { ok: false, error: "format" }); }
    if (data.website) return reply(origin, 200, { ok: true }); // honeypot: bots fill it
    const f = {};
    for (const k in LIMITS) f[k] = clean(data[k], LIMITS[k]);
    if (!f.name || !f.message || f.message.length < 3) return reply(origin, 400, { ok: false, error: "missing" });
    if (!f.email && !f.phone) return reply(origin, 400, { ok: false, error: "contact" });
    if (f.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.email)) return reply(origin, 400, { ok: false, error: "email" });
    if ((f.message.match(/https?:\/\//g) || []).length > 4) return reply(origin, 400, { ok: false, error: "links" });
    if (limited("form", ip, FORMS_PER_IP_PER_HOUR)) return reply(origin, 429, { ok: false, error: "slow" });

    const when = new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata", dateStyle: "medium", timeStyle: "short" });
    const text =
      `📩 <b>New message from the website</b>\n` +
      `<b>Topic:</b> ${esc(f.topic || "General")}\n` +
      `<b>Name:</b> ${esc(f.name)}\n` +
      (f.email ? `<b>Email:</b> ${esc(f.email)}\n` : "") +
      (f.phone ? `<b>Phone:</b> ${esc(f.phone)}\n` : "") +
      `\n${esc(f.message)}\n\n` +
      `<i>${esc(when)}${f.page ? " · " + esc(f.page) : ""}</i>`;
    const res = await send(env, text);
    if (!res.ok) return reply(origin, 502, { ok: false, error: "telegram" });
    return reply(origin, 200, { ok: true });
  },
};
