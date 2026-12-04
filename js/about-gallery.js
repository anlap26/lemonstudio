function isSafePath(path) {
  return typeof path === "string" && path.startsWith("/assets/") && !path.includes("..");
}

function videoEl(item) {
  const video = document.createElement("video");
  video.controls = true;
  video.muted = true;
  video.defaultMuted = true;
  video.setAttribute("muted", "");
  video.playsInline = true;
  video.setAttribute("playsinline", "");
  video.preload = "none";
  if (item.poster && isSafePath(item.poster)) video.poster = item.poster;
  if (item.width) video.width = item.width;
  if (item.height) video.height = item.height;
  if (item.alt) video.setAttribute("aria-label", item.alt);
  if (item.src && isSafePath(item.src)) {
    const source = document.createElement("source");
    source.src = item.src;
    source.type = "video/mp4";
    video.appendChild(source);
  }
  return video;
}

function imageEl(item) {
  const image = document.createElement("img");
  if (item.src && isSafePath(item.src)) image.src = item.src;
  image.alt = item.alt || "";
  image.setAttribute("data-pin-description", (item.caption || item.alt || "") + " — Pava, Hen & Rooster, Cyprus sanctuary");
  if (item.width) image.width = item.width;
  if (item.height) image.height = item.height;
  image.loading = "lazy";
  image.decoding = "async";
  return image;
}

function figureEl(item) {
  const figure = document.createElement("figure");
  figure.className = "story-gallery-item";
  if (item.id) figure.dataset.galleryId = item.id;
  if (item.type === "video") figure.appendChild(videoEl(item));
  else figure.appendChild(imageEl(item));
  if (item.caption) {
    const caption = document.createElement("figcaption");
    caption.textContent = item.caption;
    figure.appendChild(caption);
  }
  return figure;
}

export async function mountAboutGallery() {
  const root = document.querySelector("[data-about-gallery]");
  if (!root) return;
  const grid = root.querySelector(".story-gallery-grid");
  if (!grid) return;
  try {
    const response = await fetch("/data/about-gallery.json", { cache: "no-cache" });
    if (!response.ok) return;
    const data = await response.json();
    if (!data || !Array.isArray(data.items) || data.items.length === 0) return;
    const fragment = document.createDocumentFragment();
    data.items.forEach((item) => {
      if (!item || (item.type !== "video" && item.type !== "image")) return;
      if (!isSafePath(item.src)) return;
      if (item.heading) {
        const heading = document.createElement("h3");
        heading.className = "story-gallery-heading";
        heading.textContent = item.heading;
        fragment.appendChild(heading);
      }
      fragment.appendChild(figureEl(item));
    });
    if (!fragment.childNodes.length) return;
    grid.replaceChildren(fragment);
  } catch {
    /* Keep the figures already in the page. */
  }
}
