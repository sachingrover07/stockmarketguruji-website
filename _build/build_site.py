"""Builds the Stock Market Guru Ji website pages.

Run from anywhere:  python _build/build_site.py
It rewrites index.html, courses.html, tools.html, learn.html, community.html and contact.html
in the website folder. policies.html, assets/site.css and assets/site.js are edited by hand.
Course cards come from COURSES in assets/site.js.
Folders starting with "_" are not published by GitHub Pages, so this file stays private to the repo.
"""
import os, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = "https://journal.stockmarketguruji.co.in/"
ICO = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='8' fill='%230b2545'/><rect x='7' y='17' width='4.5' height='8' rx='1.2' fill='%2322c55e'/><rect x='13.75' y='12' width='4.5' height='10' rx='1.2' fill='%2322c55e'/><rect x='20.5' y='7' width='4.5' height='9' rx='1.2' fill='%2322c55e'/></svg>"
MARK = '<span class="lm"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5.6 9v11M12 6v12M18.4 3v10" stroke="#22c55e" stroke-width="1.4" stroke-linecap="round"/><rect x="3.9" y="12" width="3.4" height="6" rx=".9" fill="#22c55e"/><rect x="10.3" y="8.5" width="3.4" height="7.5" rx=".9" fill="#22c55e"/><rect x="16.7" y="5" width="3.4" height="6.5" rx=".9" fill="#22c55e"/></svg></span><span class="wm">STOCK MARKET <b>GURU JI</b></span>'
TICK = '<svg class="i" viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"/></svg>'
I = {
 "cap": '<svg class="i" viewBox="0 0 24 24"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/></svg>',
 "tool": '<svg class="i" viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/></svg>',
 "book": '<svg class="i" viewBox="0 0 24 24"><path d="M4 5a2 2 0 012-2h13v16H6a2 2 0 00-2 2z"/><path d="M4 19V5M8 7h7"/></svg>',
 "users": '<svg class="i" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14c2.8 0 5 2.2 5 5"/></svg>',
 "journal": '<svg class="i" viewBox="0 0 24 24"><path d="M5 4h11l3 3v13H5z"/><path d="M9 12h6M9 16h6M9 8h3"/></svg>',
 "target": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
 "scale": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3v18M5 7h14M7 7l-3 7a3 3 0 006 0zM17 7l-3 7a3 3 0 006 0z"/></svg>',
 "chart": '<svg class="i" viewBox="0 0 24 24"><path d="M4 20V4M4 20h16"/><path d="M7 15l4-4 3 3 5-6"/></svg>',
 "grow": '<svg class="i" viewBox="0 0 24 24"><path d="M3 17l6-6 4 4 8-9"/><path d="M15 6h6v6"/></svg>',
 "search": '<svg class="i" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5"/></svg>',
 "bars": '<svg class="i" viewBox="0 0 24 24"><path d="M5 20v-6M10 20V9M15 20v-9M20 20V5"/></svg>',
 "mail": '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "pin": '<svg class="i" viewBox="0 0 24 24"><path d="M12 21s-7-6.3-7-11.5a7 7 0 0114 0C19 14.7 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "clock": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
 "shield": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/></svg>',
 "dot": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.5"/></svg>',
}
NAV = [("index.html", "Home"), ("courses.html", "Courses"), ("sip.html", "SIP Calculator"), ("tools.html", "Trading Tools"),
       ("journal.html", "Trading Journal"), ("learn.html", "Free Learning"),
       ("community.html", "Community"), ("index.html#about", "About"), ("contact.html", "Contact")]
RISK = '''<section style="padding-top:20px;padding-bottom:64px"><div class="wrap"><div class="risk"><svg class="i" viewBox="0 0 24 24"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18v.5"/></svg>
<div><b>Risk disclosure.</b> Stock Market Guru Ji is not registered with SEBI as an investment adviser or research analyst. All content on this website and our channels is for educational purposes only and is not a recommendation to buy, sell or hold any security. Trading in securities and derivatives involves substantial risk of loss; according to a SEBI study, about 9 out of 10 individual traders in equity F&amp;O incurred net losses. Please consult a SEBI-registered adviser before investing.</div></div></div></section>'''

def page(fname, title, desc, body, active):
    links = "".join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if t == active else ""}>{t}</a>' for h, t in NAV)
    canon = "https://stockmarketguruji.co.in/" + ("" if fname == "index.html" else fname)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0b1b33">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://stockmarketguruji.co.in/img/guruji-badge.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{ICO}">
<link rel="stylesheet" href="assets/site.css?v=15">
<title>{title}</title>
</head>
<body>

<nav>
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Stock Market Guru Ji home">{MARK}</a>
    <div class="links" id="links">{links}</div>
    <button id="menuBtn" aria-label="Open menu"><svg class="i" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  </div>
</nav>
{body}
{RISK}
<footer>
  <div class="wrap">
    <div class="cols">
      <div><a class="brand" href="index.html" aria-label="Stock Market Guru Ji home">{MARK}</a>Learn · Trade · Grow<br>Stock market education for a better tomorrow.</div>
      <div><h4>Learn</h4><a href="courses.html">Courses</a><a href="sip.html">SIP calculator</a><a href="tools.html">Trading tools</a><a href="journal.html">Trading journal</a><a href="learn.html">Free learning</a><a href="community.html">Community</a></div>
      <div><h4>Legal</h4><a href="policies.html#terms">Terms of Use</a><a href="policies.html#privacy">Privacy Policy</a><a href="policies.html#refund">Refund Policy</a><a href="policies.html#disclaimer">Disclaimer</a></div>
      <div><h4>Connect</h4><a href="contact.html">Contact us</a><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a><a href="https://www.youtube.com/@stockmarketguruji07">YouTube</a><a href="https://www.instagram.com/stockmarketguruji/">Instagram</a></div>
    </div>
    <div class="legal">© <span id="yr"></span> Stock Market Guru Ji, a brand of CMS Tech Services, Mohali. All rights reserved. For educational purposes only. Not investment advice.</div>
  </div>
</footer>
<script src="assets/site.js?v=15"></script>
</body>
</html>
'''
    open(os.path.join(OUT, fname), "w", encoding="utf-8", newline="\n").write(html)

def phead(kicker, h1, p, crumb):
    return f'''<header class="phead"><span class="bgblob" style="background:#22c55e;bottom:-300px;left:-200px;opacity:.18"></span><div class="wrap intro" style="position:relative">
  <div class="crumbs"><a href="index.html">Home</a> / {crumb}</div><div class="kicker">{kicker}</div><h1>{h1}</h1><p>{p}</p></div></header>'''

def card(icon, cls, h, p, link, label, badge=""):
    return f'<div class="card"><div class="ico {cls}">{I[icon]}</div><h3>{h}{badge}</h3><p>{p}</p><a class="more" href="{link}">{label} →</a></div>'

SIPCALC = f'''<section class="wealth" id="sip-calculator">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Free SIP calculators</div><h2>See how small savings can grow</h2><p>Monthly SIP, one-time lump sum or a step-up SIP that grows every year. Move the sliders and watch it change.</p></div>
    <div class="cx" data-sipcalc>
      <div class="cx-tabs" role="tablist"><button data-m="sip" class="on" role="tab">SIP</button><button data-m="lump" role="tab">Lump sum</button><button data-m="step" role="tab">Step-up SIP</button></div>
      <div class="cx-grid">
        <div>
          <div class="cx-f" data-f="amt"><div class="cx-fl"><label for="cx-amt">Monthly investment</label><span class="cx-box">₹<input id="cx-amt" inputmode="decimal" value="5,000" aria-label="Monthly investment"><span></span></span></div><input type="range" min="500" max="100000" step="500" value="5,000" aria-label="Monthly investment"></div>
          <div class="cx-f" data-f="step" hidden><div class="cx-fl"><label for="cx-step">Step-up every year</label><span class="cx-box"><input id="cx-step" inputmode="decimal" value="10" aria-label="Step-up every year"><span>%</span></span></div><input type="range" min="0" max="50" step="1" value="10" aria-label="Step-up every year"></div>
          <div class="cx-f" data-f="rate"><div class="cx-fl"><label for="cx-rate">Expected return a year</label><span class="cx-box"><input id="cx-rate" inputmode="decimal" value="12" aria-label="Expected return a year"><span>%</span></span></div><input type="range" min="1" max="30" step="0.5" value="12" aria-label="Expected return a year"></div>
          <div class="cx-f" data-f="yrs"><div class="cx-fl"><label for="cx-yrs">Time period</label><span class="cx-box"><input id="cx-yrs" inputmode="decimal" value="10" aria-label="Time period"><span> yrs</span></span></div><input type="range" min="1" max="40" step="1" value="10" aria-label="Time period"></div>
        </div>
        <div class="cx-res" aria-live="polite">
          <div class="cx-top">
            <svg class="cx-donut" viewBox="0 0 132 132" aria-hidden="true"><circle class="a" cx="66" cy="66" r="50"/><circle class="b" cx="66" cy="66" r="50" stroke-dasharray="0 400"/></svg>
            <div class="cx-total"><small>Estimated value</small><b>₹0</b><em></em></div>
          </div>
          <div class="cx-stats"><div><i style="background:#1d4ed8"></i>Invested<b data-o="inv"></b></div><div><i style="background:#22c55e"></i>Est. returns<b data-o="gain"></b></div><div>Total value<b data-o="tot"></b></div></div>
          <p class="cx-extra"></p>
          <svg class="cx-bars" viewBox="0 0 300 120" preserveAspectRatio="none" role="img" aria-label="Value at the end of each year"></svg>
          <div class="cx-cap"><span>Year 1</span><span>Year 10</span></div>
        </div>
      </div>
      <div class="cx-foot"><p class="cx-note">Illustration only. Returns are assumed, not promised; real market returns go up and down and can be negative. Not investment advice.</p><a class="btn primary cx-open" href="{J}#sip">Open full calculator with yearly table →</a></div>
    </div>
  </div>
</section>'''

# ---------------- HOME ----------------
home = f'''
<header class="hero dark" style="position:relative;overflow:hidden">
  <span class="bgblob" style="background:#2563eb;top:-260px;right:-160px;opacity:.25"></span><span class="bgblob" style="background:#22c55e;bottom:-300px;left:-200px;animation-delay:-6s;opacity:.18"></span>
  <div class="wrap" style="position:relative">
    <div class="intro">
      <span class="tag">STOCK MARKET GURU JI</span>
      <h1>Learn. Analyze.<br>Connect. <em>Grow.</em></h1>
      <p class="lead">Build your trading knowledge with practical courses, useful tools and a community of learners. Education first: no tips, no shortcuts.</p>
      <div class="ctas"><a class="btn go" href="courses.html">Explore courses</a><a class="btn line" href="tools.html">Explore tools</a></div>
      <div class="points"><span>{TICK}Beginner friendly</span><span>{TICK}Risk-first approach</span><span>{TICK}Hindi &amp; Punjabi</span></div>
    </div>
    <div class="panel float" aria-hidden="true">
      <div class="ph"><b>Trading Journal</b><span>This month</span></div>
      <div class="big"><span data-count="12.4" data-pre="+" data-suf="R">+12.4R</span></div>
      <svg class="ch" viewBox="0 0 320 120"><defs><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16a34a" stop-opacity=".22"/><stop offset="1" stop-color="#16a34a" stop-opacity="0"/></linearGradient></defs>
        <path d="M0 100 L32 94 L64 98 L96 80 L128 84 L160 62 L192 68 L224 46 L256 52 L288 30 L320 22 L320 120 L0 120Z" fill="url(#gg)" class="fadein"/>
        <path d="M0 100 L32 94 L64 98 L96 80 L128 84 L160 62 L192 68 L224 46 L256 52 L288 30 L320 22" fill="none" stroke="#16a34a" stroke-width="2.5" stroke-linejoin="round" class="draw"/><circle class="dot" cx="320" cy="22" r="4" fill="#16a34a"/><circle cx="320" cy="22" r="3.5" fill="#16a34a" class="fadein" style="animation-delay:2.4s"/></svg>
      <div class="kpis"><div>Win rate<b>54%</b></div><div>Avg R:R<b>1 : 2.1</b></div><div>Risk / trade<b>1%</b></div></div>
      <div class="note">Illustrative sample, not real results</div>
    </div>
  </div>
</header>

{SIPCALC}

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">Our learning ecosystem</div><h2>Everything you need to learn the market</h2><p>Start free, learn step by step and grow with a community of learners.</p></div>
    <div class="eco">
      <a href="courses.html"><div class="card"><div class="ico">{I["cap"]}</div><h3>Courses</h3><p>Structured lessons from the basics to options and risk management.</p><span class="go-l">Learn skills →</span></div></a>
      <a href="tools.html"><div class="card"><div class="ico g">{I["tool"]}</div><h3>Trading Tools</h3><p>Free journal and calculators to plan every trade before you take it.</p><span class="go-l">Analyze trades →</span></div></a>
      <a href="learn.html"><div class="card"><div class="ico a">{I["book"]}</div><h3>Free Learning</h3><p>Short, simple lessons on the concepts every trader must know.</p><span class="go-l">Start reading →</span></div></a>
      <a href="community.html"><div class="card"><div class="ico">{I["users"]}</div><h3>Community</h3><p>Daily learning videos and posts in Hindi and Punjabi.</p><span class="go-l">Connect →</span></div></a>
    </div>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">Featured courses</div><h2>Learn in a structured way</h2><p>Our first course is launching soon. Join the waitlist to hear first.</p></div>
    <div class="courses" data-courses="short"></div>
    <p style="margin:26px 0 0"><a class="btn ghost" href="courses.html">See all courses →</a></p>
  </div>
</section>

<section id="tools">
  <div class="wrap">
    <div class="sh"><div class="kicker">Popular trading tools</div><h2>Plan every trade before you take it</h2><p>Free calculators, a stock screener and analysis tools with no sign-up, and a Premium journal.</p></div>
    <div class="grid3">
      {card("journal","g","Trading Journal","Log every trade and see your P&amp;L, win rate, equity curve and the mistakes that cost you the most.","journal.html","See plans",'<span class="badge prem">PREMIUM · ₹49/mo</span>')}
      {card("target","","Position Size Calculator","Enter your capital and stop loss to find the right quantity, so no single trade risks more than you planned.",J+"#pos","Open the calculator",'<span class="badge">FREE</span>')}
      {card("scale","a","Risk : Reward &amp; Option P&amp;L","See exactly what you stand to gain or lose at your target and stop before you enter a trade.",J+"#rr","Open the calculator",'<span class="badge">FREE</span>')}
      {card("search","g","Stock Screener","Find NSE stocks near their 52-week high, 20-day breakouts, volume spikes, RSI extremes and more. End-of-day data.",J+"#scr","Open the screener",'<span class="badge">FREE · NEW</span>')}
      {card("target","a","Pivot Points &amp; CPR","Today's support, resistance and Central Pivot Range from yesterday's prices, in one tap.",J+"#piv","Open the tool",'<span class="badge">FREE · NEW</span>')}
      {card("chart","","Fibonacci, Expected Move &amp; ATR","Retracement levels, the likely range by expiry from IV, and a volatility-based stop loss.","tools.html","See all tools",'<span class="badge">FREE · NEW</span>')}
    </div>
    <p style="margin:26px 0 0"><a class="btn ghost" href="tools.html">Open the Tools Center →</a></p>
  </div>
</section>

<section class="soft">
  <div class="wrap">
    <div class="sh"><div class="kicker">Free learning</div><h2>Latest market education</h2><p>Short lessons you can read in a few minutes.</p></div>
    <div class="grid3">
      {card("cap","","Call and put options, simply explained","What an option really is, who pays the premium and where the risk sits.","learn.html#l-options","Read the lesson")}
      {card("target","g","Position sizing: the 1% rule","How to work out your quantity so one bad trade never hurts your account.","learn.html#l-sizing","Read the lesson")}
      {card("chart","a","How to read a candlestick","Open, high, low and close, and what the body and wicks tell you.","learn.html#l-candles","Read the lesson")}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sh c"><div class="kicker">How to start</div><h2>A simple path for new traders</h2></div>
    <div class="steps">
      <div><h3>Learn the basics</h3><p>Start with our free lessons and daily videos on YouTube and Instagram.</p></div>
      <div><h3>Build your foundation</h3><p>Work through a course one module at a time.</p></div>
      <div><h3>Practise on paper</h3><p>Paper-trade first and record every trade in the journal.</p></div>
      <div><h3>Start small</h3><p>Go live with small capital, fixed risk and your own written rules.</p></div>
    </div>
  </div>
</section>

<section id="community" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Join our trading community</div><h2>Learn with us every day</h2><p>Free concepts, chart studies and market education in Hindi and Punjabi.</p></div>
    <div class="soc" data-social></div>
  </div>
</section>

<section id="about">
  <div class="wrap about">
    <div class="badge-wrap"><img class="badge-img" src="img/guruji-badge.jpg" width="1536" height="1024" alt="Stock Market Guru Ji: Learn, Trade, Grow. Stock market education for a better tomorrow." loading="lazy" decoding="async"></div>
    <div>
      <div class="kicker">About us</div>
      <h2>Trading is a skill. Learn it with clarity, discipline and confidence.</h2>
      <p>Stock Market Guru Ji is a stock market education platform dedicated to helping beginners and traders understand the financial markets.</p>
      <p>We simplify complex concepts like options trading, technical analysis, chart reading and risk management into practical, easy-to-understand lessons.</p>
      <p>Our goal is not to make you dependent on trading calls. It's to help you develop the knowledge, discipline and confidence to make your own informed trading decisions.</p>
      <h3 class="ab-h">What we believe</h3>
      <div class="vals">
        <div><b>Clarity</b><span>Complex market concepts explained in simple language.</span></div>
        <div><b>Discipline</b><span>Smart trading habits, proper rules and risk management come first.</span></div>
        <div><b>Transparency</b><span>Honest education, realistic expectations and no guaranteed-profit claims.</span></div>
      </div>
      <div class="mission"><span>Our mission</span>To make stock market education simple, practical and accessible so that every learner can develop a better understanding of the market.</div>
      <p class="motto">Learn the market. Respect the risk. Trade with discipline.</p>
    </div>
  </div>
</section>

<section id="faq" class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">FAQ</div><h2>Frequently asked questions</h2></div>
    <div class="faq">
      <details><summary>Do you provide stock tips or trading calls?</summary><p>No. Our courses, lessons and tools are for education only. We do not recommend buying or selling any security.</p></details>
      <details><summary>I am a complete beginner. Is this for me?</summary><p>Yes. Start with the free lessons and tools, then move to a course when you are ready.</p></details>
      <details><summary>Are the tools really free?</summary><p>Yes. There is no sign-up and no fee. Your data is saved only on your own device.</p></details>
      <details><summary>When will the courses launch?</summary><p>Options Trading Foundations is launching first. Join the waitlist on the course page and we will email you when enrollment opens.</p></details>
      <details><summary>What language are the lessons in?</summary><p>Simple Hindi with English trading terms. We also share learning content in Punjabi.</p></details>
      <details><summary>Can I get a refund?</summary><p>Yes, within 7 days under the conditions in our <a href="policies.html#refund" style="color:var(--blue)">Refund Policy</a>.</p></details>
    </div>
  </div>
</section>

<section style="padding-bottom:40px">
  <div class="wrap"><div class="cta">
    <h2>Start learning the right way</h2>
    <p>Build your foundation, protect your capital and trade with a plan.</p>
    <div class="ctas" style="justify-content:center"><a class="btn primary" href="courses.html">Explore courses</a><a class="btn ghost" href="learn.html">Start free lessons</a></div>
  </div></div>
</section>'''
page("index.html", "Stock Market Guru Ji | Learn. Analyze. Connect. Grow.",
     "Stock Market Guru Ji: stock market and options education, free trading tools, free lessons and a learning community. Education only, no investment advice.", home, "Home")

# ---------------- COURSES ----------------
courses = phead("Courses", "Courses that build real skill", "Step-by-step courses in simple Hindi, from your first trade to options and risk management. Education only.", "Courses") + f'''
<section>
  <div class="wrap">
    <div class="courses" data-courses="full"></div>
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Every course includes</div><h2>Built for learning, not for tips</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">{I["cap"]}</div><h3>Video lessons</h3><p>Recorded, lesson-wise chapters you can watch at your own pace.</p></div>
      <div class="card"><div class="ico g">{I["book"]}</div><h3>Notes &amp; resources</h3><p>PDF notes and cheat sheets to revise the key ideas.</p></div>
      <div class="card"><div class="ico a">{I["target"]}</div><h3>Practice &amp; quizzes</h3><p>Short quizzes and paper-trading exercises after each module.</p></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap faq">
    <div class="sh c"><div class="kicker">Questions</div><h2>About our courses</h2></div>
    <details><summary>When will the courses open?</summary><p>Options Trading Foundations launches first. The other courses are being prepared. Tap "Notify me" on any course and we will email you when it opens.</p></details>
    <details><summary>Do I need any experience?</summary><p>No. Stock Market for Beginners starts from zero. The options course explains the basics before moving on.</p></details>
    <details><summary>Will you tell me which stocks to buy?</summary><p>No. We teach concepts, risk management and how to build your own plan. We do not give buy or sell recommendations.</p></details>
  </div>
</section>'''
page("courses.html", "Courses | Stock Market Guru Ji", "Stock market, options, technical analysis and risk management courses in simple Hindi. Education only.", courses, "Courses")

# ---------------- SIP CALCULATOR ----------------
def faq(q, a): return f'<details><summary>{q}</summary><p>{a}</p></details>'
sip = phead("SIP Calculator", "SIP, Lump Sum &amp; Step-up SIP calculator", "See how a monthly SIP, a one-time investment or a SIP that grows every year could add up over time. Free, no sign-up.", "SIP Calculator") + SIPCALC + f"""
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">Three calculators</div><h2>Which one should I use?</h2></div>
    <div class="grid3">
      {card("grow","","SIP","You invest the same amount every month, for example ₹5,000. Good for building a habit from your monthly income.",J+"#sip","Full SIP calculator")}
      {card("grow","a","Lump sum","You invest one amount once, for example ₹1,00,000, and leave it to grow. Also shows how long it takes to double.",J+"#lump","Full lump sum calculator")}
      {card("grow","g","Step-up SIP","Your SIP goes up every year, for example by 10% as your salary rises. Usually builds much more than a fixed SIP.",J+"#step","Full step-up calculator")}
    </div>
  </div>
</section>
<section class="soft">
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">Good to know</div><h2>Questions about these calculators</h2></div>
    <div class="faq">
      {faq("How is the value worked out?", "Each monthly SIP is added at the start of the month and grows at the monthly rate that equals your yearly return. For example, 12% a year is about 0.95% a month. Some other calculators simply divide by 12 (1% a month), so they show slightly higher numbers.")}
      {faq("Is the return guaranteed?", "No. The return you enter is only an assumption. Real market returns change every year and can be negative. Use the result to understand the idea of compounding, not as a promise. This is not investment advice.")}
      {faq("What return should I enter?", "That depends on where you invest. It is safer to try a lower number too, and to compare. The full calculator in our app also shows what you get at half the return.")}
      {faq("Are taxes and charges included?", "No. Fund expenses, brokerage and taxes are not included, so the real amount you receive will be lower.")}
    </div>
  </div>
</section>"""
page("sip.html", "SIP, Lump Sum & Step-up SIP Calculator | Stock Market Guru Ji", "Free SIP, lump sum and step-up SIP calculator with sliders, chart and year-by-year growth. Illustration only, not investment advice.", sip, "SIP Calculator")

# ---------------- TRADING JOURNAL (PREMIUM) ----------------
journal = phead("Trading Journal · Premium", "Your trading journal, on your phone", "Log every trade and learn from your own numbers: P&amp;L, win rate, equity curve, calendar and the mistakes that cost you the most.", "Trading Journal") + f"""
<section>
  <div class="wrap">
    <div class="two" style="align-items:center">
      <div>
        <div class="kicker">What you get</div><h2>Know what is really working</h2>
        <ul class="ticks">
          <li>{TICK}<span>Add a trade in seconds: symbol, quantity, entry, exit, stop loss and charges</span></li>
          <li>{TICK}<span>Tag your setup and your mindset, and add notes</span></li>
          <li>{TICK}<span>Reports: net P&amp;L, win rate, profit factor, average R and an equity curve</span></li>
          <li>{TICK}<span>Monthly P&amp;L calendar, and P&amp;L by setup and by mindset</span></li>
          <li>{TICK}<span>Works offline and installs like an app. Your trades stay on your own phone</span></li>
          <li>{TICK}<span>Optional PIN lock, so nobody else can open your journal</span></li>
          <li>{TICK}<span>Backup to a CSV file any time</span></li>
        </ul>
      </div>
      <div class="card price-card">
        <div class="kicker">Premium</div>
        <div class="price"><b>₹49</b> <span>/ month</span></div>
        <p>Full Trading Journal with all reports. The calculators stay free for everyone.</p>
        <a class="btn go" href="#pay">Get access · ₹49/month</a>
        <p class="member-link">Already a member? <a href="{J}#add">Open the journal →</a></p>
      </div>
    </div>
  </div>
</section>
<section class="soft" id="your-data">
  <div class="wrap">
    <div class="sh"><div class="kicker">Your data</div><h2>Your trades stay on your phone</h2>
      <p>The journal saves your trades inside your own phone's browser. They are never sent to our server or to anyone else.</p></div>
    <div class="grid3">
      <div class="card"><div class="ico">🔒</div><h3>100% private</h3><p>Only you can see your trades. Not even we can see them.</p></div>
      <div class="card"><div class="ico g">📶</div><h3>Works offline</h3><p>Add and check trades without internet, even in a weak network.</p></div>
      <div class="card"><div class="ico a">⚡</div><h3>Fast and simple</h3><p>No sign-up and no password to remember. Add an optional PIN lock if you like.</p></div>
    </div>
    <div class="backup-box">
      <h3>⚠️ Keep a backup of your trades</h3>
      <p>Because your trades live only on your phone, they can be lost if you:</p>
      <ul>
        <li>clear your browser's data or "site data"</li>
        <li>uninstall the app or the browser</li>
        <li>change your phone</li>
        <li>open the journal in a different browser (it will look empty there)</li>
      </ul>
      <p><b>Easy fix:</b> in the journal, tap <b>Download backup (CSV)</b> once a week. The file is saved on your phone; you can also keep a copy on Google Drive or WhatsApp yourself.</p>
      <p><b>New phone?</b> Download a backup on the old phone, ask us to move your code, then tap <b>Restore backup</b> on the new phone. All your trades come back.</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">How it works</div><h2>Three simple steps</h2></div>
    <div class="grid3">
      <div class="card"><div class="ico">1</div><h3>Pay ₹49</h3><p>Scan our UPI QR below with GPay, PhonePe, Paytm or any UPI app.</p></div>
      <div class="card"><div class="ico g">2</div><h3>Send the form</h3><p>Fill in your name, WhatsApp number and the 12-digit UTR (transaction) number from your UPI app.</p></div>
      <div class="card"><div class="ico a">3</div><h3>Unlock</h3><p>We check the payment and send your access code on WhatsApp, usually within 24 hours. Enter it in the journal and start.</p></div>
    </div>
  </div>

  <div class="wrap paygrid" id="pay">
    <div class="card qrcard">
      <div class="kicker">Step 1 · Pay ₹49</div>
      <img src="img/upi-qr.jpg" width="537" height="546" alt="UPI QR code for paying Stock Market Guru Ji">
      <div class="apps" aria-label="Pay with any UPI app"><img src="img/pay/gpay.svg" alt="Google Pay"><img src="img/pay/phonepe.svg" alt="PhonePe"><img src="img/pay/paytm.svg" alt="Paytm"><img src="img/pay/upi.svg" alt="UPI"></div><div class="apps-sub">and any other UPI app</div>
      <a class="btn ghost" href="img/upi-qr.jpg" download="stockmarketguruji-upi-qr.jpg">Download QR</a>
    </div>
    <div class="payhow">
      <h3>How to pay</h3>
      <ol>
        <li><b>On a computer:</b> scan this QR with your phone's UPI app.</li>
        <li><b>On your phone:</b> tap <b>Download QR</b>, open your UPI app, tap <b>Scan</b> and choose the QR from your gallery.</li>
        <li>Enter the amount for your plan (₹49 for one month) and pay.</li>
        <li>Check that the name shown in your UPI app is ours before you pay.</li>
        <li>Copy the <b>12-digit UTR / transaction number</b> from the payment details, then fill in the form below.</li>
      </ol>
      <p class="paynote">Pay only through this QR. We will never ask for your UPI PIN, OTP or card details.</p>
    </div>
  </div>
  <div class="wrap" id="get" style="max-width:620px;margin-top:40px;scroll-margin-top:90px">
    <form class="form card" id="accessForm" data-inbox data-wa data-topic="Trading Journal access (₹49/month)">
      <div class="kicker">Step 2 · Send the form</div><h3 style="margin:0;color:var(--navy)">Request your access code</h3>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>WhatsApp number<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="[+0-9 ()-]{10,16}" placeholder="we send your code here on WhatsApp"></label>
      <label>Your email (optional)<input name="email" type="email" autocomplete="email"></label>
      <label>UTR / transaction number<input name="utr" inputmode="numeric" maxlength="22" placeholder="12-digit number from your UPI app"></label>
      <label>Plan<select name="plan"><option>1 month · ₹49</option><option>3 months · ₹147</option><option>6 months · ₹294</option><option>12 months · ₹588</option></select></label>
      <label>Anything else? (optional)<textarea name="message" rows="3" placeholder="For example: renewing my code"></textarea></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn go" type="submit" style="justify-content:center;cursor:pointer">Send request</button>
      <p class="cf-status" role="status"></p>
      <small>We check your payment and send your access code on WhatsApp, usually within 24 hours. Payments are non-refundable (<a href="policies.html#refund">Refund Policy</a>). Not paid yet? You can still send the form and we will help.</small>
    </form>
  </div>
</section>
<section>
  <div class="wrap" style="max-width:820px">
    <div class="sh"><div class="kicker">Questions</div><h2>Before you subscribe</h2></div>
    <div class="faq">
      {faq("Where are my trades stored?", "Only on your own phone or computer, in the browser. We do not see your trades. Download a backup (CSV) before you change your phone or clear your browser.")}
      {faq("What happens after one month?", "The journal locks again until you renew. Your trades are not deleted: they stay on your phone, and you can still download them as a backup. Renew and your code works again.")}
      {faq("Can I use one code on two devices?", "The code is for you only. Please do not share it. Each device keeps its own trades, so use one main device for your journal.")}
      {faq("Are the calculators free?", "Yes. The position size, risk : reward, option P&amp;L and SIP calculators are free for everyone.")}
      {faq("Can I lock the journal with a PIN?", "Yes. In the journal, open Backup &amp; settings and set a 4 to 6 digit PIN. The journal then asks for it every time you open it. Forgot your PIN? Tap Forgot PIN and enter your access code to remove it; your trades stay safe. The free calculators never need a PIN.")}
      {faq("Can I get a refund?", "No. Payments for Trading Journal Premium are non-refundable, so please read the features above before you pay. Your access simply ends on its last date unless you renew; nothing renews automatically. If your code does not work because of a problem on our side, contact us and we will fix it. See our <a href=\"policies.html#refund\">Refund Policy</a>.")}
    {faq("Does the journal tell me what to trade?", "No. It is a record-keeping and review tool only. It does not give tips or recommend any trade.")}
    </div>
  </div>
</section>"""
page("journal.html", "Trading Journal (Premium) | Stock Market Guru Ji", "A trading journal on your phone: log trades, see P&L, win rate, equity curve and a mistakes report. Premium at ₹49 a month.", journal, "Trading Journal")

# ---------------- TOOLS ----------------
def tool(icon, cls, name, desc, link, steps, chip='<span class="chip free">Free</span>'):
    ol = "".join(f"<li>{s}</li>" for s in steps)
    btn = f'<a class="btn primary sm" href="{link}">Open tool</a>' if link else ""
    return f'''<div class="card tool"><div class="ico {cls}">{I[icon]}</div><h3>{name}</h3><p>{desc}</p>
<div class="acts">{chip}{btn}</div><details class="how"><summary>How to use</summary><ol>{ol}</ol></details></div>'''

tools = phead("Trading Tools Center", "Free tools to plan every trade", "Calculators, a free stock screener, pivot points, Fibonacci, expected move and ATR stop loss. They work on your phone, with no sign-up.", "Trading Tools") + f'''
<section>
  <div class="wrap">
    <div class="tgroup"><h2>Calculators</h2><p>Know your risk before you enter.</p>
      <div class="grid3">
        {tool("target","","Position Size Calculator","Find the right quantity so a single trade never risks more than you planned.",J+"#pos",["Enter your capital and the % you are willing to risk (for example 1%).","Enter your entry price and stop loss.","Choose the index (NIFTY, BANKNIFTY, SENSEX...) and the lot size fills in. For stocks choose Stock / other. The tool shows your quantity, lots and the loss if the stop is hit."])}
        {tool("scale","a","Risk : Reward Calculator","See your potential loss and gain, and your risk : reward ratio, before you trade.",J+"#rr",["Choose the index and number of lots (Stock / other for shares).","Enter entry, stop loss and target.","See the ratio and the rupee risk and reward. Many traders avoid trades below 1 : 1.5."])}
        {tool("chart","g","Option P&amp;L Calculator","Estimate profit or loss on an option position at a given exit premium.",J+"#opt",["Choose the index or enter the lot size.","Enter the number of lots, buy premium and exit premium.","See the P&amp;L for the whole position."])}
      </div>
    </div>
    <div class="tgroup"><h2>More tools</h2><p>Planning your investments, or reviewing your own trades?</p>
      <div class="grid3">
        {tool("grow","g","SIP, Lump Sum &amp; Step-up SIP","Three investment calculators with sliders, charts and a year-by-year table.","sip.html",["Open the SIP Calculator page.","Pick SIP, Lump sum or Step-up SIP.","Move the sliders to see how the money could grow."])}
        {tool("journal","a","Trading Journal","Log every trade and see your P&amp;L, win rate, equity curve, calendar and mistakes report.","journal.html",["See the plan on the Trading Journal page.","Get your access code.","Unlock the journal on your phone."],'<span class="chip prem">Premium · ₹49/month</span>')}
      </div>
    </div>
    <div class="tgroup"><h2>Screener &amp; analysis</h2><p>Study the market with end-of-day data and classic levels.</p>
      <div class="grid3">
        {tool("search","g","Stock Screener","Filter NSE stocks: near 52-week high, 20-day breakouts, volume spikes, RSI, 200 DMA and more. End-of-day data, updated every weekday evening.",J+"#scr",["Pick NIFTY 50, NIFTY 500 or all NSE stocks.","Tap ready-made scans such as 'Near 52-week high' or 'Volume 2x average'.","Tap a stock to see its 52-week range, DMAs, ATR and delivery %."])}
        {tool("target","a","Pivot Points &amp; CPR","Today's support, resistance and Central Pivot Range from yesterday's high, low and close. Classic, Fibonacci and Camarilla.",J+"#piv",["Type a stock name to fill yesterday's prices, or enter them yourself.","Pick the method.","See R1–R3, S1–S3 and the CPR, with a note on CPR width."])}
        {tool("chart","","Fibonacci Levels","Retracement (23.6% to 78.6%) and extension levels for any swing.",J+"#fib",["Enter the swing high and swing low.","Pick an up move or a down move.","See the levels; 50% and 61.8% are the most watched."])}
        {tool("grow","g","Expected Move","The likely range of a stock or index by expiry, from implied volatility (IV).",J+"#em",["Enter the price, IV % and days to expiry.","Add the strike step to round the levels (50 for NIFTY).","See the 1 SD (about 68%) and 2 SD (about 95%) range."])}
        {tool("scale","a","ATR Stop Loss","A volatility-based stop loss and quantity using the Average True Range.",J+"#atr",["Type a stock name to fill the price and ATR, or enter them yourself.","Choose the ATR multiple (1.5 is common) and your risk %.","See the stop loss, a 1 : 2 target and the quantity."])}
      </div>
    </div>
    <p style="color:var(--muted);font-size:14px;margin:0">These tools are for learning and planning only. They do not recommend any trade. Calculator results depend on the numbers you enter. Screener data is end of day from NSE's public daily files, not live, and can be delayed or contain errors.</p>
  </div>
</section>'''
page("tools.html", "Trading Tools Center | Stock Market Guru Ji", "Free position size, risk : reward and option P&L calculators for traders. No sign-up.", tools, "Trading Tools")

# ---------------- FREE LEARNING ----------------
def lesson(lid, n, title, sub, body):
    return f'<details class="lesson" id="l-{lid}"><summary><span class="n">{n}</span><span><b>{title}</b><small>{sub}</small></span></summary><div class="lb">{body}</div></details>'

L = []
L.append(('<div class="cat">Market basics</div>', [
 lesson("market", 1, "What is the stock market?", "3 min read",
  "<p>A stock market is where shares of listed companies are bought and sold. In India the two main exchanges are the <b>NSE</b> and the <b>BSE</b>, and the market is regulated by <b>SEBI</b>.</p><p>To trade you need a trading account with a broker and a demat account, where your shares are held electronically. When you buy a share, you own a small part of that company.</p><p>Prices move because of supply and demand: news, results, the wider economy and the mood of traders all play a part.</p>"),
 lesson("orders", 2, "Order types: market, limit and stop loss", "4 min read",
  "<ul><li><b>Market order:</b> buys or sells immediately at the best available price. Fast, but the price is not guaranteed.</li><li><b>Limit order:</b> buys or sells only at your price or better. The price is controlled, but the order may not fill.</li><li><b>Stop-loss order:</b> becomes active when the price reaches your trigger level and is used to limit a loss.</li></ul><div class=\"ex\">Example: you buy at ₹200 and place a stop loss at ₹190. If the price falls to ₹190, your order is triggered to exit and cap the loss.</div><p>Always know where your stop loss is <i>before</i> you enter a trade.</p>"),
 lesson("candles", 3, "How to read a candlestick", "3 min read",
  "<p>Each candle shows four prices for a time period: <b>open, high, low and close</b>.</p><ul><li>A <b>green</b> (bullish) candle closes above where it opened.</li><li>A <b>red</b> (bearish) candle closes below where it opened.</li><li>The thick part is the <b>body</b> (open to close). The thin lines are the <b>wicks</b> (the high and low).</li></ul><p>Long wicks show that price went there but was pushed back. One candle alone means little: read candles together with the trend and key levels.</p>"),
 lesson("sr", 4, "Support and resistance", "3 min read",
  "<p><b>Support</b> is a price area where buying has stopped the price from falling before. <b>Resistance</b> is an area where selling has stopped the price from rising.</p><p>These are zones, not exact lines. When a level breaks clearly, old resistance often acts as new support, and the other way round.</p><div class=\"ex\">Tip: mark only the most obvious levels on a daily chart. Too many lines lead to confusion.</div>"),
]))
L.append(('<div class="cat">Options</div>', [
 lesson("options", 5, "Call and put options, simply explained", "4 min read",
  "<p>An option is a contract that gives the buyer the <b>right, but not the obligation</b>, to buy or sell something at a fixed price (the <b>strike</b>) on or before expiry.</p><ul><li>A <b>call</b> gains value when the price of the underlying goes up.</li><li>A <b>put</b> gains value when the price goes down.</li></ul><p>The buyer pays a <b>premium</b>. The most an option buyer can lose is that premium. The seller receives the premium but can face much larger losses, which is why option selling needs more capital and strict risk control.</p><p>Options lose time value as expiry gets closer. This is called <b>time decay</b>, and it works against the buyer.</p>"),
 lesson("lots", 6, "Lot size, premium and your real risk", "3 min read",
  "<p>Index and stock options trade in fixed <b>lots</b> set by the exchange, and lot sizes can change over time. Always check the current lot size before you trade.</p><div class=\"ex\">Example: if the lot size is 65 (NIFTY at the time of writing) and you buy one lot at a premium of ₹120, you pay 65 × 120 = ₹7,800. If the premium falls to ₹90, the loss is 65 × 30 = ₹1,950, plus charges.</div><p>Think in rupees, not in points. A small move in premium can be a big move in your account.</p>"),
]))
L.append(('<div class="cat">Risk &amp; psychology</div>', [
 lesson("sizing", 7, "Position sizing: the 1% rule", "3 min read",
  "<p>Many traders risk no more than <b>1% of their capital</b> on a single trade. That way a losing streak hurts, but it does not end your trading.</p><div class=\"ex\">Capital ₹1,00,000 → 1% risk = ₹1,000.<br>Entry ₹500, stop loss ₹480 → risk per share ₹20.<br>Quantity = ₹1,000 ÷ ₹20 = <b>50 shares</b>.</div><p>Our free <a href=\"tools.html\" style=\"color:var(--blue)\">Position Size Calculator</a> does this for you.</p>"),
 lesson("rr", 8, "Risk : reward and win rate", "3 min read",
  "<p>Risk : reward compares what you can lose with what you aim to make. Risking ₹10 to make ₹20 is <b>1 : 2</b>.</p><p>With 1 : 2, you only need to be right a little more than <b>1 in 3 trades</b> to break even, before charges. With 1 : 1, you need to be right more than half the time.</p><p>Good trades come from a good setup, a clear stop and a realistic target, not from hoping.</p>"),
 lesson("psych", 9, "Trading psychology: fear, greed and revenge", "4 min read",
  "<ul><li><b>FOMO:</b> jumping in late because the move has already started.</li><li><b>Greed:</b> moving your target or adding size without a plan.</li><li><b>Revenge trading:</b> trading again quickly to win back a loss.</li><li><b>Fear:</b> exiting good trades too early or skipping your setup.</li></ul><p>The fix is boring but it works: written rules, a fixed risk per trade, a daily loss limit and a journal. Our <a href=\"https://journal.stockmarketguruji.co.in/\" style=\"color:var(--blue)\">Trading Journal</a> shows how much each mindset has cost you.</p>"),
]))
lessons_html = "".join(cat + '<div class="lessons">' + "".join(ls) + "</div>" for cat, ls in L)
learn = phead("Free Learning", "Learn the basics, free", "Short, simple lessons on the concepts every trader should know. Tap a lesson to read it.", "Free Learning") + f'''
<section style="padding-top:40px">
  <div class="wrap">
    {lessons_html}
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">Watch and learn</div><h2>Free videos every week</h2><p>Concepts, chart studies and market education on our channels.</p></div>
    <div class="soc" data-social></div>
  </div>
</section>'''
page("learn.html", "Free Learning | Stock Market Guru Ji", "Free lessons on the stock market, candlesticks, options, position sizing, risk : reward and trading psychology.", learn, "Free Learning")

# ---------------- COMMUNITY ----------------
community = phead("Guru Ji Community", "Learn together. Discuss openly. Grow responsibly.", "Join thousands of learners on our free YouTube and Instagram channels in Hindi and Punjabi.".replace("Join thousands of learners on", "Follow"), "Community") + f'''
<section>
  <div class="wrap">
    <div class="sh"><div class="kicker">Free community</div><h2>Follow us for daily learning</h2><p>New videos and posts on market concepts, chart studies and risk management.</p></div>
    <div class="soc" data-social></div>
  </div>
</section>
<section class="soft">
  <div class="wrap two">
    <div>
      <div class="kicker">Community guidelines</div><h2>Keep it helpful and safe</h2>
      <p style="color:var(--body)">Our community is a place to learn. To keep it that way, we ask everyone to follow a few simple rules.</p>
    </div>
    <div class="rules">
      <div><b>Education only</b><span>No buy or sell tips, calls or stock recommendations.</span></div>
      <div><b>No profit claims</b><span>No screenshots promising returns or "sure-shot" trades.</span></div>
      <div><b>Be respectful</b><span>No personal attacks, abuse or spam.</span></div>
      <div><b>Stay safe</b><span>Never share passwords, OTPs or money with anyone claiming to be from us.</span></div>
    </div>
  </div>
</section>
<section>
  <div class="wrap two">
    <div>
      <div class="kicker">Coming later</div><h2>A members area on this website</h2>
      <p style="color:var(--body)">We are planning a members area where students can ask questions and discuss what they learn. We will announce it on our channels when it is ready.</p>
    </div>
    <ul class="plan-list">
      <li>{I["dot"]}Topic-wise discussions on options, charts and risk</li>
      <li>{I["dot"]}Questions and answers on course lessons</li>
      <li>{I["dot"]}Announcements for new lessons and courses</li>
      <li>{I["dot"]}Moderation to keep out spam and tips</li>
    </ul>
  </div>
</section>'''
page("community.html", "Community | Stock Market Guru Ji", "Join the Stock Market Guru Ji learning community on YouTube and Instagram in Hindi and Punjabi.", community, "Community")

# ---------------- CONTACT ----------------
contact = phead("Contact", "We'd love to hear from you", "Questions about a course, the tools or anything else? Send us a message.", "Contact") + f'''
<section>
  <div class="wrap two">
    <div>
      <h2 style="margin-top:0">Get in touch</h2>
      <div class="info">
        <div><span class="ico g">{I["mail"]}</span><span><b>Email</b><a href="mailto:infocmstech24@gmail.com">infocmstech24@gmail.com</a></span></div>
        <div><span class="ico">{I["users"]}</span><span><b>Business</b>Sachin Grover, CMS Tech Services</span></div>
        <div><span class="ico a">{I["pin"]}</span><span><b>Address</b>Mohali, Punjab 160059, India</span></div>
        <div><span class="ico g">{I["clock"]}</span><span><b>Support hours</b>Monday to Saturday, 10 AM to 6 PM IST. We reply within 48 hours.</span></div>
      </div>
      <p style="color:var(--muted);font-size:14px;margin-top:24px">{I["shield"].replace('class="i"','class="i" style="width:16px;height:16px;vertical-align:-3px;stroke:var(--green)"')} We will never ask for your password, OTP or trading account access.</p>
    </div>
    <form class="form card" id="contactForm" data-inbox>
      <h3 style="margin:0;color:var(--navy)">Send a message</h3>
      <label>Your name<input name="name" required autocomplete="name"></label>
      <label>Your email<input name="email" type="email" autocomplete="email" placeholder="so we can reply"></label>
      <label>Phone (optional)<input name="phone" type="tel" autocomplete="tel"></label>
      <label class="hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
      <label>Topic<select name="topic"><option>Course question</option><option>Course waitlist</option><option>Trading tools</option><option>Business enquiry</option><option>Other</option></select></label>
      <label>Message<textarea name="message" rows="5" required></textarea></label>
      <button class="btn primary" type="submit" style="justify-content:center;cursor:pointer">Send message</button>
      <p class="cf-status" role="status"></p>
      <small id="cfNote">This opens your email app with your message ready to send.</small>
    </form>
  </div>
</section>'''
page("contact.html", "Contact | Stock Market Guru Ji", "Contact Stock Market Guru Ji (CMS Tech Services, Mohali) by email.", contact, "Contact")
# ---------------- SITEMAP + ROBOTS (for Google) ----------------
import datetime as _dt
_today = _dt.date.today().isoformat()
_pages = [("", "1.0", "weekly"), ("tools.html", "0.9", "weekly"), ("sip.html", "0.9", "monthly"), ("journal.html", "0.8", "monthly"),
          ("courses.html", "0.7", "monthly"), ("learn.html", "0.7", "weekly"), ("community.html", "0.5", "monthly"),
          ("contact.html", "0.5", "yearly"), ("policies.html", "0.3", "yearly")]
_urls = "".join(f"  <url><loc>https://stockmarketguruji.co.in/{u}</loc><lastmod>{_today}</lastmod><changefreq>{f}</changefreq><priority>{pr}</priority></url>\n" for u, pr, f in _pages)
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + _urls + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\nSitemap: https://stockmarketguruji.co.in/sitemap.xml\n")
print("built")
