/**
 * Share bar: Pinterest, Facebook, Reddit, X, Copy Link, and the Web Share API on phones.
 * The links are real <a href> elements in the HTML, so they work without JavaScript.
 * This script only adds the "Copied!" state and the optional native share button.
 * No layout shift: every control is already in the page, and the native share cell
 * keeps its space (visibility toggles, not display).
 */

async function copyText(text) {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(text);
    return;
  }
  const area = document.createElement("textarea");
  area.value = text;
  area.setAttribute("readonly", "");
  area.style.position = "fixed";
  area.style.left = "-9999px";
  document.body.appendChild(area);
  area.select();
  const ok = document.execCommand("copy");
  area.remove();
  if (!ok) throw new Error("copy failed");
}

function setupBar(bar) {
  const url = bar.dataset.shareUrl || location.href;
  const title = bar.dataset.shareTitle || document.title;
  const text = bar.dataset.shareText || title;
  const status = bar.querySelector("[data-share-bar-status]");
  const copy = bar.querySelector("[data-share-copy]");
  const more = bar.querySelector("[data-share-native]");

  if (copy) {
    const label = copy.querySelector("[data-share-copy-label]");
    const idle = label ? label.textContent : "Copy Link";
    let timer = 0;
    copy.addEventListener("click", async () => {
      window.clearTimeout(timer);
      try {
        await copyText(url);
        copy.classList.add("is-copied");
        if (label) label.textContent = "Copied!";
        if (status) status.textContent = "Link copied to the clipboard.";
      } catch {
        if (label) label.textContent = "Press Ctrl+C";
        if (status) status.textContent = "Copy failed. The link is: " + url;
      }
      timer = window.setTimeout(() => {
        copy.classList.remove("is-copied");
        if (label) label.textContent = idle;
      }, 2400);
    });
  }

  if (more && typeof navigator.share === "function") {
    more.classList.add("is-ready");
    more.removeAttribute("aria-hidden");
    more.removeAttribute("tabindex");
    more.addEventListener("click", async () => {
      try {
        await navigator.share({ title, text, url });
      } catch (error) {
        if (error && error.name === "AbortError") return;
        if (status) status.textContent = "Sharing is not available here. Use Copy Link.";
      }
    });
  }
}

export function mountShareBars() {
  document.querySelectorAll("[data-share-bar]").forEach(setupBar);
}
