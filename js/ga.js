(function () {
  var ID = "G-PFWHYJ4X2D";
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = window.gtag || gtag;
  gtag("js", new Date());
  gtag("config", ID);
  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);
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
