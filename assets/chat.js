// Live chat (Tawk.to). The widget ID is public; replies come in the owner's Tawk.to app.
// Computers: the normal Tawk.to widget. Phones: only a small button, so no message box covers the page;
// the chat itself loads when the visitor taps it.
(() => {
  const SRC = "https://embed.tawk.to/6b24f06fd064714409ee2600/1ka44md5p", KEY = "smg_chat";
  const API = window.Tawk_API = window.Tawk_API || {};
  const phone = matchMedia("(max-width:767px)").matches, HI = document.documentElement.lang === "hi";
  let started = false, ready = false, want = false;
  function load() {
    if (started) return; started = true;
    window.Tawk_LoadStart = new Date();
    const s = document.createElement("script");
    s.async = true; s.src = SRC; s.charset = "UTF-8"; s.setAttribute("crossorigin", "*");
    s.onerror = () => { if (want) location.href = "contact.html"; started = false; };
    document.head.appendChild(s);
  }
  // The sale part of the home page: the small button on computers too, so the greeting does not cover the price
  const sale = document.getElementById("ny") && document.documentElement.classList.contains("ny");
  const small = document.documentElement.dataset.chat === "small"; // the home page: the small button on every screen
  if (!phone && !sale && !small) return load();

  const css = document.createElement("style");
  css.textContent = ".smgchat{position:fixed;right:14px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:90;width:50px;height:50px;border:0;border-radius:50%;background:#16a34a;color:#fff;display:grid;place-items:center;padding:0;box-shadow:0 6px 18px rgba(2,12,27,.35);cursor:pointer}.smgchat[hidden]{display:none}.smgchat svg{width:25px;height:25px}.smgchat.wait{opacity:.65}.smgchat i{position:absolute;top:-3px;right:-3px;min-width:20px;height:20px;box-sizing:border-box;padding:0 5px;border-radius:10px;background:#dc2626;font:700 12px/20px system-ui,sans-serif;text-align:center}.smgchat i:empty{display:none}";
  document.head.appendChild(css);
  const btn = document.createElement("button");
  btn.type = "button"; btn.className = "smgchat"; btn.setAttribute("aria-label", HI ? "हमसे चैट करें" : document.documentElement.lang === "pa" ? "ਸਾਡੇ ਨਾਲ chat ਕਰੋ" : "Chat with us");
  btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-8 8H4l2-3.5A8 8 0 1 1 21 12Z"/><path d="M9 11h8M9 14h5"/></svg><i></i>';
  document.body.appendChild(btn);
  const badge = btn.querySelector("i");
  const open = () => { btn.classList.remove("wait"); btn.hidden = true; badge.textContent = ""; API.showWidget(); API.maximize(); };
  const close = () => { want = false; API.hideWidget(); btn.hidden = false; };
  API.onBeforeLoad = () => { if (!want) API.hideWidget(); };
  API.onLoad = () => { ready = true; want ? open() : API.hideWidget(); };
  API.onChatMinimized = close;
  API.onChatHidden = () => { btn.hidden = false; };
  API.onUnreadCountChanged = n => { badge.textContent = n > 0 ? n : ""; };
  API.onChatStarted = () => { try { localStorage.setItem(KEY, "1"); } catch (_) {} };
  btn.addEventListener("click", () => { want = true; if (ready) open(); else { btn.classList.add("wait"); load(); } });
  // Someone who has chatted before: load quietly so the button can show a count when we reply
  try { if (localStorage.getItem(KEY)) load(); } catch (_) {}
})();
