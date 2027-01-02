# Stock Market Guru Ji: project notes (handoff)

Read this first when continuing the work in a new Claude chat or on another PC.
This folder (`_build/`) is not published by GitHub Pages.

## Who and what
- Brand: **Stock Market Guru Ji** (a brand of CMS Tech Services, Mohali). Owner: Sachin Grover.
- The owner writes in Hinglish. Reply in simple Hinglish; the websites themselves are in English.
- GitHub account: `sachingrover07`. Commit with the GitHub noreply email.
- Domain: `stockmarketguruji.co.in`, bought on GoDaddy (3 years, Dec 2026). Renew around Dec 2029.

## Repos (all public, GitHub Pages from `main` / root)
| Repo | Live at | What it is |
|---|---|---|
| `stockmarketguruji-website` | https://stockmarketguruji.co.in | Main site: Home, Courses, Trading Tools, Free Learning, Community, About, Contact, Policies |
| `trading-journal` | https://journal.stockmarketguruji.co.in | PWA: home screen with Trading Journal + 4 calculators |
| `trading-course` | https://course.stockmarketguruji.co.in | Options Trading Foundations sales page (Coming soon / waitlist) |
| `telegram-post-maker` | https://sachingrover07.github.io/telegram-post-maker/ | Private tool to post option/stock STUDY posts to 2 Telegram channels |

Clone them side by side in one folder:
```
gh repo clone sachingrover07/stockmarketguruji-website website
gh repo clone sachingrover07/trading-journal
gh repo clone sachingrover07/trading-course
gh repo clone sachingrover07/telegram-post-maker telegram-post-tool
```

Always `git pull --rebase --autostash` before committing. Another Claude session also pushes to
`telegram-post-maker`: never force-push, integrate with its work.

## DNS (GoDaddy) — do not change unless needed
- A `@` → 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
- CNAME `www`, `journal`, `course` → `sachingrover07.github.io`
- Each repo has a `CNAME` file. HTTPS is enforced on all three.
- If a certificate ever gets stuck: remove the custom domain in the repo's Pages settings, add it back, wait, then enforce HTTPS.

## Website (`stockmarketguruji-website`)
- Pages are **generated**: edit `_build/build_site.py`, then run `python _build/build_site.py`.
  It rewrites index, courses, tools, learn, community and contact.
- Hand-edited files: `policies.html`, `assets/site.css`, `assets/site.js` (COURSES, SOCIAL, contact form, animations).
- When CSS/JS changes, bump `?v=` in `build_site.py` (`site.css?v=3`, `site.js?v=3`) and rebuild.
- Logo: `logo.svg`, `logo-icon.svg`; brand badge photo `img/guruji-badge.jpg` (About section).
- Colours: navy #0b2545 / #0b1b33, green #16a34a / #22c55e, blue #1d4ed8.
- Social links: YouTube @stockmarketguruji07 and @sptraderpunjabi, Instagram stockmarketguruji and sptraderpunjabi.
  **No Telegram links anywhere on the site** (owner's request).
- Contact: infocmstech24@gmail.com, Mohali, Punjab 160059.

## Trading journal app (`trading-journal`)
- Single `index.html` + `sw.js` + manifest. Data stays in the visitor's browser (localStorage `tj_trades`, `tj_settings`).
- Routes: `#home`, journal `#add` `#list` `#stats`, calculators `#pos` `#rr` `#opt` `#sip`.
- Lot sizes in `LOTS` (NIFTY 65, BANKNIFTY 30, FINNIFTY 60, MIDCPNIFTY 120, SENSEX 25, BANKEX 30).
  When they change: update `LOTS` **and** bump `LOTS_VER` so saved old values reset.
  SENSEX is 25 from the Jan 2027 contracts (Zerodha, Navia; BSE notice 20260930-58 not read directly). Trades dated up to 31 Dec 2026 still get 20 (`SENSEX_20_TILL`).
  Change index lot sizes in `_build/lots.py` of the website, which also updates this app (see the section of 2 Jan 2027).
- After any change, bump `CACHE` in `sw.js` (`trade-journal-vN`) so installed apps update.

## Course page (`trading-course`)
- `CONFIG` at the bottom: price 499, old price 999, `payLink` empty → buttons open a waitlist email.
- When a payment link exists (Razorpay / course platform), put it in `payLink` and change the wording from waitlist to buy.

## Telegram post tool (`telegram-post-maker`)
- The bot token is **never** in code or on GitHub pages. It lives only in the owner's browser, locked with a PIN,
  and in GitHub **Secrets** for the scheduled workflow. Never ask for the token in chat.
- Scheduled daily poll workflow in `.github/` (cron about 7:17 AM IST; skipped after 9:15).

## Rules (compliance) — important
- The owner is **not SEBI-registered**. Everything is **education only**: no tips, no buy/sell calls,
  no guaranteed returns, no "Investment Advisor" wording, no fake numbers or member counts.
- Keep the risk disclosure on pages. Sample charts must say "Illustrative sample, not real results".
- Payments, logins, KYC and domain purchases are done by the owner, not by Claude.

## Open items
- Real course content (videos, notes, quizzes) does not exist yet; course is "Coming soon" with an email waitlist.
- Phase 2: member login, payments, dashboard. Suggested route: a ready course platform (Graphy / TagMango / Exly),
  linked from the site; owner to choose and do KYC.
- Affiliate option researched: Elearnmarkets (up to 20%), Traders Gurukul (20% + ₹40/lead). Owner to apply.
  If added, the site must say that we earn a commission.
- No admin panel; edits are done through Claude or GitHub.

## Contact form → Telegram
- `assets/site.js` posts the contact form to the Cloudflare Worker `https://smg-inbox.stockmarketguruji.workers.dev` (const INBOX).
- Worker code: `_build/telegram-inbox-worker.js` (paste into the Cloudflare editor to update). Secrets `BOT_TOKEN` (new "SMG Inbox" bot, not the channel bot) and `CHAT_ID` live only in Cloudflare.
- Spam guards: allowed origins only, hidden honeypot field `website`, 5 messages per IP per hour, max 3 links. If the Worker fails, the form falls back to a mailto.

## Journal Premium (access codes)
- Journal is ₹49/month. Calculators stay free. Lock screen in the app; website page `journal.html` (UPI QR + request form with WhatsApp number and UTR → Telegram).
- Codes live in Cloudflare KV (binding `CODES`) on the Worker. The app calls `POST /check {code, device}`; the first phone is linked to the code.
- Owner manages codes by messaging the SMG Inbox bot: /code 1 [note], /renew CODE 1, /off CODE, /reset CODE, /info CODE, /list, /add CODE life.
- Bot webhook is connected by opening `https://smg-inbox.stockmarketguruji.workers.dev/setup` (safe to repeat).
- The old codes.txt + admin.html system is retired (admin.html now only shows the commands).
- Open: refund rule for the journal subscription.

## Local preview
`.claude/launch.json` in the parent folder (one level above the repos):
post-tool 8765, journal 8766, course 8767, website 8768 — each `python -m http.server <port> --directory <folder>`.

## Free stock screener + analysis tools (journal app)
- App views: #scr (screener), #piv (pivot/CPR), #fib, #em (expected move), #atr. Free for everyone.
- Data: `trading-journal/tools/screener_data.py` reads NSE's public end-of-day bhavcopy (sec_bhavdata_full), EQUITY_L names and NIFTY 50/500 lists.
- GitHub Action `trading-journal/.github/workflows/screener-data.yml` runs weekdays 7:15 pm and 10 pm IST (and by hand), keeps ~260 days in `hist.json.gz` and publishes `screener.json` on the branch `screener-data` (one commit, force-replaced each run).
- App reads https://raw.githubusercontent.com/sachingrover07/trading-journal/screener-data/screener.json
- Shown as "end of day, not live, education only". Keep it free; NSE data is not for resale.

## Paper trading terminal (`paper-trading.html`, `hi/paper-trading.html`)
- Full-screen page without the site menu. Edit `_build/paper_trading.html` (page and code) and `_build/paper.py` (titles, Hindi text), then run `build_site.py`. If an English text changes, change it in `PAPER_HI` too; the build stops if one no longer matches.
- Virtual money only (₹1, 5 or 10 lakh). NIFTY 50 shares, and NIFTY / BANKNIFTY / FINNIFTY / MIDCPNIFTY option buying and selling. No futures yet. Trades are kept in the visitor's browser (localStorage `smg_paper`).
- **SEBI rule: education may only use prices at least 30 days old.** `LAG = 31` in `_build/paper_data.py` enforces it. Do not lower it, and never add entry fees or real prizes.
- Data: `_build/paper_data.py` reads NSE's daily files. The Action `.github/workflows/paper-data.yml` runs it on weekdays at 8:45 pm IST and replaces the branch `paper-data` (`raw.json.gz`, `stocks.json`, `fo.json`). The page reads that branch.
- The market runs by itself from 9:15 am to 3:30 pm. **The open, high, low and close of each day are NSE's; the movement between them is simulated** (`path()` in the page), because NSE gives no free minute data. Keep that sentence in the footer. Do not add a market depth table: its numbers would be made up.
- Chart tools: zoom, trend line, horizontal line, box, Fibonacci and indicators (MA, EMA, Bollinger, VWAP, Supertrend, RSI, MACD). Drawings are kept in localStorage `smg_paper_d`, chart settings in `smg_paper_v`. Indicators only draw; never add buy or sell signals to them.
- Paper trading layout: chart, one panel, and a rail of buttons on the right (Chain, Stocks, Order, Positions, Orders, 1 chart, 2 charts, Scalper). `PN` holds the up to three charts; the outlined one (`ac`) is the one whose state is in `sel,n,off,...`. Phones keep one chart and the bottom menu. Design, names and icons are our own: do not copy another broker's logo, text or icons.
- Movement inside a day (`path`, `mkt`): real open, high, low and close; between them simulated with a fast open and close, calm midday, busy and quiet spells, and a part shared by all symbols of the day. Contracts with few trades change price only now and then. Changing it changes the mid-day prices of saved practice.
- Market orders go through `mk`/`fill`: estimated half spread plus slippage. Limits (`st.rl`: daily loss, trades a day, `x` = no spread) block only new trades; an easier limit after trading starts the next day (`st.rn`). `st.b0` set = the date is hidden: show dates only with `dy`/`dE`, never `dR`. The day report (`report`) gives facts only: no judgement, tips or signals.
- Login is compulsory (owner's decision, 23 Dec 2026): without a login the page stays behind the box `#jn` with the Google button (`SMG.login`). The old name and number form is gone. Google does not allow login inside apps such as Instagram: the box asks to open the page in Chrome or Safari.
- Replay: the date under the chart opens a calendar (`cal()`); choosing a day starts a fresh practice account, after a warning if there are trades. Only days from `WARM` to `LAST` can be chosen. `SP` holds the speeds (market minutes per second), the button next to it moves one candle.
- Chart movement follows the usual trading terminal way: drag moves smoothly, wheel or pinch zooms at the pointer, drag the time or price scale to stretch, double-click a scale to reset only that scale, − + ‹ › ↺ appear near the bottom of the chart, crosshair is linked on all charts. `off` and `n` are fractions, not whole candles.
- Paper trading pro tools: basket with payoff (all orders or none), Greeks (Black-Scholes, 6.5% rate, estimates), day P&L chart (`st.cu`, one value a minute), stop loss / target / limit lines that can be dragged. The basket examples are for study: never mark one as recommended.
- Paper trading on a phone: the Scalp tab (`data-view=qs`, layout 2) shows the index chart, the option chart and quick orders together; the strike list is the normal option chain opened as a sheet (`body.pk`). No PCR, support/resistance or "bullish/bearish" labels: they read like signals.
- Intraday positions have keys ending in `~I`: 20% margin for shares, short selling allowed, closed at 3:20 pm. Limit orders are valid for the day.
- Margin is our own estimate (13% of index value less the out-of-the-money gap, at least 9%), not exchange SPAN. Option charges use the rates in `brokerage.html`; when those change, change `fee()` too.
- The share list is fixed at the first run. To refresh it after a NIFTY 50 change, delete `names` from `raw.json.gz` and rebuild from the start.
- Local test: `python _build/paper_data.py paper-data`, then serve the website folder; on localhost the page reads `/paper-data/`.
- Paper trading: the owner asked for the straddle chart and the straddle and strangle basket examples to be removed (23 Dec 2026). Do not add them back.
- Option chain: the owner wants only strikes and prices on the main view, with large strikes and no OI (23 Dec 2026). Greeks stay behind their own button.

## Login with Google and accounts
- Login button on every page, needed only for paper trading and Premium: `assets/account.js` (header button, login box, account page) and `account.html` / `hi/account.html` (made by build_site.py; noindex, no ads, no chat).
- `GID` in `assets/account.js` and in the journal app's `index.html` is the public Google Client ID. While it is empty no login shows anywhere. The Client Secret is never needed: never store it or ask for it.
- Google project: Web client with JavaScript origins for the main site, www and the journal. No redirect URI.
- The Worker keeps accounts in the same KV (`CODES`) and needs the text variable `GOOGLE_CLIENT_ID`. After pasting a new Worker file, open its `/setup` once, or the Telegram buttons do not work.
- Payment: member enters UTR on the account page, the owner finds it in the bank, then taps 1/3/6/12 months or "Payment not found" in Telegram. Bot commands: `/users` (all members; 🟢 = a browser is logged in now, 100 on a page: `/users 2`), `/login` (only 🟢), `/user EMAIL`, `/premium EMAIL 1`, `/stop EMAIL`, `/delete EMAIL`.
- The account button opens a small list (My account, Paper Trading, Trading Journal, Log out) like the top menu tabs. Members cannot delete their account themselves (owner's decision, 23 Dec 2026): they write to the contact email, as the account page and Privacy Policy say, and the owner uses `/delete EMAIL`. Such requests must be carried out.
- Links into the journal (`#add`, `#list`, `#stats`) open the login box first when nobody is logged in; without Premium the member lands on the account page. One login for both (24 Dec 2026): the website and the journal keep the token in their own localStorage and share it through the cookie `smg_login` on `.stockmarketguruji.co.in` (`adopt` / `share` in `assets/account.js` and in the journal's `index.html`; keep the two alike). A login, another account or a log out on one side is taken over by the other when it opens or comes back to the front. On an iPhone, the journal installed on the home screen has its own storage and still needs one login. Log out on the website also opens the journal's `logout.html` in a hidden frame, which ends the login in open journal tabs. Members with an old access code use the small link in the box.
- One account = 2 journal devices, 2 removals in 30 days. The owner removes a device with `/devices EMAIL` in the bot (journal and books, a button for each; does not count in the 2 removals). Old codes still work and can be added to an account. Journal trades: saved in the member's account (D1 table `journal`, `/acc/journal/get|put|off`) so they open on both devices; existing trades are copied only after the member taps Yes, an empty journal starts by itself, and access-code-only members are never uploaded. No Telegram command shows them (the policy says we do not go through them). The app merges trade by trade (`m` = last change, `tj_gone` = deletions).
- Local test: on localhost, localStorage `smg_gid` and `smg_api` override the Client ID and server.

## Top menu
- Tabs and their lists live in `_build/menu.py` (English and Hindi together). The lists open on mouse over, or with the arrow button on phones. SIP is inside Trading Tools; Community, About and Contact are inside More.
- Members with active Premium: `premium()` in `assets/account.js` sends every link to `journal.html` straight to the journal app and hides the payment part of that page. When Premium ends, the plans come back.

## Paper trading saved in the account
- Saving is always on for logged-in members and has no switch or status line on the page (owner's decision, 23 Dec 2026); the footer shows a line only when a save failed. New members are told in the login form (`pn`), older ones in the note `#nb` until they press OK. Someone who refused earlier (`po`) is not saved until they press OK. A member who does not want it writes to us: `/paper EMAIL OFF` deletes the copy. Login form, login box, note and Privacy Policy (EN + HI) must keep saying that practice is saved and our team can see it.
- The owner reads practice in Telegram: `/paper` (list) and `/paper EMAIL`. Members without `pn` are never shown there. Use it for teaching only, never buy or sell advice.
- Server: D1 database bound to the Worker as `DB`, one row for each member (table `paper`, made by opening `/setup`). Routes `/acc/paper/get, put, off`. A save names the version (`rev`) it started from; if another device saved in between, the answer is `newer` with that copy. Without the `DB` binding, or with an older Worker, the page hides this part.
- Page: `cm` and the functions after it in `_build/paper_trading.html`. Saves at most every 45 seconds and only when trades, orders or the day changed, and when the page is left. If two devices went on separately, the member chooses; nothing is replaced silently.
- Free plan limits (checked 23 Dec 2026): 100,000 Worker requests and 100,000 D1 rows written a day, shared with login and the forms.

## Lessons, short home page and step counts (24 Dec 2026)
- Each free lesson has its own page in both languages: texts, quiz and Google titles in `_build/lessons.py` (the first part of a lesson is still in `L` / `LH`). A new lesson needs an entry in `LFILE`, `HI_PAGES`, `L`, `LH` and `LES`; the build stops if the lists do not match. Progress is only in the browser (`smg_les`), see `assets/lessons.js`.
- Home page: `home_top()` in `build_site.py` makes both languages. Keep it short (it was 24 phone screens): new tools go on `tools.html`. The game and the SIP calculator are on their own pages.
- `img/paper-trading.webp` (home page and login box) is a real picture of the terminal with past prices.
- `/stats` in Telegram: daily totals of steps in the D1 table `counts` (made by `/setup`). The website sends only a word (`SMG.count`), once per visit. Never add anything about the visitor; the Privacy Policy says so.

## The 8 online books (books 2 to 8 added 25 Dec 2026)
- `books.html` shows all books (`assets/books.css`, `assets/books.js`). Name, price, topic and one line of each: `_build/books.json`. Free chapter 1 and chapter list: `_build/book_free.json` (book 1), `book_free2.json` to `book_free8.json`. `_build/book.py` makes `book.html` and `book-2.html` to `book-8.html`; all use the same `assets/book.js`. Pictures: `img/book/`, `img/book2/` …; covers: `img/book-cover.webp` (book 1) and `img/books/`.
- **Prices are in two places that must be the same:** `_build/books.json` and `BOOKS` in the Worker. "₹99 to ₹199" is also written in `account.js`, the home page, `menu.py` and the policies.
- Worker: book 1 keeps its old keys (`book`, `b:<sub>`, `qb:<sub>`); book 3 has `book3`, `b3:<sub>`, `qb3:<sub>`. Payment `plan: "book3"`, reading `/acc/book3/read`. Each book has its own 2 devices. Chapter files: book.json has `smgBook: 1`, book3.json has `smgBook: 3`. Bot: `/book`, `/book EMAIL 3`, `/book EMAIL ALL`, `/book EMAIL 3 OFF`.
- **Sales:** `_build/sale.py` holds the prices (combo 799, pack 999, pack in the sale 699), the end time and the sale's name; the Worker has the same numbers (`COMBO`, `PACK`, `SALE`). Both prices are on every page, and a script in the head (class `ny`) shows the right one, so a sale ends by itself. **Winter Sale: the pack for ₹699 till the end of 31 January 2027** (the owner gave no end date; this one was chosen and can change). While it is on, the pack costs less than the combo, so every offer of the combo shows the pack instead, combo.html sends people to the pack, and a cart may cost at most ₹699. By hand: the policies (policies.html and hi2.py), 699/999 in `account.js`, the words "Winter Sale" in `account.js`, `book.js`, `cart.js` and the Worker. To make it longer: `END` and `TILL` in sale.py, `SALE` in the Worker, both policies; Worker first. After a sale, prices must really go back to ₹999, or the struck-out price is no longer true.
- **Winter look:** while a sale is on, `site.js` loads `assets/winter.js`: a box with the offer (home, books, journal, tools; once a day, after 6 seconds; `?sale=1` shows it at once) and the countdown on `pack.html` (`hero()` in `sale.py`, styles at the end of `books.css`). The prices ₹999/₹699, 30% and "31 January" are also written inside `winter.js`: change them for the next sale. Pictures are our own drawings in `img/sale/`. The countdown must always run to the real end.
- **What the books teach:** `_build/benefits.py` (home page, books.html, combo.html, buy box in `book.js`). Only what is really in the books; no promise of profit.
- **The bot works by buttons only** (`/start` puts six at the bottom of the chat): members, codes, books, practice, visits. A button carries `m:` + the screen (see `menu` in the Worker). Every delete or stop asks first; Premium and code renewals carry the old end date, so an old button cannot add months twice. The typed commands still work. After a change to the command list, open `/setup` once.
- Bot: `/book EMAIL` shows a button for each book (open or close); `/book EMAIL 3`, `/book EMAIL ALL OFF` do the same by command.
- **Languages (26 Dec 2026):** English, Hindi and Hinglish. Chapter 1 and the chapter names are ready in all three (`_build/book_lang.json`, Hinglish text → [English, Hindi]); the paid chapters of books 1 to 8 too (`full` in `books.json`), the others only in Hinglish so far. **New Worker first:** the old one ignores `lang` and would save an English file over the Hinglish book. A click on a book (`data-book`) opens the language box (`assets/booklang.js`), and the reader has a tab for each language. Everything around the books stays English.
- A paid chapter in another language: file `{"smgBook": 2, "lang": "en", "ch": […]}` (or `"hi"`) sent to the bot, kept as `book2:en`. This needs the new Worker file. The pages of a chapter must be as many as in Hinglish. When a whole book is ready, add `"full": ["hl","en"]` to it in `books.json` and rebuild: only then may the shop say so. Until then the reader shows Hinglish with a note.
- **Capital letters:** `_build/caps.py` gives headings, menu, buttons and tool names on English pages Capital First Letters. Labels made by `site.js` and `account.js` are written that way by hand.
- **What a buyer sees:** `assets/homebooks.js` (home page, EN and HI), `books.js` (shop), `book.js` (reader) and `combo.js` ask the Worker (`me`) which books the member has: "Read" in place of the price, and no combo offer when it saves nothing. The home page keeps the last answer in the browser (`smg_own`). `account.js` keeps it too, on every page, and hides the combo link in the menu from a member who has all 8 books.
- **Combo:** `combo.html` (`assets/combo.js`), all 8 books in one payment. The price is `COMBO` in `_build/book.py` and in the Worker (both the same), and is written in the home page row (`build_site.py`) and the policies, EN and HI. Payment `plan: "combo"`, kept in `qc:<sub>`; one tap in Telegram opens all 8. It is hidden for members whose missing books cost less than the combo.
- **Going live, in this order:** the Worker first, then book2.json to book8.json to the bot, then the website. The new website on the old Worker cannot sell books 2 to 8.

## Trading: Zero Se Discipline Tak: the paid online book (25 Dec 2026)
- `book.html` (Hinglish, one page for both languages): made by `_build/book.py`, with `assets/book.js` and `assets/book.css`. ₹99 one time, payment by UPI and UTR like the journal, 2 devices of its own, 2 removals in 30 days, no PDF, the buyer's email faintly on each page. No ads and no chat on this page.
- **Never put the paid chapters in this repo: it is public.** Here are only chapter 1 (free) and the chapter list, `_build/book_free.json`. The rest is in the Worker's KV (`book`; the version before it in `book:old`). To change it, the owner sends the file `book.json` to the Telegram bot. The owner keeps the source files (`chapters.mjs`, `lib.mjs`, `make.mjs`).
- Worker: `b:<sub>` = who has the book and on which devices, `/acc/pay` with `plan: "book"`, `/acc/book/read`, `/acc/book/unlink`. Bot: `/book`, `/book EMAIL`, `/book EMAIL OFF`, and the button "Open the book" under a payment. 
- Lot sizes are written in chapters 5, 7, 8 and 9: check them when an exchange changes them.

## Pictures of shared links and what Google reads about the books (27 Dec 2026)
- Every page has its own picture for WhatsApp, Telegram and Facebook: `img/share/<page>.jpg`, Hindi `hi-<page>.jpg`, 1200 x 630. Headings and drawings are in `_build/share.py`. After a new page or heading: `python _build/share.py page` (needs Chrome and Pillow), then `build_site.py`. A page without a picture gets that of the home page (`share_img()`).
- Never write a price in these pictures: apps keep an old picture for weeks.
- The book pages, books.html and combo.html carry schema.org data (`_ldj` in `_build/book.py`), with prices from `books.json` and `sale.py`. No ratings or reviews there unless real ones are shown on the page.

## Punjabi pages (27 Dec 2026)
- `/pa/`: home, `learn.html` and the 9 lessons, in Gurmukhi. Trading words stay in English letters (the owner's rule). `PA_PAGES` in `build_site.py` lists them.
- Home page, menu, footer and risk notice are the Hindi ones, changed text by text by `to_pa()` in `_build/pa_words.py`. **After a changed or new Hindi text there, add the Punjabi one:** the build stops and shows what is missing. Lessons: `_build/pa_lessons.py`; learn page: `_build/pa.py`.
- A link to a page without a Punjabi one opens the Hindi page (`pa_links()`); the books and the combo open in English. The 8 books are not in Punjabi: never say so.
- Scripts: `T(en, hi, pa)`; without a third text a Punjabi page shows English. The Punjabi YouTube and Instagram come first there.
- Pages in three languages show two language buttons (short names on phones). The choice `pa` (`smg_lang`) moves a visitor from the English or Hindi page through `data-pa`.
- Pictures: `python _build/share.py pa`, texts in `PA` in `share.py`.

## School ERP demo (27 Dec 2026)
- `/school-erp/` is a demo of a separate product, with made-up data, running only in the visitor's browser. Not in the menu or the sitemap; noindex. The files are built in the private repo (`npm run build:demo`, then copy `dist-demo/`): never edit them here. To take it down, delete the folder.

## Paper Trading and the stock screener are OFF (31 Dec 2026, owner's decision)
- Why: NSE's data policy (clause 7.4) and website terms do not allow NSE data for virtual trading or simulation, and showing NSE data on a website, end of day too, needs NSE's written permission. Do not bring either back, and do not add an index rate strip, without that permission.
- `paper-trading.html` is now a short noindex page made by `_build/paper_closed.py`. The terminal is kept, not built: `_build/paper.py`, `paper_trading.html`, `paper_data.py`, `img/paper-trading.webp`. The Action "Paper trading data" is disabled; the branch `paper-data` still exists.
- Members' saved practice stays in D1 (table `paper`); the Worker and the Telegram buttons were not changed.
- Also closed the same day: Daily Market Recap (its address shows the same notice), the index PCR data, and the prices that filled Pivot points and ATR stop loss. Those three tools are now calculators only: the visitor types the numbers. No page of the site or the journal app loads NSE prices any more.
- The Action "Screener data" in `trading-journal` is disabled; the branch `screener-data` still exists, and so do `tools/screener_data.py` and `tools/pcr_data.py`. Older sections of these notes describe how all this worked.
- Full backup on the owner's PC: `E:\stockmarketguruji-backup\2026-12-31 Paper Trading + Stock Screener`. To bring them back: revert the removal commit in each repo and enable the Action.

## 21-day discipline challenge (31 Dec 2026)
- `discipline-challenge.html` in EN / HI / PA: texts in `_build/challenge.py`, behaviour in `assets/challenge.js` (raise `?v=` in challenge.py when the script changes).
- One day opens per date; a missed date does not reset. Ticks and notes stay in the browser (localStorage `smg_c21`), nothing is sent.
- No market data, stock names or tips on this page. Linked from the menu (Free Learning), the home page and the lessons page.

## Chart practice game (31 Dec 2026)
- `chart-game.html` in EN / HI / PA: page texts in `_build/chart_game.py`; charts, questions and answers in `assets/chart-game.js` (raise `?v=` in chart_game.py when the script changes).
- Every chart is made up with random numbers; no market data. The next 8 candles go up or down at random on purpose, and no question asks to guess the direction.
- In Node, `require('assets/chart-game.js')(random)` gives `{ q, round }` without the page, to check answers on many charts.
- Best score only in the browser (localStorage `smg_cg`).

## Backup of members (31 Dec 2026)
- Bot button 💾 Backup (or `/backup`): members.csv, payments.csv and backup.json to the owner's chat. Code: `backup()` in the Worker.
- Not in it, on purpose: logins (`s:`), book chapters, and paper/journal trades (the Privacy Policy says we do not go through the journal). The policy names this backup; keep both the same.
- Put back: `wrangler kv bulk put backup-DATE.json --namespace-id <id of CODES> --remote`. This overwrites newer records, so only into an empty or broken store, and first remove rows whose `expiration` is in the past.
- Never put these files in this public repo.

## Longer lessons, About page, fewer pages with ads (1 Jan 2027)
- AdSense refused the site on 31 Dec 2026: "Low value content". Each lesson now has 1,000+ words in all three languages: the extra text is in `_build/more/en.txt`, `hi.txt`, `pa.txt` (simple marks, explained in `_build/more/__init__.py`), the drawings are code in the same file. Change a text in all three languages: the build stops if the blocks do not match.
- `about.html` in three languages: `_build/about.py`. Only facts the owner confirmed; no years of experience or results there unless the owner gives them.
- `NO_ADS` in `build_site.py`: pages with little text carry no AdSense code. The home page must keep it (AdSense checks it).
- After going live, wait until Google has read the new pages (Search Console), then ask for the review in AdSense > Sites.
- Each lesson ends with a box for one book (`LES_BOOK` in `_build/lessons.py`): a book that goes further than the free lesson. Price and name come from `books.json`.
- Book 1 got 20 practice pages on 1 Jan 2027 (68 pages, still 12 chapters). Page counts per chapter: `p` in `book_free.json`; they must match the files in the bot, so send the files first, then publish the site.
- The New Year greeting (gold 2027, `newyear.js`) and the New Year sale part were removed on 2 Jan 2027, the owner asked for it.
- New home page (2 Jan 2027, branch `new-home-page`): only `index.html`, `hi/index.html` and `pa/index.html` have the new design. `_build/home.py` runs last, keeps the `<head>` from `page()` and puts `_build/home.html` in place of the old body. Hindi and Punjabi texts are in `home.py`; styles in `assets/home.css`, risk planner in `assets/planner.js`. All other pages still use `site.css`. To go back: take `"home.py"` out of the list in `build_site.py` and build.
- The new home page shows the small chat button on computers too (`data-chat="small"`, `chat.js`), and while a sale is on, a band under the menu (`band` in `home.py`). The journal's plans (₹399 a year, ₹49 a month) have their own part after the books (`#journal` in `home.html`).

## One lot size file, plan to journal, 2027 holidays (2 Jan 2027)
- **Index lot sizes: only in `_build/lots.py`** (home page planner, brokerage, IV). Change them there, raise nothing else, run `build_site.py`, then `python _build/lots.py ../trading-journal`: it puts the same numbers in the journal and raises `LOTS_VER` and `CACHE`. Lot sizes in the lessons' texts and books are still written by hand.
- The planner's "Save this plan in my journal" link opens the journal with `#add&seg=&sym=&qty=&entry=&sl=`. `planFromLink()` / `usePlan()` in the journal keep the plan in the tab until the login, Premium and PIN are done, then fill the form. Nothing is saved before Save trade. The journal's position size and risk : reward calculators have the same button.
- Holidays: `HOL` and `FINAL_UNTIL` in `build_site.py`, and `HOLIDAYS` in the journal (expiry dates). Every December add the new NSE list in both. 2027: NSE/CMTR/78111 and NSE/FAOP/78112. `/pa/holidays.html` is made from the Hindi page by `HOL_PA` in `pa.py`.
- Journal Reports: "Month by month" (`renderMonths`).
- Google data for the tools and the home page: `auto_ld()` in `build_site.py`.
- New counts `plan` and `tojr` in `/stats`: in the Worker since 2 Jan 2027.

## Cart, pack and yearly Premium (2 Jan 2027)
- **Going live, in this order: the Worker first, then the website and the journal.** The new website on the old Worker cannot sell a cart or the pack.
- **Yearly Premium ₹399** (was ₹588): `PRICE` in the Worker, `plans` in `assets/account.js`, `YEAR` in `_build/sale.py`, and the words in `build_site.py`, `hi2.py` and the journal's lock screen.
- **Pack ₹999** (`pack.html`, `assets/combo.js` with `plan: "pack"`): all 8 books and 12 months of Premium. `PACK` in the Worker and in `sale.py`; also written in the policies, `account.js`, `build_site.py` and `hi2.py`. In a payment: `book: "all", months: 12`. It must cost less than the combo and a year together: the build stops if not (a combo sale at ₹599 would need a lower pack price).
- **Cart** (`cart.html`, `assets/cart.js`): kept in the browser (`smg_cart`), paid with `/acc/pay` `{plan: "cart", books: [1, 7]}`. In a payment: `book: "cart", books: [...]`; every book in it gets the payment in its `qb` key, so each book page shows it as waiting. One tap in Telegram opens them all. A cart that costs more than the combo is refused, and the page offers the combo.
- **Reminder to renew** (2 Jan 2027): in the last 7 days of Premium a box asks the member to renew, on every second day at most and 4 times in all, on the website (home, books, journal, tools) and in the journal app together: both count in the cookie `smg_renew`. `renew()` in `assets/account.js`, `renewAsk()` in the journal's `index.html`; keep them the same. Not while a payment is being checked. The sale box stays away from that member in these days. The button opens `account.html#renew`.
