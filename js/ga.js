(function () {
  var ID = "G-PFWHYJ4X2D";
  var KEY = "lemonstudiocy-consent";
  var COPY = {
    en: {
      title: "Cookies",
      text: "Cookies stay off until you accept. Before that, Google may count visits anonymously, without cookies.",
      policy: "Cookie policy",
      accept: "Accept",
      reject: "Reject",
      settings: "Cookie settings",
      href: "/cookies/"
    },
    es: {
      title: "Cookies",
      text: "Las cookies siguen desactivadas hasta que aceptes. Antes, Google puede contar las visitas de forma anónima, sin cookies.",
      policy: "Política de cookies",
      accept: "Aceptar",
      reject: "Rechazar",
      settings: "Ajustes de cookies",
      href: "/es/cookies/"
    },
    pt: {
      title: "Cookies",
      text: "Os cookies ficam desativados até você aceitar. Antes disso, o Google pode contar as visitas de forma anônima, sem cookies.",
      policy: "Política de cookies",
      accept: "Aceitar",
      reject: "Recusar",
      settings: "Definições de cookies",
      href: "/pt/cookies/"
    },
    de: {
      title: "Cookies",
      text: "Cookies bleiben aus, bis Sie zustimmen. Bis dahin kann Google Besuche anonym und ohne Cookies zählen.",
      policy: "Cookie-Richtlinie",
      accept: "Akzeptieren",
      reject: "Ablehnen",
      settings: "Cookie-Einstellungen",
      href: "/de/cookies/"
    },
    fr: {
      title: "Cookies",
      text: "Les cookies restent désactivés tant que vous n'avez pas accepté. D'ici là, Google peut compter les visites de façon anonyme, sans cookies.",
      policy: "Politique relative aux cookies",
      accept: "Accepter",
      reject: "Refuser",
      settings: "Paramètres des cookies",
      href: "/fr/cookies/"
    },
    ru: {
      title: "Файлы cookie",
      text: "Cookie выключены, пока вы не согласитесь. До этого Google может анонимно считать визиты без cookie.",
      policy: "Политика cookie",
      accept: "Принять",
      reject: "Отклонить",
      settings: "Настройки cookie",
      href: "/privacy/#cookies"
    }
  };

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }

  function lang() {
    var path = (location.pathname || "").toLowerCase();
    var m = path.match(/^\/(es|pt|de|fr|ru)(\/|$)/);
    var code = m ? m[1] : (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
    return COPY[code] ? code : "en";
  }

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;

  gtag("consent", "default", {
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
    analytics_storage: "denied",
    wait_for_update: 500
  });
  gtag("set", "ads_data_redaction", true);
  gtag("set", "url_passthrough", false);

  var saved = "";
  try { saved = localStorage.getItem(KEY) || ""; } catch (err) {}
  if (saved === "accepted") {
    gtag("consent", "update", {
      ad_storage: "granted",
      ad_user_data: "granted",
      ad_personalization: "granted",
      analytics_storage: "granted"
    });
  }

  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);
  gtag("js", new Date());
  gtag("config", ID);

  function apply(value) {
    var state = value === "accepted" ? "granted" : "denied";
    gtag("consent", "update", {
      ad_storage: state,
      ad_user_data: state,
      ad_personalization: state,
      analytics_storage: state
    });
    try { localStorage.setItem(KEY, value); } catch (err) {}
    var banner = document.getElementById("cookie-banner");
    if (banner) { banner.hidden = true; pad(); }
  }

  function pad() {
    var banner = document.getElementById("cookie-banner");
    if (banner) document.body.style.paddingBottom = banner.hidden ? "" : banner.offsetHeight + "px";
  }
  window.addEventListener("resize", pad);

  function show(focus) {
    var banner = document.getElementById("cookie-banner");
    if (!banner) return;
    banner.hidden = false;
    pad();
    var first = banner.querySelector("[data-consent]");
    if (focus && first) first.focus();
  }

  function mount() {
    var t = COPY[lang()];
    if (!document.getElementById("cookie-banner")) {
      var box = document.createElement("div");
      box.id = "cookie-banner";
      box.className = "cookiebanner";
      box.hidden = true;
      box.setAttribute("role", "region");
      box.setAttribute("aria-label", t.title);
      box.innerHTML = '<div class="cookie-inner">' +
        "<p>" + esc(t.text) + ' <a href="' + esc(t.href) + '">' + esc(t.policy) + "</a></p>" +
        '<div class="cookie-actions"><button type="button" data-consent="rejected">' + esc(t.reject) + "</button>" +
        '<button type="button" data-consent="accepted">' + esc(t.accept) + "</button></div></div>";
      document.body.appendChild(box);
      box.addEventListener("click", function (ev) {
        var btn = ev.target.closest("[data-consent]");
        if (!btn) return;
        apply(btn.getAttribute("data-consent"));
      });
    }
    var nav = document.querySelector(".footer-nav, .site-footer nav, footer nav");
    if (nav && !nav.querySelector("[data-cookie-settings]")) {
      var a = document.createElement("a");
      a.href = t.href;
      a.setAttribute("data-cookie-settings", "");
      a.textContent = t.settings;
      nav.appendChild(a);
    }
    document.querySelectorAll("[data-cookie-settings]").forEach(function (el) {
      if (el.getAttribute("data-cookie-bound")) return;
      el.setAttribute("data-cookie-bound", "1");
      el.addEventListener("click", function (ev) {
        ev.preventDefault();
        show(true);
      });
    });
    if (saved !== "accepted" && saved !== "rejected") show();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", mount);
  else mount();

  document.addEventListener("click", function (ev) {
    var a = ev.target && ev.target.closest && ev.target.closest("a[href]");
    if (!a || a.href.indexOf("whydonate.com") === -1) return;
    if (typeof window.gtag === "function") {
      window.gtag("event", "donate_click", {
        link_url: a.href,
        link_text: (a.textContent || "").trim().slice(0, 80)
      });
    }
  });
})();
