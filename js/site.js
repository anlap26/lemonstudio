import { config } from "/js/config.js";
import { mountVideos } from "/js/videos.js";
import { mountAds } from "/js/ads.js";
import { mountAboutGallery } from "/js/about-gallery.js";
import { mountShareBars } from "/js/share-bar.js";

function setupNav() {
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.querySelector(".site-nav");
  if (!toggle || !nav) return;
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.classList.toggle("nav-open", open);
  });
  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      document.body.classList.remove("nav-open");
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && nav.classList.contains("is-open")) {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
      document.body.classList.remove("nav-open");
      toggle.focus();
    }
  });
  const path = location.pathname.replace(/index\.html$/, "");
  nav.querySelectorAll("a").forEach((link) => {
    const href = new URL(link.getAttribute("href"), location.origin).pathname;
    if (href === path) link.setAttribute("aria-current", "page");
  });
}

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
  if (!ok) throw new Error("copy");
}

function setupShare() {
  document.querySelectorAll("[data-share]").forEach((button) => {
    const status = button.parentElement.querySelector("[data-share-status]");
    button.addEventListener("click", async () => {
      const payload = { title: document.title, text: "Pava, Hen & Rooster — a bird yard in Cyprus", url: location.href };
      try {
        if (navigator.share) {
          await navigator.share(payload);
          if (status) status.textContent = "Share sheet opened.";
          return;
        }
        await copyText(location.href);
        if (status) status.textContent = "Link copied. Paste it into a message.";
      } catch (error) {
        if (error && error.name === "AbortError") return;
        try {
          await copyText(location.href);
          if (status) status.textContent = "Link copied. Paste it into a message.";
        } catch {
          if (status) status.textContent = location.href;
        }
      }
    });
  });
}


function setupIncubatorCard() {
  const video = document.querySelector(".incubator-card video");
  if (!video) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    video.removeAttribute("autoplay");
    video.pause();
  }
}

setupNav();
setupShare();
mountVideos();
mountAds(config);
mountAboutGallery();
mountShareBars();
setupIncubatorCard();

export { config };
