# Punjabi pages (/pa/): home, free learning and the 9 lessons. Run from build_site.py with exec(), after hi2.py.
# Home page, menu and footer: the Hindi page with each text changed by to_pa() (pa_words.py). Lesson texts: pa_lessons.py.
from pa_lessons import LP, LES_PA

page("index.html", "Stock Market Guru Ji | Share Market ਸਿੱਖੋ ਪੰਜਾਬੀ ਵਿੱਚ – Share market kiven sikhiye",
     "Share market ਤੇ option trading ਸੌਖੀ ਪੰਜਾਬੀ ਵਿੱਚ ਸਿੱਖੋ: 9 ਫ੍ਰੀ lessons ਤੇ ਫ੍ਰੀ trading tools। Share market ki hai, Punjabi vich. ਸਿਰਫ਼ ਸਿੱਖਿਆ, ਨਿਵੇਸ਼ ਦੀ ਸਲਾਹ ਨਹੀਂ।",
     home_hi.replace("hi-learn.jpg", "pa-learn.jpg"), "Home", lang="pa")

_ids = list(LFILE); _n = 0; _html = ""
for _cat, _part in (("Market ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ", _ids[:4]), ("Options", _ids[4:6]), ("Risk ਤੇ psychology", _ids[6:])):
    _html += f'<div class="cat">{_cat}</div><div class="lessons">'
    for _i in _part: _n += 1; _html += lesson(_i, _n, *LP[_i])
    _html += "</div>"
learn_pa = phead("Free Learning", "Basics ਸਿੱਖੋ, ਬਿਲਕੁਲ ਫ੍ਰੀ", "ਹਰ trader ਨੂੰ ਜੋ ਗੱਲਾਂ ਪਤਾ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ, ਉਨ੍ਹਾਂ 'ਤੇ ਛੋਟੇ ਤੇ ਸੌਖੇ lessons। ਹਰ lesson ਦੇ ਅੰਤ ਵਿੱਚ ਤਿੰਨ ਛੋਟੇ ਸਵਾਲ ਹਨ।", "Free Learning", hi=True) + f'''
<section style="padding-top:40px">
  <div class="wrap">
    <p style="margin:0 0 18px"><a class="btn ghost" href="glossary.html">📖 Share market ਦੇ 100+ ਸ਼ਬਦ, A–Z (ਹਿੰਦੀ ਵਿੱਚ) →</a></p>
    <div class="wls" style="margin:0 0 22px"><div><h2>21 ਦਿਨਾਂ ਦਾ discipline challenge</h2><p>ਰੋਜ਼ ਇੱਕ ਛੋਟਾ ਕੰਮ, ਕਰੀਬ 10 ਮਿੰਟ। Trade ਕਰਨਾ ਜ਼ਰੂਰੀ ਨਹੀਂ।</p></div><a class="btn primary" href="discipline-challenge.html">ਪਹਿਲਾ ਦਿਨ ਸ਼ੁਰੂ ਕਰੋ</a></div>
    {PROG(True)}{_html}
  </div>
</section>
<section class="soft">
  <div class="wrap">
    <div class="sh c"><div class="kicker">ਦੇਖੋ ਤੇ ਸਿੱਖੋ</div><h2>ਹਰ ਹਫ਼ਤੇ ਫ੍ਰੀ videos</h2><p>ਸਾਡੇ channels 'ਤੇ concepts, chart study ਤੇ market ਦੀ ਸਿੱਖਿਆ।</p></div>
    <div class="soc" data-social></div>
  </div>
</section>'''
page("learn.html", "Share Market ਦੇ 9 ਫ੍ਰੀ Lessons ਪੰਜਾਬੀ ਵਿੱਚ – Share market ki hai, option trading kiven sikhiye | Stock Market Guru Ji",
     "ਪੰਜਾਬੀ ਵਿੱਚ ਫ੍ਰੀ lessons: share market ਕੀ ਹੈ, candlestick, call ਤੇ put option, position sizing, risk reward ਤੇ trading psychology।", learn_pa + '<script src="../assets/lessons.js?v=2"></script>', "Free Learning", lang="pa")
