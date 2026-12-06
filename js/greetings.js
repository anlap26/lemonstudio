// Order form for the Pava Christmas greetings page. No backend: it builds a mailto.
(function () {
  var cfgEl = document.getElementById("gr-config");
  var form = document.getElementById("gr-form");
  if (!cfgEl || !form) return;
  var cfg = JSON.parse(cfgEl.textContent);
  var $ = function (id) { return document.getElementById(id); };
  var pkg = $("gr-pkg"), msg = $("gr-msg"), left = $("gr-left"), total = $("gr-total");
  var date = $("gr-date"), pay = $("gr-pay"), err = $("gr-error");
  var boxes = Array.prototype.slice.call(form.querySelectorAll("input[name=addon]"));

  function count() { return pkg.value === "pack10" ? 10 : pkg.value === "pack5" ? 5 : 1; }
  function selected() { return boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; }); }
  function sum() {
    var n = count(), t = cfg.prices[pkg.value];
    selected().forEach(function (k) { t += k === "express" ? cfg.prices.express : cfg.prices[k] * n; });
    return t;
  }
  function money(n) { return cfg.symbol + n; }
  function refresh() {
    total.textContent = money(sum());
    left.textContent = (cfg.maxChars - msg.value.length) + " " + cfg.charsLeft;
  }

  var today = new Date();
  today.setMinutes(today.getMinutes() - today.getTimezoneOffset());
  date.min = today.toISOString().slice(0, 10);

  form.addEventListener("input", refresh);
  form.addEventListener("change", refresh);
  Array.prototype.forEach.call(document.querySelectorAll("[data-pick]"), function (a) {
    a.addEventListener("click", function () { pkg.value = a.getAttribute("data-pick"); refresh(); });
  });

  function orderText() {
    var L = cfg.labels, a = selected().map(function (k) { return cfg.addonNames[k]; });
    return [
      cfg.intro, "",
      L.pkg + ": " + cfg.pkgNames[pkg.value],
      L.name + ": " + $("gr-name").value.trim(),
      L.email + ": " + $("gr-email").value.trim(),
      L.rec + ": " + $("gr-rec").value.trim().replace(/\s*\n\s*/g, "; "),
      L.msg + ": " + (msg.value.trim() || cfg.blank),
      L.addons + ": " + (a.length ? a.join(", ") : cfg.none),
      L.date + ": " + (date.value || "-"),
      L.total + ": " + money(sum())
    ].join("\n");
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var ok = $("gr-name").value.trim() && /\S+@\S+\.\S+/.test($("gr-email").value) && $("gr-rec").value.trim();
    err.hidden = !!ok;
    if (!ok) return;
    var body = orderText();
    $("gr-copybox").value = body;
    pay.hidden = false;
    pay.focus();
    pay.scrollIntoView({ behavior: "smooth", block: "start" });
    if (window.gtag) { try { window.gtag("event", "greeting_order_started", { value: sum(), currency: "EUR" }); } catch (e) {} }
    window.location.href = "mailto:" + cfg.email + "?subject=" + encodeURIComponent(cfg.subject + " - " + $("gr-name").value.trim()) +
      "&body=" + encodeURIComponent(body);
  });

  $("gr-copy").addEventListener("click", function () {
    var box = $("gr-copybox"), btn = this, old = cfg.copy;
    var done = function () { btn.textContent = cfg.copied; setTimeout(function () { btn.textContent = old; }, 2000); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(box.value).then(done, function () { box.select(); document.execCommand("copy"); done(); });
    } else { box.select(); document.execCommand("copy"); done(); }
  });

  refresh();
})();
