# The chart practice game, in English, Hindi and Punjabi. Run from build_site.py with exec(), after challenge.py. The game itself is assets/chart-game.js.
# Every chart is made up with random numbers: no real stock and no market data.
_G = {
 "en": dict(k="Free game", h="Chart Practice Game", p="10 made-up charts, about 3 minutes. Read each chart, choose an answer, then see what happened next.", c="Chart Game",
   t="Chart Practice Game: Read 10 Charts, Free | Stock Market Guru Ji", d="A free chart reading game: 10 made-up charts on trend, support and resistance, stop loss, breakout, candles and risk : reward. An explanation after every answer.",
   note="Made-up charts, for practice only. Green: closed higher. Red: closed lower.", js="Please turn on JavaScript to play.", again="Play again", share="Share my score", weak="Read these once:", all="All 9 free lessons",
   what="What you practise", items=(("Trend", "Up, down or sideways"), ("Support and resistance", "Where price turned before"), ("Stop loss", "Which line suits it best"), ("Breakout", "A close or only a wick"), ("Reading a candle", "Who was stronger"), ("Risk : reward", "Work it out from three prices")),
   end="The next candles are random on purpose. A good plan can lose and a bad one can win once, so what counts is the plan and the stop loss."),
 "hi": dict(k="फ्री गेम", h="चार्ट प्रैक्टिस गेम", p="10 बनाए हुए चार्ट, करीब 3 मिनट। चार्ट पढ़ें, जवाब चुनें, फिर देखें कि आगे क्या हुआ।", c="चार्ट गेम",
   t="चार्ट प्रैक्टिस गेम हिंदी में – 10 चार्ट पढ़ें, फ्री | Stock Market Guru Ji", d="फ्री चार्ट पढ़ने का गेम: ट्रेंड, सपोर्ट और रेजिस्टेंस, स्टॉप लॉस, ब्रेकआउट, कैंडल और रिस्क रिवॉर्ड पर 10 बनाए हुए चार्ट। हर जवाब के बाद आसान समझ।",
   note="बनाए हुए चार्ट, सिर्फ़ प्रैक्टिस के लिए। हरी: ऊपर बंद। लाल: नीचे बंद।", js="खेलने के लिए JavaScript चालू करें।", again="फिर खेलें", share="मेरा स्कोर शेयर करें", weak="इन्हें एक बार पढ़ लें:", all="सभी 9 फ्री लेसन",
   what="इसमें क्या सीखेंगे", items=(("ट्रेंड", "ऊपर, नीचे या sideways"), ("सपोर्ट और रेजिस्टेंस", "भाव पहले कहाँ से मुड़ा"), ("स्टॉप लॉस", "कौन सी लाइन सबसे सही"), ("ब्रेकआउट", "ऊपर बंद हुई या सिर्फ़ विक"), ("कैंडल पढ़ना", "कौन भारी रहा"), ("रिस्क : रिवॉर्ड", "तीन भाव से खुद निकालें")),
   end="आगे की कैंडल जानबूझकर रैंडम हैं। अच्छा प्लान भी हार सकता है और ख़राब प्लान एक बार जीत सकता है। इसलिए प्लान और स्टॉप लॉस ही मायने रखते हैं।"),
 "pa": dict(k="ਫ੍ਰੀ game", h="Chart Practice Game", p="10 ਬਣਾਏ ਹੋਏ chart, ਕਰੀਬ 3 ਮਿੰਟ। Chart ਪੜ੍ਹੋ, ਜਵਾਬ ਚੁਣੋ, ਫਿਰ ਦੇਖੋ ਕਿ ਅੱਗੇ ਕੀ ਹੋਇਆ।", c="Chart game",
   t="Chart Practice Game ਪੰਜਾਬੀ ਵਿੱਚ – 10 chart ਪੜ੍ਹੋ, ਫ੍ਰੀ | Stock Market Guru Ji", d="ਫ੍ਰੀ chart ਪੜ੍ਹਨ ਦੀ game: trend, support ਤੇ resistance, stop loss, breakout, candle ਤੇ risk reward 'ਤੇ 10 ਬਣਾਏ ਹੋਏ chart। ਹਰ ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਸੌਖੀ ਸਮਝ।",
   note="ਬਣਾਏ ਹੋਏ chart, ਸਿਰਫ਼ practice ਲਈ। ਹਰੀ: ਉੱਪਰ ਬੰਦ। ਲਾਲ: ਹੇਠਾਂ ਬੰਦ।", js="ਖੇਡਣ ਲਈ JavaScript ਚਾਲੂ ਕਰੋ।", again="ਫਿਰ ਖੇਡੋ", share="ਮੇਰਾ score share ਕਰੋ", weak="ਇਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਵਾਰ ਪੜ੍ਹ ਲਓ:", all="ਸਾਰੇ 9 ਫ੍ਰੀ lessons",
   what="ਇਸ ਵਿੱਚ ਕੀ ਸਿੱਖੋਗੇ", items=(("Trend", "ਉੱਪਰ, ਹੇਠਾਂ ਜਾਂ sideways"), ("Support ਤੇ resistance", "ਭਾਅ ਪਹਿਲਾਂ ਕਿੱਥੋਂ ਮੁੜਿਆ"), ("Stop loss", "ਕਿਹੜੀ line ਸਭ ਤੋਂ ਸਹੀ"), ("Breakout", "ਉੱਪਰ ਬੰਦ ਹੋਈ ਜਾਂ ਸਿਰਫ਼ wick"), ("Candle ਪੜ੍ਹਨਾ", "ਕੌਣ ਭਾਰੀ ਰਿਹਾ"), ("Risk : reward", "ਤਿੰਨ ਭਾਅ ਤੋਂ ਆਪ ਕੱਢੋ")),
   end="ਅੱਗੇ ਦੀਆਂ candles ਜਾਣ-ਬੁੱਝ ਕੇ random ਹਨ। ਚੰਗਾ plan ਵੀ ਹਾਰ ਸਕਦਾ ਹੈ ਤੇ ਮਾੜਾ plan ਇੱਕ ਵਾਰ ਜਿੱਤ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ plan ਤੇ stop loss ਹੀ ਮਾਇਨੇ ਰੱਖਦੇ ਹਨ।"),
}
_GCSS = """<style>
#cg{max-width:680px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);overflow:hidden;scroll-margin-top:80px}
#cg [hidden]{display:none!important}
.cgt{display:flex;justify-content:space-between;gap:12px;padding:13px 18px;font-weight:700;font-size:15px;color:var(--navy)}
#cgs{color:#166534}#cgc{background:#0b1b33;aspect-ratio:4/3}#cgc svg{display:block;width:100%;height:100%}
.cgn{font-size:12.5px;color:var(--muted);margin:0;padding:8px 18px 0}
.cgb{padding:12px 18px 20px}#cgq{font-size:19px;line-height:1.35;color:var(--navy);margin:0 0 12px;outline:0}
#cgo{display:grid;gap:9px}#cgo button{font:inherit;font-size:16px;font-weight:600;min-height:48px;padding:10px 14px;background:#fff;color:var(--navy);border:1.5px solid #cbd5e1;border-radius:12px;cursor:pointer}
#cgo button:hover:not(:disabled){border-color:#16a34a}#cgo button:disabled{cursor:default;color:#64748b}#cgo button.ok{background:#16a34a;border-color:#16a34a;color:#fff}#cgo button.no{background:#fef2f2;border-color:#dc2626;color:#b91c1c}
#cgf{margin-top:14px;border-top:1px solid var(--line);padding-top:14px}#cgf p{margin:0 0 8px;font-size:15.5px;color:var(--body)}#cgr{font-weight:800;font-size:17px!important}#cgr.ok{color:#166534}#cgr.no{color:#b91c1c}#cga{font-weight:600;color:var(--navy)!important}
#cg .btn{font-family:inherit;cursor:pointer;min-height:48px;justify-content:center}#cgx{width:100%;margin-top:6px}
#cge{padding:34px 20px;text-align:center;outline:0}#cgz{font-size:32px;color:var(--navy);margin:0 0 4px}#cgb{color:var(--body);margin:0 0 18px}
#cgm{background:var(--soft);border-radius:14px;padding:14px 16px;margin:0 0 18px;text-align:left}#cgm b{color:var(--navy);font-size:15px}#cgl a{display:block;color:var(--blue);font-weight:600;padding:8px 0 0}
.cgz{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
@media (min-width:620px){#cgo{grid-template-columns:repeat(3,1fr)}}
@media (max-width:480px){.cgw{padding:0 12px}}
</style>"""
_GL = ("candlestick.html", "support-resistance.html", "order-types.html", "support-resistance.html", "candlestick.html", "risk-reward.html")
_GI = ("book", "target", "shield", "cap", "dot", "rupee")

def _chart_game(lang):
    u = _G[lang]; P = "" if lang == "en" else "../"
    rows = "".join(row(ic, ("", "g", "a")[i % 3], a, b, l) for i, ((a, b), l, ic) in enumerate(zip(u["items"], _GL, _GI)))
    return phead(u["k"], u["h"], u["p"], u["c"], hi=lang != "en") + _GCSS + f'''
<section style="padding:28px 0 36px"><div class="wrap cgw">
  <div id="cg"><noscript><p style="padding:18px">{u["js"]}</p></noscript>
    <div id="cgp" hidden><div class="cgt"><span id="cgn"></span><span id="cgs"></span></div><div id="cgc"></div><p class="cgn">{u["note"]}</p>
      <div class="cgb"><h2 id="cgq" tabindex="-1"></h2><div id="cgo"></div><div id="cgf" aria-live="polite" hidden><p id="cgr"></p><p id="cgw"></p><p id="cga"></p><button class="btn primary" type="button" id="cgx"></button></div></div></div>
    <div id="cge" tabindex="-1" hidden><h2 id="cgz"></h2><p id="cgb"></p><div id="cgm"><b>{u["weak"]}</b><div id="cgl"></div></div>
      <div class="cgz"><button class="btn primary" type="button" id="cgagain">{u["again"]}</button><button class="btn ghost" type="button" id="cgshare">{u["share"]}</button><a class="btn ghost" href="learn.html">{u["all"]}</a></div></div>
  </div>
</div></section>
<section class="soft hs"><div class="wrap"><div class="sh"><h2>{u["what"]}</h2></div><div class="tls">{rows}</div><p style="margin:18px 0 0;color:var(--body);max-width:760px">{u["end"]}</p></div></section>
<script src="{P}assets/chart-game.js?v=1"></script>'''

for _l in ("en", "hi", "pa"):
    page("chart-game.html", _G[_l]["t"], _G[_l]["d"], _chart_game(_l), "Trading Tools", _l)
