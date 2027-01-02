// Stock Market Guru Ji: website inbox + Trading Journal access codes + website accounts (Google login).
// Runs on Cloudflare Workers (free). Paste this whole file into the Worker editor and Deploy.
//
// Needs, in the Worker's Settings:
//   Secret  BOT_TOKEN  token of the "SMG Inbox" bot from @BotFather (never put it in the website)
//   Secret  CHAT_ID    your own Telegram user ID (from @userinfobot)
//   Binding CODES      a KV namespace (Storage & databases → KV), bound with the name CODES (also holds the accounts)
//   Binding DB         a D1 database (Storage & databases → D1), bound with the name DB: members' paper trading and journal trades. Without it, those parts are simply off.
//   Text    GOOGLE_CLIENT_ID   the public Client ID from Google (…apps.googleusercontent.com). The Client Secret is never needed.
//
// What it does:
//   POST /         contact and access-request forms → message to your Telegram
//   POST /check    the journal app checks an access code (one code = one phone)
//   POST /acc/…    website accounts: login, me, profile, pay, link, access, unlink, logout, delete
//   POST /acc/paper/…  a member's paper trading: get, put, ok, off
//   POST /acc/journal/…  a member's own trading journal: get, put, off
//   POST /acc/book/…  the paid books: read (one chapter, only for buyers, on 2 devices), unlink. Book 2 is /acc/book2/… and so on. Send book.json, book2.json … to the bot to put the chapters in.
//   POST /n        counts one step (for example: the login box was shown). Only a number for each day, nothing about the visitor
//   POST /tg       Telegram sends your bot commands and button taps here
//   GET  /setup    connects the bot to this Worker (open it once after every update of this file)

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
const LOGINS_PER_IP_PER_HOUR = 60, DEVICES = 2, MOVES_PER_MONTH = 2, SESSION_DAYS = 180, PAY_KEEP_DAYS = 400;
const hits = new Map(); // "kind:ip" -> [timestamps] (per Worker instance; a light brake on repeats)

// ---------- helpers ----------
const cors = origin => ({
  "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin) ? origin : ALLOWED_ORIGINS[0],
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Access-Control-Max-Age": "7200",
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
const send = (env, text, buttons) => tg(env, "sendMessage", { chat_id: env.CHAT_ID, text, parse_mode: "HTML", disable_web_page_preview: true, ...(buttons ? { reply_markup: buttons } : {}) });

// A long answer goes out in parts: Telegram refuses a message over 4096 characters. If Telegram refuses one, you are told instead of hearing nothing.
async function sendLong(env, text) {
  const parts = [""];
  for (const line of text.split("\n")) { const i = parts.length - 1; if (parts[i] && parts[i].length + line.length > 3500) parts.push(line); else parts[i] += (parts[i] ? "\n" : "") + line; }
  for (const p of parts) {
    const res = await send(env, p);
    if (!res.ok) { const why = await res.json().catch(() => ({})); await tg(env, "sendMessage", { chat_id: env.CHAT_ID, text: "⚠️ Telegram did not accept the answer: " + (why.description || res.status) }); return; }
  }
}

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
`👇 <b>Everything works with the buttons at the bottom. You do not need to type.</b>
If you cannot see them, tap the small square icon next to the message box.

The old commands still work too:

<b>Website</b>
/stats — how many visitors reached each step
/backup — files with all members, payments and codes

<b>Accounts (Google login)</b>
/users — all members, and who is logged in now
/login — only the members who are logged in now
/user EMAIL — one member's details
/devices EMAIL — a member's devices, with a button to remove each one
/premium EMAIL 1 — add 1 month of Premium (or 3, 6, 12, life)
/stop EMAIL — stop Premium
/delete EMAIL — delete a member who asked for it by email

<b>Books (one time payment, each book by itself)</b>
/book — all books: who has them, and which are saved
/book EMAIL — one member's books, with buttons to open or close each one
/book EMAIL 3 — or by command: open book 3 (1 to 8, or ALL)
/book EMAIL 3 OFF — close book 3 (1 to 8, or ALL)
New chapters: send the file book.json, book2.json … here, in this chat

<b>Paper trading</b>
/paper — members who practise, last saved first
/paper EMAIL — one member's practice trades
/paper EMAIL OFF — stop saving and delete the copy, if a member asks

<b>Trading Journal codes</b>
/code 1 — new code for 1 month (use 3, 6, 12 or life)
/code 1 C-001 — same, with a short note
/renew CODE 1 — add 1 month to a code
/off CODE — switch a code off
/reset CODE — allow the code on a new phone (for Google members use /devices)
/info CODE — see a code's details
/list — all codes
/add CODE life — add an existing code (for example your own)`;

async function command(env, text) {
  const parts = text.trim().split(/\s+/), cmd = parts[0].toLowerCase().replace(/@.*$/, "");
  const today = todayIST();
  if (!env.CODES) return "⚠️ The CODES storage is not connected to this Worker yet.";

  if (cmd === "/start" || cmd === "/help" || cmd === "/menu") { await send(env, HELP, MAIN); return; }

  // A command without its email or code opens the list, where one tap picks the member or the code
  const page = { "/users": "ua:" + (parseInt(parts[1], 10) || 1), "/login": "uo:" + (parseInt(parts[1], 10) || 1), "/list": "c:1", "/stats": "st", "/backup": "bu" }[cmd] ||
    (parts[1] ? "" : { "/user": "ua:1", "/devices": "ua:1", "/device": "ua:1", "/premium": "ua:1", "/stop": "ua:1", "/delete": "ua:1", "/code": "n", "/renew": "c:1", "/off": "c:1", "/reset": "c:1", "/info": "c:1", "/book": "bl", "/paper": "pl" }[cmd]);
  if (page) { await menu(env, null, page); return; }

  if (cmd === "/book") return bookCommand(env, String(parts[1] || "").toLowerCase(), parts.slice(2).map(x => x.toUpperCase()));
  if (cmd === "/paper") return paperCommand(env, String(parts[1] || "").toLowerCase(), parts[2] === "OFF");
  if (["/user", "/devices", "/device", "/premium", "/stop", "/delete"].includes(cmd)) return memberCommand(env, cmd, parts);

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

  return "I did not understand that. Send /start to see the buttons.";
}

// ---------- step counts (D1) ----------
// One number for each step and day, so the owner sees where visitors stop. No name, email, address or device is kept.
// The website sends PAGE_STEPS once per visit; the others are counted here, when they really happen. A count that fails never stops anything else.
const COUNT_TABLE = "CREATE TABLE IF NOT EXISTS counts (d TEXT NOT NULL, k TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (d, k)) WITHOUT ROWID";
const PAGE_STEPS = ["lesson", "quiz", "box", "plans", "book", "plan", "tojr"], COUNTS_PER_IP_PER_HOUR = 60;
async function count(env, k) {
  try { if (env.DB) await env.DB.prepare("INSERT INTO counts (d, k, n) VALUES (?1, ?2, 1) ON CONFLICT (d, k) DO UPDATE SET n = n + 1").bind(todayIST(), k).run(); } catch {}
}
async function statsCommand(env) {
  if (!env.DB) return "⚠️ The DB database is not connected to this Worker yet.";
  const today = todayIST(), week = addDays(today, -6), { results } = await env.DB.prepare("SELECT d, k, n FROM counts WHERE d >= ?1").bind(addDays(today, -29)).all();
  if (!results.length) return "No counts yet. They start when visitors use the website after this update.";
  const sum = (k, from) => results.filter(r => r.k === k && r.d >= from).reduce((a, r) => a + r.n, 0);
  const line = (k, t) => `${t}: <b>${sum(k, today)}</b> · ${sum(k, week)} · ${sum(k, "")}`;
  return `📊 <b>Website steps</b>\nToday · last 7 days · last 30 days\n\n<b>Lessons</b>\n${line("lesson", "Opened a lesson")}\n${line("quiz", "Finished a quiz")}\n\n<b>Home page planner</b>\n${line("plan", "Used the risk planner")}\n${line("tojr", "Opened the journal from it")}\n\n<b>Login</b>\n${line("box", "Saw the paper trading login box")}\n${line("login", "Logged in with Google")}\n${line("new", "New accounts")}\n${line("details", "Finished their details")}\n\n<b>Premium</b>\n${line("plans", "Opened the Premium page")}\n${line("pay", "Sent a payment")}\n${line("prem", "Payment approved by you")}\n\n<b>Book</b>\n${line("book", "Opened the book page")}\n${line("bpay", "Sent a payment")}\n${line("bok", "Payment approved by you")}\n\nThese are visits, not people: one person on two days counts twice.`;
}

// ---------- website accounts ----------
// KV keys. Each part has its own key, so a visitor's edit can never overwrite Premium that you just switched on.
//   u:<sub> profile   e:<email> → sub   p:<sub> Premium {exp, code, last}   v:<sub> journal devices   s:<sub>:<hash> login
//   b:<sub> book 1 {on, at, list, moves}: each book has its own 2 devices   qb:<sub> → latest payment id for it   book → its chapters   book:old → the ones before
//   Books 2 to 8 have their number in the key: b3:<sub>, qb3:<sub>, book3, book3:old
//   q:<sub> → latest payment id   y:<id> payment {sub, utr, months (or book: its number), st, at}   t:<utr> → payment id
const day = 86400;
const kget = async (env, k) => { const v = await env.CODES.get(k); return v ? JSON.parse(v) : null; };
const kput = (env, k, v, o) => env.CODES.put(k, JSON.stringify(v), o);
const rand = n => { const r = crypto.getRandomValues(new Uint32Array(n)); return [...r].map(x => ABC[x % ABC.length]).join(""); };
const b64 = t => Uint8Array.from(atob(t.replace(/-/g, "+").replace(/_/g, "/").padEnd(Math.ceil(t.length / 4) * 4, "=")), c => c.charCodeAt(0));
const PRICE = { 1: 49, 3: 147, 6: 294, 12: 399 }; // the same in assets/account.js and _build/sale.py (YEAR)
// Name and price of each book. The same prices are in _build/books.json, which makes the pages.
const BOOKS = { 1: ["Trading: Zero Se Discipline Tak", 99], 2: ["Trading: Chart Se Confidence Tak", 149], 3: ["Trading: Smart Money Ki Soch", 149], 4: ["Trading: Options Ka Asli Khel", 199], 5: ["Trading: 9:15 Se 3:30 Tak", 149], 6: ["Trading: Din Se Saal Tak", 149], 7: ["Trading: Dar Se Sabr Tak", 99], 8: ["Trading: 100 Chart Ki Practice", 199] }, BOOK_NOS = Object.keys(BOOKS).map(Number);
const COMBO = 799, SALE = { p: 699, end: Date.UTC(2027, 0, 31, 18, 30), till: "31 Jan" }; // SALE: the pack costs p until end (midnight after 31 January in India), the same as in _build/sale.py
const onSale = () => Date.now() < SALE.end, packPrice = () => onSale() ? SALE.p : PACK;
// The combo is all 8 books in one payment. In a payment, "book" is then "all"; qc:<sub> → its latest payment id
const PACK = 999, PACK_MONTHS = 12; // all 8 books and a year of Premium in one payment: "book" is "all" and "months" is 12. The same price is in _build/sale.py
// A cart is some of the books in one payment: "book" is "cart" and "books" their numbers. Each of them has this payment in its qb key, so its own page shows it too.
const sumOf = ks => ks.reduce((a, k) => a + BOOKS[k][1], 0);
const orderKind = y => y.book === "cart" ? "cart " + y.books : y.book === "all" ? y.months ? "pack" : "all" : y.book || 0;
const orderName = y => y.book === "cart" ? "Books " + y.books.join(", ") : y.book === "all" ? y.months ? "All books + Premium 1 year" : "Combo, all books" : y.book ? "Book " + y.book : `Premium ${y.months} month${y.months > 1 ? "s" : ""}`;
const bno = k => k > 1 ? String(k) : ""; // book 1 came first: its keys have no number
let certs = { at: 0, keys: [] };
async function googleKey(kid) {
  let k = certs.keys.find(x => x.kid === kid);
  if (k && Date.now() - certs.at < 3600e3) return k;
  if (Date.now() - certs.at > 60e3) { // Google changes its keys now and then
    const res = await fetch("https://www.googleapis.com/oauth2/v3/certs");
    if (!res.ok) throw new Error("certs");
    certs = { at: Date.now(), keys: (await res.json()).keys || [] };
    k = certs.keys.find(x => x.kid === kid);
  }
  return k;
}
// Checks the login that Google signed: real signature, made for this website, not expired, email confirmed.
async function googleUser(env, cred) {
  try {
    const [h, p, g, extra] = String(cred || "").split(".");
    if (!g || extra !== undefined) return null;
    const head = JSON.parse(new TextDecoder().decode(b64(h)));
    if (head.alg !== "RS256") return null;
    const jwk = await googleKey(head.kid);
    if (!jwk) return null;
    const key = await crypto.subtle.importKey("jwk", { kty: "RSA", n: jwk.n, e: jwk.e, alg: "RS256", ext: true }, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
    if (!(await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64(g), new TextEncoder().encode(h + "." + p)))) return null;
    const c = JSON.parse(new TextDecoder().decode(b64(p))), now = Date.now() / 1000;
    if (c.aud !== env.GOOGLE_CLIENT_ID || !["https://accounts.google.com", "accounts.google.com"].includes(c.iss)) return null;
    if (!(c.exp > now - 30) || c.iat > now + 300 || c.email_verified !== true || !/^\d{5,40}$/.test(c.sub) || !c.email) return null;
    return { sub: c.sub, email: String(c.email).toLowerCase().slice(0, 120), name: clean(c.name || c.email.split("@")[0], 60) };
  } catch (e) { if (e.message === "certs") throw e; return null; }
}
async function newSession(env, sub) {
  const raw = rand(40);
  await kput(env, `s:${sub}:${await sha256(raw)}`, { at: todayIST() }, { expirationTtl: SESSION_DAYS * day });
  return sub + "." + raw;
}
async function session(env, token) {
  const m = /^(\d{5,40})\.([A-Z0-9]{40})$/.exec(String(token || ""));
  if (!m) return null;
  const k = `s:${m[1]}:${await sha256(m[2])}`;
  return (await kget(env, k)) ? { sub: m[1], k } : null;
}
// Premium from a payment and Premium from a linked old code: the later date counts. /off and /renew on the code still work.
async function premiumOf(env, sub) {
  const p = await kget(env, "p:" + sub);
  if (!p) return "";
  const c = p.code ? await getCode(env, p.code) : null;
  return [p.exp || "", c && c.sub === sub ? c.exp : ""].sort().pop();
}
const devView = v => (v?.list || []).map(d => ({ id: d.id.slice(0, 10), name: d.name, at: d.at }));
const premView = exp => exp ? { exp, on: exp >= todayIST() } : null;
async function bookView(env, sub, k) {
  const [b, q] = await Promise.all([kget(env, `b${bno(k)}:${sub}`), kget(env, `qb${bno(k)}:${sub}`)]), y = q && await kget(env, "y:" + q.id);
  return { t: BOOKS[k][0], on: !!b?.on, at: b?.at || "", pay: y ? { st: y.st, utr: y.utr, at: y.at } : null, devices: devView(b) };
}
// Books 2 to 8, only the ones this member has or paid for
const booksOf = all => Object.fromEntries(BOOK_NOS.map((k, i) => [k, all[i]]).filter(([k, b]) => k > 1 && (b.on || b.pay)));
// While a combo payment is waiting, every book the member does not have yet shows as waiting too
function comboWait(all, pay) { if (pay?.st === "wait") for (const b of all) if (!b.on) b.pay = { ...pay, combo: true }; }
async function view(env, sub, u, cy) {
  u = u || await kget(env, "u:" + sub);
  const [exp, q, v, all, c] = await Promise.all([premiumOf(env, sub), kget(env, "q:" + sub), kget(env, "v:" + sub), Promise.all(BOOK_NOS.map(k => bookView(env, sub, k))), cy ? null : kget(env, "qc:" + sub)]);
  const y = q ? await kget(env, "y:" + q.id) : null;
  cy = cy || c && await kget(env, "y:" + c.id); const combo = cy ? { st: cy.st, utr: cy.utr, at: cy.at, ...(cy.months ? { pack: true } : {}) } : null; comboWait(all, combo);
  return { combo, name: u.name, email: u.email, phone: u.phone || "", wa: !!u.wa, done: !!u.phone, premium: premView(exp),
    pay: y ? { st: y.st, utr: y.utr, months: y.months, at: y.at } : null, devices: devView(v), max: DEVICES,
    book: all[0], books: booksOf(all) };
}
const saveUser = (env, sub, u) => kput(env, "u:" + sub, u, { metadata: { n: u.name.slice(0, 40), e: u.email, ph: u.phone || "", at: u.at, wa: u.wa ? 1 : 0 } });
async function addMonthsTo(env, sub, months, payId) {
  const p = (await kget(env, "p:" + sub)) || {}, today = todayIST();
  if (payId && p.last === payId) return p.exp; // the same button tapped twice
  const cur = await premiumOf(env, sub);
  if (!months || cur >= LIFETIME) p.exp = LIFETIME;
  else p.exp = addMonths(cur >= today ? addDays(cur, 1) : today, months);
  if (payId) p.last = payId;
  await kput(env, "p:" + sub, p);
  return p.exp;
}
const whoText = u => `${esc(u.name)}\n${esc(u.email)}${u.phone ? `\n${esc(u.phone)} · https://wa.me/${u.phone.replace(/\D/g, "")}` : ""}`;

// ---------- a member's paper trading (D1) ----------
// One row for each member. rev goes up with every save, and a save must name the rev it started from,
// so two devices can never overwrite each other without the member being asked.
const PAPER_MAX = 150000, PAPER_SAVES_PER_HOUR = 120;
const PAPER_TABLE = "CREATE TABLE IF NOT EXISTS paper (sub TEXT PRIMARY KEY, rev INTEGER NOT NULL, data TEXT NOT NULL, at TEXT NOT NULL) WITHOUT ROWID";
async function paper(env, ok, no, sub, what, d) {
  if (!env.DB) return no("off");
  const q = (sql, ...v) => env.DB.prepare(sql).bind(sub, ...v), row = () => q("SELECT rev, data, at FROM paper WHERE sub = ?1").first();
  if (what === "get") {
    const [r, u] = await Promise.all([row(), kget(env, "u:" + sub)]), told = { pn: !!u?.pn, off: !!u?.po };
    return ok({ ...told, ...(!r ? { rev: 0 } : r.rev === d.rev ? { rev: r.rev, at: r.at } : r) });
  }
  // ok: the member has read that practice is saved and that our team can see it. off: no saving, and the copy is deleted.
  if (what === "ok" || what === "off") {
    const u = await kget(env, "u:" + sub);
    if (!u) return no("session", 401);
    if (what === "off") { u.po = todayIST(); await q("DELETE FROM paper WHERE sub = ?1").run(); } else { u.pn = u.pn || todayIST(); delete u.po; }
    await saveUser(env, sub, u);
    return ok({});
  }
  if (what === "put") {
    const base = d.base, data = d.data;
    if (!Number.isInteger(base) || base < 0 || typeof data !== "string") return no("invalid", 400);
    if (data.length > PAPER_MAX) return no("big", 413);
    let o; try { o = JSON.parse(data); } catch { o = null; }
    if (!o || ![1e5, 5e5, 1e6].includes(o.cap) || !o.pos || typeof o.pos !== "object" || !Array.isArray(o.ord) || !Array.isArray(o.his) || !Number.isFinite(o.cash)) return no("invalid", 400);
    if (limited("paper", sub, PAPER_SAVES_PER_HOUR)) return no("slow", 429);
    const at = new Date().toISOString();
    const w = base === 0 ? await q("INSERT INTO paper (sub, rev, data, at) VALUES (?1, 1, ?2, ?3) ON CONFLICT (sub) DO NOTHING RETURNING rev", data, at).first()
      : await q("UPDATE paper SET rev = rev + 1, data = ?2, at = ?3 WHERE sub = ?1 AND rev = ?4 RETURNING rev", data, at, base).first();
    if (w) return ok({ rev: w.rev, at });
    const r = await row();
    return r ? no("newer", 200, r) : no("gone"); // gone: saving was switched off on another device
  }
  return no("path", 404);
}

// ---------- a member's trading journal (D1) ----------
// Real trades the member wrote down, kept only so that they open on the member's own devices. No Telegram command shows them.
// One row for each member, with a rev as in the paper table. The app merges trade by trade when another device saved first.
// data = "off": the member stopped saving. The trades are gone from here, and no device starts again without the member's tap.
const JOURNAL_MAX = 1500000, JOURNAL_SAVES_PER_HOUR = 240;
const JOURNAL_TABLE = "CREATE TABLE IF NOT EXISTS journal (sub TEXT PRIMARY KEY, rev INTEGER NOT NULL, data TEXT NOT NULL, at TEXT NOT NULL) WITHOUT ROWID";
async function journal(env, ok, no, sub, what, d) {
  if (!env.DB) return no("off");
  const q = (sql, ...v) => env.DB.prepare(sql).bind(sub, ...v), at = new Date().toISOString();
  const row = async () => { const r = await q("SELECT rev, data, at FROM journal WHERE sub = ?1").first(); return !r ? { rev: 0 } : r.data === "off" ? { rev: r.rev, off: true } : r; };
  if (what === "get") { const r = await row(); return ok(r.data && r.rev === d.rev ? { rev: r.rev, at: r.at } : r); }
  if (what === "off") {
    const w = await q("INSERT INTO journal (sub, rev, data, at) VALUES (?1, 1, 'off', ?2) ON CONFLICT (sub) DO UPDATE SET rev = rev + 1, data = 'off', at = ?2 RETURNING rev", at).first();
    return ok({ rev: w.rev, off: true });
  }
  if (what === "put") {
    const base = d.base, data = d.data;
    if (!Number.isInteger(base) || base < 0 || typeof data !== "string") return no("invalid", 400);
    if (new TextEncoder().encode(data).length > JOURNAL_MAX) return no("big", 413);
    let o; try { o = JSON.parse(data); } catch { o = null; }
    if (!o || !Array.isArray(o.t) || !o.t.every(x => x && typeof x === "object" && typeof x.id === "string" && x.id) || !o.g || typeof o.g !== "object" || Array.isArray(o.g)) return no("invalid", 400);
    if (limited("journal", sub, JOURNAL_SAVES_PER_HOUR)) return no("slow", 429);
    const exp = await premiumOf(env, sub);
    if (!exp || exp < todayIST()) return no("premium");
    const w = base === 0 ? await q("INSERT INTO journal (sub, rev, data, at) VALUES (?1, 1, ?2, ?3) ON CONFLICT (sub) DO NOTHING RETURNING rev", data, at).first()
      : await q("UPDATE journal SET rev = rev + 1, data = ?2, at = ?3 WHERE sub = ?1 AND rev = ?4 AND (data <> 'off' OR ?5 = 1) RETURNING rev", data, at, base, d.on === true ? 1 : 0).first();
    return w ? ok({ rev: w.rev, at }) : no("newer", 200, await row());
  }
  return no("path", 404);
}

// /paper in Telegram. Only members who were told that our team can see their practice (u.pn) are shown.
const inr = n => (n < 0 ? "-₹" : "₹") + Math.abs(Math.round(+n || 0)).toLocaleString("en-IN");
const when = s => new Date(s).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });
const contract = s => { const [b, x] = String(s).split("~"), o = b.split("|"); return esc((o.length === 4 ? `${o[0]} ${nice(o[1])} ${o[2]} ${o[3]}` : b) + (x === "I" ? " (intraday)" : "")).slice(0, 80); };
async function paperCommand(env, email, off) {
  if (!env.DB) return "⚠️ The DB database is not connected to this Worker yet.";
  const sub = await kget(env, "e:" + email), u = sub && await kget(env, "u:" + sub);
  if (!u) return "No member with this email. Send /users to see all members.";
  // A member asked by email not to have practice saved: the copy is deleted and saving stays off until they switch it on themselves
  if (off) { await env.DB.prepare("DELETE FROM paper WHERE sub = ?1").bind(sub).run(); u.po = todayIST(); await saveUser(env, sub, u); return `🚫 Saving practice is off for ${esc(u.name)}, and the saved copy is deleted.`; }
  const row = await env.DB.prepare("SELECT data, at FROM paper WHERE sub = ?1").bind(sub).first();
  if (!row) return `${esc(u.name)} has no saved practice.`;
  if (!u.pn) return `${esc(u.name)} has not yet read the note that our team can see practice trades. It shows on the paper trading page at the next visit.`;
  const o = JSON.parse(row.data), isO = z => z && typeof z === "object"; o.his = o.his.filter(isO);
  const day = i => o.dd?.[i] ? nice(o.dd[i]) : "", clock = k => { const m = 555 + Math.floor((+k || 0) / 4); return `${Math.floor(m / 60) % 12 || 12}:${String(m % 60).padStart(2, "0")} ${m < 720 ? "am" : "pm"}`; };
  const done = o.his.filter(z => Number.isFinite(z.pl)), pos = Object.entries(o.pos).filter(([, z]) => isO(z)), num = v => String(+v || 0);
  return `📒 <b>Practice of ${esc(u.name)}</b>\n${esc(u.email)}\nSaved ${when(row.at)}\n\nStart money ${inr(o.cap)} · practice day ${esc(o.d || "")}\n${o.his.length} orders · ${done.length} closed, ${done.filter(z => z.pl > 0).length} in profit\nProfit or loss on closed trades, after charges: <b>${inr(done.reduce((a, z) => a + z.pl, 0))}</b>\nClosed without a stop loss: ${done.filter(z => z.ns).length}` +
    `\n\n<b>Open now</b>\n${pos.slice(0, 10).map(([s, z]) => `${z.q > 0 ? "Bought" : "Sold"} ${num(Math.abs(z.q))} ${contract(s)}, average ₹${Math.abs(z.cost / z.q).toFixed(2)}${z.sl ? `, stop loss ₹${num(z.sl)}` : ", no stop loss"}`).join("\n") || "Nothing"}${pos.length > 10 ? `\nand ${pos.length - 10} more` : ""}` +
    `\n\n<b>Last orders</b>\n${o.his.slice(0, 15).map(z => `${day(z.i)} ${clock(z.k)} · ${esc(String(z.t).slice(0, 30))} ${num(z.q)} ${contract(z.s)} at ₹${num(z.p)}${Number.isFinite(z.pl) ? ` · <b>${z.pl >= 0 ? "+" : ""}${inr(z.pl)}</b>` : ""}`).join("\n") || "None"}\n\nVirtual money on past prices. For teaching only: no buy or sell advice.`;
}

async function account(env, origin, ip, path, d) {
  const ok = o => reply(origin, 200, { ok: true, ...o }), no = (error, status = 200, o = {}) => reply(origin, status, { ok: false, error, ...o });
  if (!env.CODES || !env.GOOGLE_CLIENT_ID) return no("setup", 500);

  if (path === "/acc/login") {
    if (limited("login", ip, LOGINS_PER_IP_PER_HOUR)) return no("slow", 429);
    let g; try { g = await googleUser(env, d.credential); } catch { return no("google", 502); }
    if (!g) return no("login", 401);
    const old = await kget(env, "u:" + g.sub), u = old || { name: g.name, made: todayIST() };
    if (u.email && u.email !== g.email) await env.CODES.delete("e:" + u.email);
    u.email = g.email; u.at = todayIST();
    await Promise.all([saveUser(env, g.sub, u), kput(env, "e:" + g.email, g.sub)]);
    await count(env, "login"); if (!old) await count(env, "new");
    return ok({ token: await newSession(env, g.sub), user: await view(env, g.sub, u) });
  }

  const s = await session(env, d.token);
  if (!s) return no("session", 401);
  if (path.startsWith("/acc/paper/")) return paper(env, ok, no, s.sub, path.slice(11), d);
  if (path.startsWith("/acc/journal/")) return journal(env, ok, no, s.sub, path.slice(13), d);
  const sub = s.sub, u = await kget(env, "u:" + sub);
  if (!u) return no("session", 401);
  if (path === "/acc/me") return ok({ user: await view(env, sub, u) });
  if (path === "/acc/logout") { await env.CODES.delete(s.k); return ok({}); }

  if (path === "/acc/profile") {
    let ph = String(d.phone || "").replace(/\D/g, "");
    if (ph.length === 11 && ph[0] === "0") ph = ph.slice(1);
    if (ph.length === 10) ph = "91" + ph;
    if (ph.length < 11 || ph.length > 15 || ph.startsWith("91") && !/^91[6-9]\d{9}$/.test(ph)) return no("phone");
    const name = clean(d.name, 60), first = !u.phone;
    if (!name) return no("name");
    if (first && d.agree !== true) return no("agree");
    const waChanged = !first && u.wa !== !!d.wa;
    u.name = name; u.phone = "+" + ph; u.wa = !!d.wa; if (first) { u.agreed = todayIST(); if (d.pn === true) u.pn = todayIST(); }
    await saveUser(env, sub, u);
    const wa = `Lessons and news on WhatsApp: ${u.wa ? "YES" : "NO, do not message"}`;
    if (first) await count(env, "details");
    if (first) await send(env, `👤 <b>New member</b>\n${whoText(u)}\n${wa}`, openMember(sub));
    else if (waChanged) await send(env, `✏️ <b>Member changed a choice</b>\n${whoText(u)}\n${wa}`, openMember(sub));
    return ok({ user: await view(env, sub, u) });
  }

  if (path === "/acc/pay") {
    const utr = String(d.utr || "").toUpperCase().replace(/[^A-Z0-9]/g, ""), pack = d.plan === "pack", all = pack || d.plan === "combo";
    const list = d.plan === "cart" && Array.isArray(d.books) ? [...new Set(d.books.slice(0, 20).map(Number))].sort((a, b) => a - b) : [];
    const cart = list.length > 1, months = pack ? PACK_MONTHS : +d.months;
    const book = all ? "all" : cart ? "cart" : d.plan === "cart" ? list[0] || -1 : d.plan === "book" ? 1 : +(/^book([2-9])$/.exec(d.plan || "")?.[1] || 0), ks = all ? BOOK_NOS : cart ? list : book ? [book] : [];
    const qks = all ? ["qc:" + sub, ...(pack ? ["q:" + sub] : [])] : book ? ks.map(k => `qb${bno(k)}:${sub}`) : ["q:" + sub];
    if (!u.phone) return no("profile");
    if (!/^[A-Z0-9]{10,22}$/.test(utr) || !/\d{6}/.test(utr)) return no("utr");
    if (book ? !ks.every(k => BOOKS[k]) : !PRICE[months]) return no("plan");
    if (cart && sumOf(ks) > Math.min(COMBO, packPrice())) return no("combo"); // all 8 cost less than these
    if (book) { const has = (await Promise.all(ks.map(k => kget(env, `b${bno(k)}:${sub}`)))).map(b => !!b?.on); if (cart ? has.includes(true) : !has.includes(false)) return no("have", 200, { user: await view(env, sub, u) }); }
    const at = todayIST(), y = { sub, utr, ...(book ? { book } : {}), ...(cart ? { books: ks } : {}), ...(book && !pack ? {} : { months }), st: "wait", at }, kind = orderKind(y);
    const q = await kget(env, qks[0]), last = q && await kget(env, "y:" + q.id);
    if (last && last.st === "wait" && last.utr === utr && orderKind(last) === kind) return ok({ user: await view(env, sub, u) });
    const seen = await kget(env, "t:" + utr), was = seen && await kget(env, "y:" + seen);
    if (was && was.sub === sub && (was.st === "ok" || was.st === "wait" && orderKind(was) !== kind)) return no("used"); // one payment buys one thing
    if (limited("pay", sub, 4)) return no("slow", 429);
    const id = rand(12), o = { expirationTtl: PAY_KEEP_DAYS * day };
    const b = (n, t) => ({ text: t, callback_data: `pay:${id}:${n}` });
    const what = pack ? `<b>PACK: all ${BOOK_NOS.length} books + Premium for ${PACK_MONTHS} months</b>\n₹${packPrice()}, one time${onSale() ? " (Winter Sale)" : Date.now() < SALE.end + 3 * 864e5 ? ` (₹${SALE.p} is right if it was paid by ${SALE.till}, in the sale)` : ""}`
      : all ? `<b>COMBO: all ${BOOK_NOS.length} books</b>\n₹${COMBO}, one time`
      : cart ? `<b>CART: ${ks.length} books</b>\n${ks.map(k => `${k}. ${esc(BOOKS[k][0])}, ₹${BOOKS[k][1]}`).join("\n")}\n<b>Total ₹${sumOf(ks)}</b>, one time`
      : book ? `Book ${book}: <b>${esc(BOOKS[book][0])}</b>\n₹${BOOKS[book][1]}, one time` : `Plan: ${months} month${months > 1 ? "s" : ""}, ₹${PRICE[months]}`;
    const give = pack ? `✅ Open all books + ${PACK_MONTHS} months` : all ? `✅ Open all ${BOOK_NOS.length} books` : cart ? `✅ Open these ${ks.length} books` : "✅ Open book " + book;
    const res = await send(env, `💳 <b>New ${pack ? "PACK" : book ? "BOOK" : "Premium"} payment</b>\n${whoText(u)}\n\n${what}\nUTR: <code>${esc(utr)}</code>\n` +
      (was && was.sub !== sub ? `\n⚠️ <b>Another member already sent this UTR.</b> Check carefully.\n` : "") + `\nFind this UTR in your bank or UPI app first, then tap:`,
      { inline_keyboard: book ? [[b("book", give)], [b("no", "Payment not found")]] : [[b(1, "✅ 1 month"), b(3, "✅ 3 months")], [b(6, "✅ 6 months"), b(12, "✅ 12 months")], [b("no", "Payment not found")]] });
    if (!res.ok) return no("telegram", 502);
    await Promise.all([kput(env, "y:" + id, y, o), ...qks.map(k => kput(env, k, { id }, o)), was && was.sub !== sub ? null : kput(env, "t:" + utr, id, o)]);
    await count(env, book ? "bpay" : "pay");
    const user = await view(env, sub, u, all ? y : null), pay = { st: "wait", utr, at }; // KV can be a moment behind: put the new payment in by hand
    if (!book || pack) user.pay = { ...pay, months };
    if (book && !all) for (const k of ks) (k > 1 ? user.books[k] ||= { t: BOOKS[k][0], on: false, at: "", devices: [] } : user.book).pay = pay;
    return ok({ user });
  }

  if (path === "/acc/link") {
    if (limited("link", sub, 10)) return no("slow", 429);
    const n = norm(d.code), rec = n.length === 11 ? await getCode(env, n) : null;
    if (!rec || rec.sub && rec.sub !== sub) return no("code");
    if (rec.exp < todayIST()) return no("expired");
    rec.sub = sub; await putCode(env, n, rec);
    const p = (await kget(env, "p:" + sub)) || {}; p.code = n; await kput(env, "p:" + sub, p);
    const user = await view(env, sub, u); user.premium = premView([p.exp || "", rec.exp].sort().pop());
    return ok({ user });
  }

  // The journal app: is Premium on, and is this one of the member's devices?
  if (path === "/acc/access") {
    const dev = clean(d.device, 64);
    if (!/^[a-z0-9-]{16,64}$/i.test(dev)) return no("invalid", 400);
    const exp = await premiumOf(env, sub), me = { name: u.name, email: u.email, done: !!u.phone };
    if (!exp || exp < todayIST()) return no("premium", 200, { exp, me });
    const v = (await kget(env, "v:" + sub)) || { list: [], moves: [] };
    if (!v.list.some(x => x.id === dev)) {
      if (v.list.length >= DEVICES) return no("devices", 200, { me, max: DEVICES });
      v.list.push({ id: dev, name: clean(d.name, 40) || "Device", at: todayIST() });
      await kput(env, "v:" + sub, v);
    }
    return ok({ exp, me });
  }
  const bp = /^\/acc\/book([2-9]?)\/(read|unlink)$/.exec(path), bn = bp ? +(bp[1] || 1) : 0, bkey = `b${bno(bn)}:${sub}`;
  if (bn && !BOOKS[bn]) return no("path", 404);
  if (bp?.[2] === "read") {
    const dev = clean(d.device, 64), n = +d.ch;
    if (!/^[a-z0-9-]{16,64}$/i.test(dev) || !Number.isInteger(n) || n < 1 || n > 99) return no("invalid", 400);
    const b = await kget(env, bkey);
    if (!b?.on) return no("buy");
    if (limited("book", sub, BOOK_READS_PER_HOUR)) return no("slow", 429);
    b.list = b.list || [];
    if (!b.list.some(x => x.id === dev)) {
      if (b.list.length >= DEVICES) return no("devices", 200, { max: DEVICES, devices: devView(b) });
      b.list.push({ id: dev, name: clean(d.name, 40) || "Device", at: todayIST() });
      await kput(env, bkey, b);
    }
    // The chapter in the language asked for; when it is not there yet, in Hinglish. l says which one it is
    const l = BOOK_LANGS.includes(d.lang) ? d.lang : "", find = async k => (await kget(env, k))?.ch.find(x => x.n === n), key = "book" + bno(bn);
    const own = l && await find(`${key}:${l}`), c = own || await find(key);
    return c ? ok({ n, t: c.t, p: c.p, l: own ? l : "hl", email: u.email }) : no("soon");
  }
  if (path === "/acc/unlink" || bn) {
    const kv = bn ? bkey : "v:" + sub, v = await kget(env, kv), id = String(d.id || "");
    if (!v || id.length !== 10 || !v.list?.some(x => x.id.startsWith(id))) return ok({ user: await view(env, sub, u) });
    if (!(await dropDevice(env, kv, v, x => x.id.startsWith(id)))) return no("moves");
    const user = await view(env, sub, u); const at = bn > 1 ? user.books[bn] : bn ? user.book : user; if (at) at.devices = devView(v);
    return ok({ user });
  }
  return no("path", 404);
}
// Removes a member and everything kept about them. Members ask for this by email; only the owner can do it, with /delete.
async function removeMember(env, sub, u) {
  const p = await kget(env, "p:" + sub);
  if (p?.code) { const c = await getCode(env, p.code); if (c?.sub === sub) { delete c.sub; await putCode(env, p.code, c); } }
  // If saved practice or journal trades cannot be removed, nothing is, and the owner can send the command again
  if (env.DB) for (const table of ["paper", "journal"]) try { await env.DB.prepare(`DELETE FROM ${table} WHERE sub = ?1`).bind(sub).run(); } catch (e) { if (!/no such table/i.test(e)) throw e; }
  let cursor; const del = ["u:" + sub, "e:" + u.email, "p:" + sub, "v:" + sub, "q:" + sub, "qc:" + sub, ...BOOK_NOS.flatMap(k => [`b${bno(k)}:${sub}`, `qb${bno(k)}:${sub}`])];
  do { const l = await env.CODES.list({ prefix: `s:${sub}:`, cursor }); del.push(...l.keys.map(k => k.name)); cursor = l.list_complete ? null : l.cursor; } while (cursor);
  await Promise.all(del.map(k => env.CODES.delete(k)));
}
// Taking a device off frees its place, but only a few times a month, so one Premium (or one book) cannot be passed around.
async function dropDevice(env, kv, v, match) {
  const from = addDays(todayIST(), -30);
  v.moves = (v.moves || []).filter(x => x > from);
  if (v.moves.length >= MOVES_PER_MONTH) return false;
  v.moves.push(todayIST()); v.list = v.list.filter(x => !match(x));
  await kput(env, kv, v);
  return true;
}
// You tapped a button under a payment message.
async function tapped(env, q) {
  const [, id, what] = /^pay:([A-Z0-9]{12}):(no|book|\d{1,2})$/.exec(q.data || "") || [];
  const answer = t => tg(env, "answerCallbackQuery", { callback_query_id: q.id, text: t });
  const mn = /^m:([\w:-]{1,60})$/.exec(q.data || ""); if (mn) return menu(env, q, mn[1], answer);
  const bk = /^bk:(\d{5,40}):([1-9]|[OC]Y?|B):(\d{1,3})$/.exec(q.data || ""); if (bk) return boardTap(env, q, bk[1], bk[2], +bk[3], answer);
  const dv = /^d([vx]):(\d{5,40}):([0-8]):(.{10})$/.exec(q.data || ""); if (dv) return deviceTap(env, q, dv[1], dv[2], +dv[3], dv[4], answer);
  const y = id && await kget(env, "y:" + id);
  if (!y) return answer("This payment is too old or was removed.");
  const u = await kget(env, "u:" + y.sub);
  if (!u) return answer("This member deleted their account.");
  const close = t => tg(env, "editMessageText", { chat_id: env.CHAT_ID, message_id: q.message.message_id, parse_mode: "HTML", disable_web_page_preview: true, text: t, reply_markup: openMember(y.sub) });
  if (y.st !== "wait") return answer(y.st === "ok" ? "Already done." : "Already marked as not found. To give it anyway, tap Open member.");
  let line;
  if (what === "no") { y.st = "no"; line = "❌ <b>Payment not found.</b> The member sees this on their account page."; }
  else if (y.book === "all") {
    if (what !== "book") return answer("Unknown plan");
    for (const k of BOOK_NOS) await giveBook(env, y.sub, k); y.st = "ok"; line = `✅ <b>All ${BOOK_NOS.length} books are open for this member</b>`;
    if (y.months) line += `\n✅ <b>Premium is on till ${nice(await addMonthsTo(env, y.sub, y.months, id))}</b>`;
  } else if (y.book === "cart") {
    if (what !== "book") return answer("Unknown plan");
    for (const k of y.books) await giveBook(env, y.sub, k); y.st = "ok"; line = `✅ <b>${y.books.length} books are open for this member</b>\n${y.books.map(k => `${k}. ${esc(BOOKS[k][0])}`).join("\n")}`;
  } else if (y.book) {
    if (what !== "book") return answer("Unknown plan");
    if (!BOOKS[y.book]) return answer("Unknown book");
    await giveBook(env, y.sub, y.book); y.st = "ok"; line = `✅ <b>The book is open for this member</b>\nBook ${y.book}: ${esc(BOOKS[y.book][0])}`;
  } else {
    if (!PRICE[+what]) return answer("Unknown plan");
    const exp = await addMonthsTo(env, y.sub, +what, id);
    y.st = "ok"; y.months = +what; line = `✅ <b>Premium is on till ${nice(exp)}</b>`;
  }
  await kput(env, "y:" + id, y, { expirationTtl: PAY_KEEP_DAYS * day });
  if (what !== "no") await count(env, y.book ? "bok" : "prem");
  await answer(what === "no" ? "Marked as not found" : y.book === "all" ? y.months ? "All books and Premium are on" : "All books are open" : y.book === "cart" ? "The books are open" : y.book ? "The book is open" : "Premium is on");
  return close(`${line}\n\n${whoText(u)}\nUTR: <code>${esc(y.utr)}</code>`);
}
// ---------- the paid books ----------
// The chapters are not in this file, because the website's code is public. They sit in KV under "book", "book2" … and go only to buyers, one chapter at a time.
// The owner changes them by sending the file to the bot. smgBook is the number of the book: {"smgBook": 1, "ch": [{"n": 2, "t": "Title", "p": ["page html", …]}, …]}
const BOOK_READS_PER_HOUR = 120, BOOK_MAX = 2000000, BOOK_LANGS = ["en", "hi"]; // a file with "lang": "en" or "hi" is that language of the book; without it, Hinglish
async function giveBook(env, sub, k) {
  const key = `b${bno(k)}:${sub}`, b = (await kget(env, key)) || { list: [], moves: [] };
  if (!b.on) { b.on = true; b.at = todayIST(); await kput(env, key, b); }
}
async function bookFile(env, doc) {
  if (!/\.json$/i.test(doc.file_name || "") || doc.file_size > BOOK_MAX) return "I can only read the files book.json, book2.json … (up to 2 MB). Nothing was changed.";
  const f = await (await tg(env, "getFile", { file_id: doc.file_id })).json();
  const res = f.ok && await fetch(`https://api.telegram.org/file/bot${env.BOT_TOKEN}/${f.result.file_path}`);
  if (!res || !res.ok) return "⚠️ Telegram did not give me the file. Please send it again. Nothing was changed.";
  let o; try { o = JSON.parse(await res.text()); } catch { o = null; }
  const good = o && BOOK_NOS.includes(o.smgBook) && (o.lang === undefined || BOOK_LANGS.includes(o.lang)) && Array.isArray(o.ch) && o.ch.length && new Set(o.ch.map(c => c?.n)).size === o.ch.length &&
    o.ch.every(c => c && Number.isInteger(c.n) && c.n > 0 && c.n < 100 && typeof c.t === "string" && c.t && Array.isArray(c.p) && c.p.length && c.p.every(x => typeof x === "string" && x));
  if (!good) return "⚠️ This file is not a correct book file. Nothing was changed.";
  const key = "book" + bno(o.smgBook) + (o.lang ? ":" + o.lang : ""), old = await env.CODES.get(key);
  if (old) await env.CODES.put(key + ":old", old);
  await kput(env, key, { at: todayIST(), ch: o.ch });
  return `📘 <b>Book ${o.smgBook} saved</b> (${{ en: "English", hi: "Hindi" }[o.lang] || "Hinglish"}): ${esc(BOOKS[o.smgBook][0])}\n ${o.ch.length} chapters, ${o.ch.reduce((a, c) => a + c.p.length, 0)} pages.\n\n${o.ch.map(c => `${c.n}. ${esc(c.t)}`).join("\n")}\n\nBuyers see it within about a minute.`;
}
async function buyers(env, k) {
  const pre = `b${bno(k)}:`, out = []; let cursor;
  do { const l = await env.CODES.list({ prefix: pre, cursor }); out.push(...l.keys.map(x => x.name.slice(pre.length))); cursor = l.list_complete ? null : l.cursor; } while (cursor && out.length < 1000);
  return out;
}
// One member's books with a button for each. The buttons carry what is open now (one bit for each book), because KV can be a minute behind.
const boardText = u => `📚 <b>Books of ${esc(u.name)}</b>\n${esc(u.email)}\n\n✅ = open, ❌ = closed. Tap a book to change it.`;
function boardKeys(sub, on, ask) {
  const b = (text, act) => ({ text, callback_data: `bk:${sub}:${act}:${on}` });
  if (ask) return { inline_keyboard: [[b(ask === "O" ? "Yes, open all" : "Yes, close all", ask + "Y")], [b("Back", "B")]] };
  return { inline_keyboard: [...BOOK_NOS.map((k, i) => [b(`${on >> i & 1 ? "✅" : "❌"} ${k}. ${BOOKS[k][0].replace("Trading: ", "")}`, k)]), [b("Open all", "O"), b("Close all", "C")], [btn("⬅ Member", "u:" + sub)]] };
}
async function setBook(env, sub, k, open) {
  if (open) return giveBook(env, sub, k);
  const key = `b${bno(k)}:${sub}`, b = await kget(env, key); if (b) { b.on = false; await kput(env, key, b); }
}
async function boardTap(env, q, sub, act, on, answer) {
  const u = await kget(env, "u:" + sub); if (!u) return answer("This member deleted their account.");
  let ask = "", t = "";
  if (act === "O" || act === "C") ask = act;
  else if (act !== "B") {
    const all = act.length === 2, ks = all ? BOOK_NOS : [+act]; if (!BOOKS[ks[0]]) return answer("Unknown book");
    const i = BOOK_NOS.indexOf(ks[0]), open = all ? act === "OY" : !(on >> i & 1);
    for (const k of ks) await setBook(env, sub, k, open);
    on = all ? open ? (1 << BOOK_NOS.length) - 1 : 0 : on ^ 1 << i; t = `${all ? "All books" : "Book " + act} ${open ? "open" : "closed"}`;
  }
  await answer(t);
  await tg(env, "editMessageText", { chat_id: env.CHAT_ID, message_id: q.message.message_id, parse_mode: "HTML", text: boardText(u) + (ask ? `\n\n<b>${ask === "O" ? "Open" : "Close"} all ${BOOK_NOS.length} books for this member?</b>` : ""), reply_markup: boardKeys(sub, on, ask) });
}
async function bookCommand(env, email, more) {
  const sub = await kget(env, "e:" + email), u = sub && await kget(env, "u:" + sub);
  if (!u) return `❌ No member with the email ${esc(email)}`;
  const off = more.includes("OFF"), w = more.find(x => x !== "OFF"), ks = w === "ALL" ? BOOK_NOS : BOOKS[w] ? [+w] : null, names = (ks || []).map(k => `Book ${k}: ${esc(BOOKS[k][0])}`).join("\n");
  if (!ks) { const on = (await Promise.all(BOOK_NOS.map(k => kget(env, `b${bno(k)}:${sub}`)))).reduce((a, b, i) => a + (b?.on ? 1 << i : 0), 0); await send(env, boardText(u), boardKeys(sub, on)); return; }
  if (!off) { for (const k of ks) await giveBook(env, sub, k); return `✅ Open for ${esc(u.name)}:\n${names}`; }
  let n = 0;
  for (const k of ks) { const key = `b${bno(k)}:${sub}`, b = await kget(env, key); if (b?.on) { b.on = false; await kput(env, key, b); n++; } }
  return n ? `🚫 Closed for ${esc(u.name)}:\n${names}` : `${esc(u.name)} does not have ${ks.length > 1 ? "any book" : "this book"}.`;
}
// /devices EMAIL: every device of one member, with a button to remove each. 0 is the journal, 1 to 8 are the books.
// A removal by the owner does not use up the member's own two in 30 days.
const devKey = (sub, k) => k ? `b${bno(k)}:${sub}` : "v:" + sub;
async function deviceBoard(env, sub, u, q) {
  const all = await Promise.all([0, ...BOOK_NOS].map(async k => devView(await kget(env, devKey(sub, k))).map(d => ({ ...d, k })))), rows = all.flat();
  const back = [btn("⬅ Member", "u:" + sub)];
  if (!rows.length) return show(env, q, `${esc(u.name)} has no devices saved. A device is added when the member opens the journal or a book on it.`, [back]);
  const where = k => k ? "Book " + k : "Journal";
  await show(env, q, `📱 <b>Devices of ${esc(u.name)}</b>\n${esc(u.email)}\n\n${rows.map((d, i) => `${i + 1}. <b>${where(d.k)}</b>: ${esc(d.name)}, since ${nice(d.at)}`).join("\n")}\n\nTap a button to remove that device. Its place is then free for a new one. This does not stop Premium or a book.`,
    [...rows.map((d, i) => [{ text: `❌ Remove ${i + 1}: ${where(d.k)}, ${d.name}`, callback_data: `dv:${sub}:${d.k}:${d.id}` }]), back]);
}
async function deviceTap(env, q, act, sub, k, id, answer) {
  if (act === "x") return answer("Already removed.");
  if (!(await kget(env, "u:" + sub))) return answer("This member deleted their account.");
  const key = devKey(sub, k), v = await kget(env, key), keys = q.message.reply_markup?.inline_keyboard || [];
  // KV can be a minute behind: devices removed with this same message just now must not come back with this save
  const just = Date.now() / 1000 - (q.message.edit_date || 0) < 120 ? keys.flat().map(b => b.callback_data || "").filter(c => c.startsWith(`dx:${sub}:${k}:`)).map(c => c.slice(-10)) : [];
  const gone = new Set([id, ...just]), had = v?.list?.some(x => x.id.slice(0, 10) === id);
  if (had) { v.list = v.list.filter(x => !gone.has(x.id.slice(0, 10))); await kput(env, key, v); }
  await answer(had ? "Device removed" : "This device was already removed.");
  await tg(env, "editMessageReplyMarkup", { chat_id: env.CHAT_ID, message_id: q.message.message_id, reply_markup: { inline_keyboard: keys.map(r => r.map(b => b.callback_data === q.data ? { text: b.text.replace("❌ Remove", "✅ Removed"), callback_data: "dx" + q.data.slice(2) } : b)) } });
}
async function memberCommand(env, cmd, parts) {
  const today = todayIST();
  const email = String(parts[1] || "").toLowerCase();
  if (!email.includes("@")) return `Use: ${cmd} name@example.com${cmd === "/premium" ? " 1" : ""}`;
  const sub = await kget(env, "e:" + email), u = sub && await kget(env, "u:" + sub);
  if (!u) return `❌ No member with the email ${esc(email)}`;
  if (cmd === "/premium") {
    const m = parsePlan(parts[2] ?? "1");
    if (m === null) return "Use: /premium EMAIL 1   (or 3, 6, 12, life)";
    return `✅ ${esc(u.name)}: Premium till <b>${nice(await addMonthsTo(env, sub, m))}</b>.`;
  }
  if (cmd === "/stop") {
    const p = await kget(env, "p:" + sub);
    if (p?.code) { const c = await getCode(env, p.code); if (c?.sub === sub) { delete c.sub; await putCode(env, p.code, c); } }
    await env.CODES.delete("p:" + sub);
    return `🚫 Premium stopped for ${esc(u.name)}.${p?.code ? ` Their old code ${pretty(p.code)} still works on its own phone; use /off to stop it too.` : ""}`;
  }
  if (cmd === "/delete") {
    const p = await kget(env, "p:" + sub);
    if (parts[2] !== "YES") return `⚠️ Delete this member?\n\n${whoText(u)}\nPremium: ${p ? nice(p.exp) : "none"}\n\nTheir login, details, Premium, books, saved practice and saved journal trades are removed. This cannot be undone. First check that the request came from this same email address.\n\nTo delete, send:\n/delete ${esc(email)} YES`;
    try { await removeMember(env, sub, u); } catch { return "⚠️ The member could not be deleted completely. Please send the same command again in a minute."; }
    return `🗑 Deleted: ${esc(email)}\nPlease delete their chat and number too, and do not message them.`;
  }
  if (cmd === "/devices" || cmd === "/device") return deviceBoard(env, sub, u);
  const x = await view(env, sub, u);
  return `${whoText(u)}\nWhatsApp messages: ${u.wa ? "YES" : "NO, do not message"}\nPremium: <b>${x.premium ? nice(x.premium.exp) + (x.premium.on ? "" : " (ended)") : "none"}</b>\nDevices: ${x.devices.length} of ${DEVICES}\nBooks: ${Object.entries({ 1: x.book, ...x.books }).filter(([, b]) => b.on || b.pay?.st === "wait" && !b.pay.combo).map(([k, b]) => `\n   ${k}. ${esc(b.t)}: ${b.on ? `<b>yes</b>, ${b.devices.length} of ${DEVICES} devices` : `payment ${esc(b.pay.utr)} is waiting for you`}`).join("") + (x.combo?.st === "wait" ? `\n   COMBO, all books: payment ${esc(x.combo.utr)} is waiting for you` : "") || "none"}\nJoined: ${nice(u.made)} · last login ${nice(u.at)}${x.pay ? `\nLast payment: ${esc(x.pay.utr)} (${{ wait: "waiting for you", ok: "done", no: "not found" }[x.pay.st]})` : ""}`;
}

// ---------- the bot's buttons ----------
// Everything can be done by tapping. MAIN stays at the bottom of the chat; the rest are screens that change in place.
// A button under a message carries "m:" + what it opens (Telegram allows 64 characters): ua uo member lists, u one member, c codes, i one code …
const btn = (text, act) => ({ text, callback_data: "m:" + act });
const openMember = sub => ({ inline_keyboard: [[btn("👤 Open member", "u:" + sub)]] });
const LABELS = { "👥 Members": "ua:1", "🟢 Logged in now": "uo:1", "📚 Books": "bl", "🔑 Access codes": "c:1", "📈 Practice": "pl", "📊 Website visits": "st", "💾 Backup": "bu" };
const MAIN = { keyboard: Object.keys(LABELS).reduce((a, t, i) => (i % 2 ? a.at(-1).push({ text: t }) : a.push([{ text: t }]), a), []), resize_keyboard: true, is_persistent: true };
const TERMS = [[1, "1 month"], [3, "3 months"], [6, "6 months"], [12, "12 months"], [0, "Lifetime"]];
const termRows = f => [TERMS.slice(0, 2), TERMS.slice(2, 4), TERMS.slice(4)].map(r => r.map(([m, t]) => btn(t, f(m))));
// Changes the tapped message, or sends a new one. A text that is too long for one message goes out in parts, with the buttons below it.
async function show(env, q, text, rows) {
  const reply_markup = { inline_keyboard: rows };
  if (text.length > 3900) { await sendLong(env, text); await send(env, "What next?", reply_markup); return; }
  if (q) {
    const res = await tg(env, "editMessageText", { chat_id: env.CHAT_ID, message_id: q.message.message_id, parse_mode: "HTML", disable_web_page_preview: true, text, reply_markup });
    if (res.ok || /not modified/i.test((await res.json().catch(() => ({}))).description || "")) return;
  }
  const res = await send(env, text, reply_markup);
  if (!res.ok) { const why = await res.json().catch(() => ({})); await tg(env, "sendMessage", { chat_id: env.CHAT_ID, text: "⚠️ Telegram did not accept the answer: " + (why.description || res.status) }); }
}
async function allKeys(env, prefix, max = 5000) {
  const keys = []; let cursor;
  do { const l = await env.CODES.list({ prefix, cursor }); keys.push(...l.keys); cursor = l.list_complete ? null : l.cursor; } while (cursor && keys.length < max);
  return keys;
}
function pageOf(list, n, size) { const pages = Math.max(1, Math.ceil(list.length / size)), page = Math.min(pages, Math.max(1, +n || 1)); return { pages, page, from: (page - 1) * size, rows: list.slice((page - 1) * size, page * size) }; }
const pager = (p, f) => p.pages > 1 ? [[...(p.page > 1 ? [btn("◀ Back", f(p.page - 1))] : []), btn(`${p.page} / ${p.pages}`, f(p.page)), ...(p.page < p.pages ? [btn("Next ▶", f(p.page + 1))] : [])]] : [];
async function membersPage(env, q, only, n) {
  // s:<sub>:<hash> is there as long as a browser is logged in: log out deletes it, and it ends by itself after SESSION_DAYS
  const today = todayIST(), [us, ss] = await Promise.all([allKeys(env, "u:"), allKeys(env, "s:")]), on = new Set(ss.map(k => k.name.split(":")[1]));
  const all = us.map(k => ({ sub: k.name.slice(2), ...(k.metadata || {}) })), now = all.filter(x => on.has(x.sub)).length;
  if (!all.length) return show(env, q, "No members yet. A member shows here after the first login with Google on the website.", []);
  const list = (only ? all.filter(x => on.has(x.sub)) : all).sort((a, b) => on.has(b.sub) - on.has(a.sub) || (b.at || "").localeCompare(a.at || "")), p = pageOf(list, n, 8);
  const exp = await Promise.all(p.rows.map(x => premiumOf(env, x.sub))), dot = x => on.has(x.sub) ? "🟢" : "⚪", star = i => exp[i] >= today;
  await show(env, q, `<b>${all.length} member${all.length > 1 ? "s" : ""}</b> · 🟢 ${now} logged in now · ⚪ ${all.length - now} logged out\n` +
    p.rows.map((x, i) => `\n${p.from + i + 1}. ${dot(x)} <b>${esc(x.n || "No name")}</b>${star(i) ? " ⭐ Premium till " + nice(exp[i]) : ""}\n${esc(x.e || "")}\n${x.ph ? esc(x.ph) + (x.wa ? " · WhatsApp YES" : " · do not message") : "Details not finished"} · last login ${nice(x.at || today)}\n`).join("") + (p.rows.length ? "\nTap a member to open them." : "\nNobody is logged in now."),
    [...p.rows.map((x, i) => [btn(`${p.from + i + 1}. ${dot(x)} ${x.n || x.e || "No name"}${star(i) ? " ⭐" : ""}`, "u:" + x.sub)]), ...pager(p, k => (only ? "uo:" : "ua:") + k)]);
}
async function codesPage(env, q, n) {
  const today = todayIST(), rows = (await allKeys(env, "c:")).map(k => ({ n: k.name.slice(2), ...(k.metadata || {}) })).sort((a, b) => (a.exp || "").localeCompare(b.exp || "")), p = pageOf(rows, n, 10), add = [btn("➕ New code", "n")];
  if (!rows.length) return show(env, q, "No codes yet.", [add]);
  const dot = x => x.exp >= today ? "🟢" : "⚪";
  await show(env, q, `<b>${rows.length} code${rows.length > 1 ? "s" : ""}</b> (${rows.filter(x => x.exp >= today).length} active). 📱 = linked to a phone\n\n${p.rows.map(x => `${dot(x)} <code>${pretty(x.n)}</code> ${nice(x.exp)}${x.dev ? " 📱" : ""}${x.note ? " · " + esc(x.note) : ""}`).join("\n")}\n\nThese codes are for people without a Google login. Tap a code to open it.`,
    [...p.rows.map(x => [btn(`${dot(x)} ${pretty(x.n)}${x.note ? " · " + x.note : ""}`, "i:" + x.n)]), ...pager(p, k => "c:" + k), add]);
}
async function owners(env, k) {
  return (await Promise.all((await buyers(env, k)).map(async s => ({ sub: s, b: await kget(env, `b${bno(k)}:${s}`), u: await kget(env, "u:" + s) })))).filter(x => x.b?.on && x.u).sort((a, b) => b.b.at.localeCompare(a.b.at));
}
async function booksPage(env, q) {
  const n = await Promise.all(BOOK_NOS.map(async k => (await owners(env, k)).length));
  await show(env, q, `📚 <b>Books</b>\n\n${BOOK_NOS.map((k, i) => `${k}. ${esc(BOOKS[k][0])}, ₹${BOOKS[k][1]}: <b>${n[i]} member${n[i] === 1 ? "" : "s"}</b>`).join("\n")}\n\n🎁 Combo, all ${BOOK_NOS.length} books: ₹${COMBO}\n🎁 Pack, all books and a year of Premium: ₹${packPrice()}${onSale() ? ` (Winter Sale till ${SALE.till}, then ₹${PACK})` : ""}\n\nTap a book to see who has it. To open a book for someone, open the member first.`,
    [...BOOK_NOS.map((k, i) => [btn(`${k}. ${BOOKS[k][0].replace("Trading: ", "")} (${n[i]})`, `bo:${k}:1`)]), [btn("👥 Members", "ua:1")]]);
}
async function bookPage(env, q, k, n) {
  const [list, ...bk] = await Promise.all([owners(env, k), ...["", ...BOOK_LANGS.map(l => ":" + l)].map(l => env.CODES.get("book" + bno(k) + l))]), p = pageOf(list, n, 10);
  await show(env, q, `📘 <b>Book ${k}: ${esc(BOOKS[k][0])}</b>, ₹${BOOKS[k][1]}\n${["Hinglish", "English", "Hindi"].map((l, i) => `${l}: ${bk[i] ? "saved on " + nice(/\d{4}-\d\d-\d\d/.exec(bk[i].slice(0, 60))?.[0] || LIFETIME) : "not saved"}`).join("\n")}\n\n<b>${list.length} member${list.length === 1 ? " has" : "s have"} it</b>` +
    p.rows.map((x, i) => `\n${p.from + i + 1}. ${esc(x.u.name)} · ${esc(x.u.email)}\n   since ${nice(x.b.at)} · ${x.b.list?.length || 0} of ${DEVICES} devices`).join(""),
    [...p.rows.map((x, i) => [btn(`${p.from + i + 1}. ${x.u.name}`, "u:" + x.sub)]), ...pager(p, j => `bo:${k}:${j}`), [btn("⬅ Books", "bl")]]);
}
async function paperPage(env, q) {
  if (!env.DB) return show(env, q, "⚠️ The DB database is not connected to this Worker yet.", []);
  const { results } = await env.DB.prepare("SELECT sub, at, json_array_length(data, '$.his') AS n, COUNT(*) OVER () AS total FROM paper ORDER BY at DESC LIMIT 25").all();
  if (!results.length) return show(env, q, "No member has saved practice yet.", []);
  const us = await Promise.all(results.map(x => kget(env, "u:" + x.sub))), seen = results.map((x, i) => [x, us[i]]).filter(([, u]) => u?.pn), hid = results.length - seen.length;
  await show(env, q, `📈 <b>Practice saved: ${results[0].total} member${results[0].total > 1 ? "s" : ""}</b>\n\n` + seen.map(([x, u], i) => `${i + 1}. ${esc(u.name)} · ${esc(u.email)}\n   ${x.n} orders · saved ${when(x.at)}`).join("\n") +
    (hid ? `\n\n${hid} more: hidden until they have read the note about it on the paper trading page.` : "") + (seen.length ? "\n\nTap a member to see the trades." : ""), seen.map(([x, u], i) => [btn(`${i + 1}. ${u.name}`, "p:" + x.sub)]));
}
const taps = new Map(); // the same button tapped twice at once must not make two codes
async function menu(env, q, data, answer) {
  const [act, a = "", b = "", c = ""] = data.split(":"), twice = q && Date.now() - (taps.get(q.message.message_id + data) || 0) < 4000;
  if (q) { taps.set(q.message.message_id + data, Date.now()); if (taps.size > 500) taps.clear(); await answer(""); }
  if (act === "ua" || act === "uo") return membersPage(env, q, act === "uo", a);
  if (act === "c") return codesPage(env, q, a);
  if (act === "bl") return booksPage(env, q);
  if (act === "bo" && BOOKS[a]) return bookPage(env, q, +a, b);
  if (act === "pl") return paperPage(env, q);
  if (act === "bu") return backup(env);
  if (act === "st") return show(env, q, await statsCommand(env), [[btn("🔄 Refresh", "st")]]);
  const term = TERMS.some(([m]) => String(m) === (act === "n" ? a : b)), plan = m => m === "0" ? "life" : m;

  // Access codes
  if (act === "n") {
    if (!term) return show(env, q, "➕ <b>New access code</b>\n\nThis is for someone without a Google login. For how long?", [...termRows(m => "n:" + m), [btn("⬅ Codes", "c:1")]]);
    if (twice) return;
    await sendLong(env, await command(env, "/code " + plan(a)));
    return show(env, q, "✅ The new code and the message for the customer are below 👇", [[btn("🔑 Access codes", "c:1")]]);
  }
  if (["i", "r", "f", "F", "t", "T"].includes(act)) {
    const n = norm(a), rec = n.length === 11 && await getCode(env, n), back = [btn("⬅ Code", "i:" + n)], codes = [btn("⬅ Codes", "c:1")];
    if (!rec) return show(env, q, "This code is not here any more.", [codes]);
    if (act === "i") return show(env, q, "🔑 " + await command(env, "/info " + n), [[btn("📅 Renew", "r:" + n), btn("📱 New phone", "t:" + n)], [btn("🚫 Switch off", "f:" + n)], codes]);
    if (act === "r" && !term) return show(env, q, `📅 <b>Renew</b> <code>${pretty(n)}</code>\nValid till ${nice(rec.exp)}\n\nAdd how much?`, [...termRows(m => `r:${n}:${m}:${rec.exp}`), back]);
    if (act === "r") return show(env, q, c === rec.exp ? await command(env, `/renew ${n} ${plan(b)}`) : `This was already changed. <code>${pretty(n)}</code> is valid till <b>${nice(rec.exp)}</b>.`, [back, codes]);
    if (act === "t") return show(env, q, `📱 Allow <code>${pretty(n)}</code> on a new phone?\n\nIt then works on the next phone that uses it.`, [[btn("Yes, allow a new phone", "T:" + n)], back]);
    if (act === "T") return show(env, q, await command(env, "/reset " + n), [back, codes]);
    if (act === "f") return show(env, q, `🚫 <b>Switch off</b> <code>${pretty(n)}</code>?\n\nThe code is deleted and stops working. This cannot be undone.`, [[btn("Yes, switch it off", "F:" + n)], back]);
    return show(env, q, await command(env, "/off " + n), [codes]);
  }

  // One member
  const u = /^\d{5,40}$/.test(a) && await kget(env, "u:" + a), list = [btn("⬅ Members", "ua:1")], back = [btn("⬅ Member", "u:" + a)];
  if (!u) return show(env, q, "This member is not here any more.", [list]);
  const cmd = (name, ...more) => memberCommand(env, name, [name, u.email, ...more]);
  if (act === "u") return show(env, q, "👤 " + await cmd("/user"), [[btn("⭐ Give Premium", "g:" + a), ...(await kget(env, "p:" + a) ? [btn("🛑 Stop Premium", "s:" + a)] : [])], [btn("📚 Books", "b:" + a), btn("📱 Devices", "d:" + a)], [btn("📈 Practice", "p:" + a), btn("🗑 Delete", "x:" + a)], list]);
  if (act === "g") {
    const exp = await premiumOf(env, a);
    if (!term) return show(env, q, `⭐ <b>Premium for ${esc(u.name)}</b>\n${esc(u.email)}\nNow: ${exp ? "till " + nice(exp) + (exp < todayIST() ? " (ended)" : "") : "none"}\n\nAdd how much?`, [...termRows(m => `g:${a}:${m}:${exp || "none"}`), back]);
    return show(env, q, c === (exp || "none") ? await cmd("/premium", plan(b)) : `This was already changed. Premium of ${esc(u.name)}: <b>${exp ? "till " + nice(exp) : "none"}</b>.`, [back, list]);
  }
  if (act === "s") return show(env, q, `🛑 <b>Stop Premium of ${esc(u.name)}?</b>\n${esc(u.email)}\n\nThe days that are left are lost. The books stay open.`, [[btn("Yes, stop Premium", "S:" + a)], back]);
  if (act === "S") return show(env, q, await cmd("/stop"), [back, list]);
  if (act === "x") return show(env, q, (await cmd("/delete")).replace(/\n\nTo delete, send:[\s\S]*$/, ""), [[btn("🗑 Yes, delete everything", "X:" + a)], back]);
  if (act === "X") return show(env, q, await cmd("/delete", "YES"), [list]);
  if (act === "b") { const on = (await Promise.all(BOOK_NOS.map(k => kget(env, `b${bno(k)}:${a}`)))).reduce((t, x, i) => t + (x?.on ? 1 << i : 0), 0); return show(env, q, boardText(u), boardKeys(a, on).inline_keyboard); }
  if (act === "d") return deviceBoard(env, a, u, q);
  if (act === "p") return show(env, q, await paperCommand(env, u.email), [[btn("🚫 Stop saving and delete the copy", "o:" + a)], [btn("⬅ Practice", "pl"), ...back]]);
  if (act === "o") return show(env, q, `🚫 <b>Stop saving the practice of ${esc(u.name)}?</b>\n\nThe saved copy is deleted. This cannot be undone. Do this only if the member asked for it.`, [[btn("Yes, stop and delete", "O:" + a)], [btn("⬅ Back", "p:" + a)]]);
  if (act === "O") return show(env, q, await paperCommand(env, u.email, true), [back, list]);
}

// ---------- backup ----------
// Three files to your own chat: members.csv and payments.csv to read in Excel, and backup.json to put everything back
// (a list for "wrangler kv bulk put"). Left out on purpose: logins (s:), the chapters of the books, and every trade in D1:
// the Privacy Policy tells members that we do not go through their journal.
const inBackup = k => !k.startsWith("s:") && !/^book\d?(:|$)/.test(k);
async function getMany(env, names) { // 100 keys in one read
  const parts = [];
  for (let i = 0; i < names.length; i += 100) parts.push(env.CODES.get(names.slice(i, i + 100)));
  return new Map((await Promise.all(parts)).flatMap(m => [...m]).filter(([, v]) => v !== null));
}
// Text from a member must not run as a formula in Excel
const cell = v => { const t = String(v ?? "").replace(/\s+/g, " ").trim(); return '"' + (/^[=+\-@]/.test(t) ? "'" + t : t).replace(/"/g, '""') + '"'; };
const csv = rows => "\uFEFF" + rows.map(r => r.map(cell).join(",")).join("\r\n") + "\r\n";
async function sendFile(env, name, type, text, caption) {
  const f = new FormData();
  f.append("chat_id", String(env.CHAT_ID)); f.append("caption", caption); f.append("document", new Blob([text], { type }), name);
  const res = await fetch(`https://api.telegram.org/bot${env.BOT_TOKEN}/sendDocument`, { method: "POST", body: f });
  if (!res.ok) throw new Error(`${name} was not sent: ` + ((await res.json().catch(() => ({}))).description || res.status));
}
async function backup(env) {
  const keys = (await allKeys(env, "", Infinity)).filter(k => inBackup(k.name)), all = await getMany(env, keys.map(k => k.name)), today = todayIST();
  const get = k => all.has(k) ? JSON.parse(all.get(k)) : null, of = p => [...all.keys()].filter(k => k.startsWith(p)).map(k => k.slice(p.length));
  const subs = of("u:").sort((a, b) => (get("u:" + a).made || "").localeCompare(get("u:" + b).made || "")), phone = u => (u?.phone || "").replace(/^\+91(\d{5})(\d{5})$/, "91 $1 $2").replace(/^\+/, "tel ");
  const till = s => { const p = get("p:" + s), c = p?.code && get("c:" + p.code), e = [p?.exp || "", c && c.sub === s ? c.exp : ""].sort().pop(); return e >= LIFETIME ? "lifetime" : e; };
  const books = s => BOOK_NOS.filter(k => get(`b${bno(k)}:${s}`)?.on);
  const members = [["Name", "Email", "Phone", "WhatsApp messages", "Joined", "Last login", "Premium till", "Books"], ...subs.map(s => { const u = get("u:" + s); return [u.name, u.email, phone(u), u.wa ? "YES" : "NO", u.made, u.at, till(s), books(s).join(" ")]; })];
  const pays = of("y:").map(i => get("y:" + i)).sort((a, b) => (a.at || "").localeCompare(b.at || ""));
  const payments = [["Date", "Name", "Email", "Phone", "For", "UTR", "Result"], ...pays.map(y => { const u = get("u:" + y.sub); return [y.at, u ? u.name : "(account deleted)", u?.email, phone(u), orderName(y), "UTR " + y.utr, { wait: "waiting for you", ok: "approved", no: "not found" }[y.st] || y.st]; })];
  const raw = keys.filter(k => all.has(k.name)).map(k => ({ key: k.name, value: all.get(k.name), ...(k.metadata ? { metadata: k.metadata } : {}), ...(k.expiration ? { expiration: k.expiration } : {}) }));
  await sendFile(env, `members-${today}.csv`, "text/csv", csv(members), `👥 ${subs.length} members. Opens in Excel.`);
  await sendFile(env, `payments-${today}.csv`, "text/csv", csv(payments), `💳 ${pays.length} payments. Opens in Excel.`);
  await sendFile(env, `backup-${today}.json`, "application/json", JSON.stringify(raw), "🗄 For putting everything back. Do not change this file.");
  await send(env, `💾 <b>Backup of ${nice(today)} is ready</b>\n${subs.length} members · ${pays.length} payments · ${of("c:").length} access codes\n\nSave the 3 files above on your PC, then delete them from this chat. They have names, phone numbers and emails: do not send them to anyone.\n\nWhen you make a new backup, delete the old one, so that members who left are not kept.\n\nNot in it: the trades of members and the text of the books.`);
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
      if (env.DB) { await env.DB.prepare(PAPER_TABLE).run(); await env.DB.prepare(JOURNAL_TABLE).run(); await env.DB.prepare(COUNT_TABLE).run(); }
      const res = await (await tg(env, "setWebhook", { url: url.origin + "/tg", secret_token: hookSecret, allowed_updates: ["message", "callback_query"], drop_pending_updates: true })).json();
      await tg(env, "setMyCommands", { commands: [ // only those that need nothing after them: one tap is enough
        { command: "start", description: "Show the buttons" },
        { command: "users", description: "All members" },
        { command: "login", description: "Members who are logged in now" },
        { command: "book", description: "Books, and who has them" },
        { command: "list", description: "Access codes" },
        { command: "paper", description: "Practice trades" },
        { command: "stats", description: "Website visits" },
        { command: "backup", description: "Files with members and payments" },
      ] });
      return new Response(res.ok ? "✅ Bot connected. Open your SMG Inbox bot in Telegram and tap Start (or send /start)" : "❌ Could not connect: " + (res.description || "unknown error"),
        { headers: { "Content-Type": "text/plain; charset=utf-8" } });
    }

    // Telegram → bot commands (only from you).
    if (path === "/tg" && request.method === "POST") {
      if (request.headers.get("X-Telegram-Bot-Api-Secret-Token") !== hookSecret) return new Response("forbidden", { status: 403 });
      const upd = await request.json().catch(() => ({}));
      const msg = upd.message, tap = upd.callback_query;
      if (tap && String(tap.from?.id) === String(env.CHAT_ID) && String(tap.message?.chat?.id) === String(env.CHAT_ID)) {
        try { await tapped(env, tap); } catch (e) { await send(env, "⚠️ Error: " + esc(e.message || e)); }
      }
      if (msg && String(msg.chat?.id) === String(env.CHAT_ID) && typeof msg.text === "string" && (msg.text.startsWith("/") || LABELS[msg.text])) {
        let out;
        try { out = LABELS[msg.text] ? await menu(env, null, LABELS[msg.text]) : await command(env, msg.text); } catch (e) { out = "⚠️ Error: " + esc(e.message || e); }
        if (out) await sendLong(env, out);
      }
      if (msg && String(msg.chat?.id) === String(env.CHAT_ID) && msg.document) {
        let out;
        try { out = await bookFile(env, msg.document); } catch { out = "⚠️ The file could not be saved. Please send it again."; }
        await sendLong(env, out);
      }
      return new Response("ok");
    }

    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
    if (request.method === "GET") return new Response("Stock Market Guru Ji inbox is running.", { headers: { "Content-Type": "text/plain" } });
    if (request.method !== "POST") return reply(origin, 405, { ok: false, error: "method" });
    if (!ALLOWED_ORIGINS.includes(origin)) return reply(origin, 403, { ok: false, error: "origin" });

    if (path.startsWith("/acc/")) {
      const d = await request.json().catch(() => null);
      if (!d || typeof d !== "object") return reply(origin, 400, { ok: false, error: "format" });
      try { return await account(env, origin, ip, path, d); } catch (e) { return reply(origin, 500, { ok: false, error: "server" }); }
    }

    // One step on the website, counted without anything about the visitor.
    if (path === "/n") {
      const k = await request.text().catch(() => "");
      if (!PAGE_STEPS.includes(k)) return reply(origin, 400, { ok: false, error: "invalid" });
      if (!limited("n", ip, COUNTS_PER_IP_PER_HOUR)) await count(env, k);
      return reply(origin, 200, { ok: true });
    }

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
