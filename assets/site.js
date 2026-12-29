/* pricetag landing — behaviour. No dependencies. */
(function () {
  "use strict";

  // ---------- settings you may change ----------
  var MAILCHIMP_URL = "https://gmail.us15.list-manage.com/subscribe/post?u=7a4b34e1ab518009c85cb469d&id=03c1a33707";
  // No f_id: the new Mailchimp form behind f_id drops hidden fields such as LANG.
  var SLIDE_SECONDS = 4;

  var root = document.documentElement;
  var lang = root.lang === "en" ? "en" : "ko";

  function store(key, value) {
    try { if (value === undefined) return localStorage.getItem(key); localStorage.setItem(key, value); } catch (e) { return null; }
  }

  // ---------- theme ----------
  var themeBtn = document.getElementById("theme-toggle");
  function isDark() {
    var t = root.getAttribute("data-theme");
    if (t) return t === "dark";
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  }
  function labelTheme() {
    if (!themeBtn) return;
    var dark = isDark();
    themeBtn.setAttribute("aria-label", lang === "ko"
      ? (dark ? "라이트 모드로 전환" : "다크 모드로 전환")
      : (dark ? "Switch to light mode" : "Switch to dark mode"));
  }
  if (themeBtn) {
    var calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)");
    var switchTheme = function () {
      var next = isDark() ? "light" : "dark";
      root.setAttribute("data-theme", next);
      store("pt-theme", next);
      labelTheme();
    };
    // The new sun or moon turns into place.
    var turnIcon = function () {
      if (!themeBtn.animate) return;
      Array.prototype.forEach.call(themeBtn.querySelectorAll("svg"), function (icon) {
        icon.animate([{ opacity: 0, transform: "rotate(-90deg) scale(.6)" }, { opacity: 1, transform: "none" }],
          { duration: 400, easing: "cubic-bezier(0.2, 0, 0, 1)" });
      });
    };
    themeBtn.addEventListener("click", function () {
      if (calm && calm.matches) { switchTheme(); return; }
      if (!document.startViewTransition) { switchTheme(); turnIcon(); return; }
      var box = themeBtn.getBoundingClientRect();
      var x = box.left + box.width / 2, y = box.top + box.height / 2;
      var far = Math.hypot(Math.max(x, window.innerWidth - x), Math.max(y, window.innerHeight - y));
      root.classList.add("theme-switch");
      var change = document.startViewTransition(function () { switchTheme(); });
      change.ready.then(function () {
        turnIcon();
        root.animate({ clipPath: ["circle(0 at " + x + "px " + y + "px)", "circle(" + far + "px at " + x + "px " + y + "px)"] },
          { duration: 400, easing: "cubic-bezier(0.2, 0, 0, 1)", pseudoElement: "::view-transition-new(root)" });
      }, function () {});
      var done = function () { root.classList.remove("theme-switch"); };
      change.finished.then(done, done);
    });
    labelTheme();
  }

  // ---------- language: remember an explicit choice ----------
  Array.prototype.forEach.call(document.querySelectorAll("[data-lang-link]"), function (a) {
    a.addEventListener("click", function () { store("pt-lang", a.getAttribute("data-lang-link")); });
  });

  // ---------- hero demo ----------
  var dataEl = document.getElementById("hero-data");
  var items = dataEl ? JSON.parse(dataEl.textContent) : [];
  var imgs = document.querySelectorAll(".product-img img");
  var nameEl = document.getElementById("hero-name");
  var priceBtn = document.getElementById("hero-price");
  var bubble = document.getElementById("hero-bubble");
  var dots = document.querySelectorAll(".dots button");
  var demo = document.querySelector(".browser");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var current = 0, timer = null, popTimer = null, paused = false;
  var DRAG_MS = 300; // the selection sweep on .price in site.css

  function selectPrice(on) { priceBtn.setAttribute("aria-pressed", on ? "true" : "false"); }
  function showBubble(on, animate) {
    if (!bubble || !priceBtn) return;
    bubble.hidden = !on;
    selectPrice(on);
    bubble.classList.remove("pop");
    if (on && animate) { void bubble.offsetWidth; bubble.classList.add("pop"); }
  }
  function go(i) {
    if (!items.length) return;
    current = (i + items.length) % items.length;
    var it = items[current];
    Array.prototype.forEach.call(imgs, function (im, k) { im.classList.toggle("is-on", k === current); });
    Array.prototype.forEach.call(dots, function (d, k) { d.setAttribute("aria-current", k === current ? "true" : "false"); });
    nameEl.textContent = it.name;
    priceBtn.textContent = it.original;
    bubble.textContent = it.converted;
    showBubble(false);
    clearTimeout(popTimer);
    // Drag across the price first; the bubble comes when the drag ends.
    popTimer = setTimeout(function () {
      selectPrice(true);
      popTimer = setTimeout(function () { showBubble(true, true); }, reduce ? 0 : DRAG_MS);
    }, reduce ? 0 : 450);
  }
  function start() {
    clearInterval(timer);
    if (reduce || items.length < 2) return;
    timer = setInterval(function () { if (!paused) go(current + 1); }, SLIDE_SECONDS * 1000);
  }
  if (priceBtn) {
    priceBtn.addEventListener("click", function () { clearTimeout(popTimer); showBubble(bubble.hidden, true); });
    Array.prototype.forEach.call(dots, function (d, k) { d.addEventListener("click", function () { go(k); start(); }); });
    if (demo) {
      demo.addEventListener("mouseenter", function () { paused = true; });
      demo.addEventListener("mouseleave", function () { paused = false; });
      demo.addEventListener("focusin", function () { paused = true; });
      demo.addEventListener("focusout", function () { paused = false; });
    }
    if (!reduce) go(0);
    start();
  }

  // ---------- arriving on scroll, once ----------
  // Everything is visible without this script. Only what is still below the
  // screen is hidden first, so nothing on screen blinks, and nothing replays.
  // Slower than the extension on purpose: things float up while you read,
  // with a long, soft landing, instead of being laid out before you.
  var FLOAT = "cubic-bezier(0.3, 0.5, 0.3, 1)";
  var RISE = { frames: [{ opacity: 0, transform: "translateY(20px)" }, { opacity: 1, transform: "none" }], ms: 1200 };
  // Bubbles grow out of their own square corner, given as the origin.
  function grow(origin) {
    return { frames: [{ opacity: 0, transform: "scale(.92)" }, { opacity: 1, transform: "none" }], ms: 900, origin: origin };
  }
  var POP = { frames: [{ transform: "scale(1)" }, { transform: "scale(1.08)" }, { transform: "scale(1)" }], ms: 600, visible: true };

  // [group, what moves in it, how, delay between items, delay before the first]
  // null for "what moves" means the element itself.
  var ARRIVALS = [
    [".section .eyebrow, .section .h2", null, RISE, 0, 0],
    [".section .lead", null, RISE, 0, 150],
    [".step", ".step-n", grow("bottom left"), 0, 0],
    [".step", ".step-t, p", RISE, 120, 150],
    [".grid2", ".card, .plan", RISE, 150, 0],
    [".pro-points", ".pro-point", RISE, 150, 0],
    // The calculator reads as a chat: the amount, then its answer.
    [".popup", ".chat", null, 450, 200],
    [".popup", ".wish", RISE, 180, 200],
    [".popup", ".wish-heart", POP, 180, 1000],
    [".footer-in", "img", grow("bottom left"), 0, 0]
  ];

  if (!reduce && "IntersectionObserver" in window && "animate" in Element.prototype) {
    var waiting = [];
    var play = function (group, animate) {
      group.moves.forEach(function (m) {
        m.el.style.opacity = "";
        if (!animate) return;
        if (m.how.origin) m.el.style.transformOrigin = m.how.origin;
        m.el.animate(m.how.frames, { duration: m.how.ms, delay: m.delay, easing: FLOAT, fill: "backwards" });
      });
      waiting = waiting.filter(function (g) { return g !== group; });
      seen.unobserve(group.el);
    };
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var group = waiting.filter(function (g) { return g.el === entry.target; })[0];
        if (!group) return;
        if (entry.isIntersecting) play(group, true);
        else if (entry.boundingClientRect.bottom < 0) play(group, false); // jumped past it
      });
    }, { threshold: .2, rootMargin: "0px 0px -8% 0px" });

    ARRIVALS.forEach(function (rule) {
      Array.prototype.forEach.call(document.querySelectorAll(rule[0]), function (el, nth) {
        if (el.getBoundingClientRect().top < window.innerHeight) return;
        var group = waiting.filter(function (g) { return g.el === el; })[0];
        if (!group) { group = { el: el, moves: [] }; waiting.push(group); }
        // Steps sit side by side, so each starts a beat after the one before.
        var first = rule[4] + (rule[0] === ".step" ? nth * 200 : 0);
        Array.prototype.forEach.call(rule[1] ? el.querySelectorAll(rule[1]) : [el], function (item, i) {
          var how = rule[2] || grow(item.classList.contains("chat-from") ? "top right" : "top left");
          if (!how.visible) item.style.opacity = "0";
          group.moves.push({ el: item, how: how, delay: first + i * rule[3] });
        });
      });
    });
    waiting.slice().forEach(function (group) { if (group.moves.length) seen.observe(group.el); });
    // Paper shows everything.
    window.addEventListener("beforeprint", function () {
      waiting.slice().forEach(function (group) { play(group, false); });
    });
  }

  // ---------- Mailchimp signup (JSONP, stays on the page) ----------
  var form = document.getElementById("signup");
  var statusEl = document.getElementById("signup-status");
  var T = {
    ko: {
      sending: "보내는 중이에요…",
      ok: "확인 메일을 보냈어요. 메일함에서 링크를 눌러 주시면 등록이 끝나요.",
      already: "이미 등록된 이메일이에요. 출시 소식을 보내 드릴게요.",
      invalid: "이메일 주소를 다시 확인해 주세요.",
      tooMany: "신청이 너무 잦아요. 5분쯤 뒤에 다시 시도해 주세요.",
      fail: "지금은 등록하지 못했어요. 잠시 후 다시 시도해 주세요."
    },
    en: {
      sending: "Sending…",
      ok: "Check your inbox and tap the link in our email to confirm.",
      already: "You’re already on the list. We’ll let you know at launch.",
      invalid: "Please check your email address.",
      tooMany: "Too many attempts. Please try again in about 5 minutes.",
      fail: "We couldn’t sign you up just now. Please try again in a moment."
    }
  }[lang];

  function say(msg, kind) {
    statusEl.textContent = msg;
    statusEl.className = "status" + (kind ? " is-" + kind : "");
    void statusEl.offsetWidth; // so the same message arrives again
    statusEl.classList.add("is-new");
  }

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var email = form.elements.EMAIL.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { say(T.invalid, "err"); form.elements.EMAIL.focus(); return; }

      var btn = form.querySelector("button");
      btn.disabled = true;
      say(T.sending);

      var cb = "ptmc" + Date.now();
      var params = new URLSearchParams();
      Array.prototype.forEach.call(form.elements, function (el) {
        if (el.name) params.append(el.name, el.value.trim());
      });
      params.append("c", cb);
      var url = MAILCHIMP_URL.replace("/post?", "/post-json?") + "&" + params.toString();

      var script = document.createElement("script");
      var done = false;
      function finish() {
        done = true; btn.disabled = false;
        try { delete window[cb]; } catch (x) { window[cb] = undefined; }
        if (script.parentNode) script.parentNode.removeChild(script);
      }
      window[cb] = function (res) {
        finish();
        var msg = String((res && res.msg) || "").toLowerCase();
        if (res && res.result === "success") { say(T.ok, "ok"); form.reset(); }
        else if (msg.indexOf("already") !== -1) { say(T.already, "ok"); }
        else if (msg.indexOf("too many") !== -1) { say(T.tooMany, "err"); }
        else if (msg.indexOf("email") !== -1 && msg.indexOf("invalid") !== -1) { say(T.invalid, "err"); }
        else { say(T.fail, "err"); }
      };
      script.onerror = function () { if (!done) { finish(); say(T.fail, "err"); } };
      setTimeout(function () { if (!done) { finish(); say(T.fail, "err"); } }, 12000);
      script.src = url;
      document.body.appendChild(script);
    });
  }
})();
