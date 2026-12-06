/* Copy buttons for ready-made greeting texts. No dependencies. */
(function () {
  function fallback(text) {
    var ta = document.createElement("textarea");
    ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest && ev.target.closest(".xm-copy");
    if (!btn) return;
    var box = btn.closest(".xm-text");
    var text = box.querySelector("p").textContent.trim();
    var done = function () {
      var old = btn.getAttribute("data-label");
      btn.textContent = btn.getAttribute("data-done"); btn.classList.add("is-done");
      setTimeout(function () { btn.textContent = old; btn.classList.remove("is-done"); }, 1800);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text); done(); });
    } else { fallback(text); done(); }
  });
})();
