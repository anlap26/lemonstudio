const FADE_MS = 700;

function reducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

function desktopBlur() {
  return window.matchMedia("(min-width: 761px)").matches;
}

function applyPoster(stack, slot) {
  if (stack.querySelector(".poster-still")) return;
  const fallback = stack.querySelector(".media-fallback");
  if (!fallback || !slot || !slot.poster) return;
  const image = new Image();
  image.onload = () => {
    fallback.style.backgroundImage = `linear-gradient(90deg, rgba(8,20,17,.72), rgba(8,20,17,.28)), url("${slot.poster}")`;
    fallback.style.backgroundSize = "cover";
    fallback.style.backgroundPosition = "center";
  };
  image.decoding = "async";
  image.src = slot.poster;
}

function makeVideo(className) {
  const video = document.createElement("video");
  video.className = className;
  video.muted = true;
  video.defaultMuted = true;
  video.playsInline = true;
  video.setAttribute("muted", "");
  video.setAttribute("playsinline", "");
  video.preload = "none";
  video.setAttribute("aria-hidden", "true");
  video.tabIndex = -1;
  video.disablePictureInPicture = true;
  return video;
}

function assign(video, slot) {
  if (!video) return;
  video.pause();
  while (video.firstChild) video.removeChild(video.firstChild);
  if (slot.webm) {
    const source = document.createElement("source");
    source.src = slot.webm;
    source.type = "video/webm";
    video.appendChild(source);
  }
  if (slot.mp4) {
    const source = document.createElement("source");
    source.src = slot.mp4;
    source.type = "video/mp4";
    video.appendChild(source);
  }
  video.poster = slot.poster || "";
  video.load();
}

function createLayer(withBlur) {
  const wrap = document.createElement("div");
  wrap.className = "video-layer";
  const blur = withBlur ? makeVideo("video-blur") : null;
  const sharp = makeVideo("video-sharp");
  if (blur) wrap.appendChild(blur);
  wrap.appendChild(sharp);
  return { wrap, blur, sharp };
}

function loadSlot(layer, slot) {
  assign(layer.sharp, slot);
  assign(layer.blur, slot);
}

function playLayer(layer) {
  [layer.blur, layer.sharp].forEach((video) => {
    if (!video) return;
    try { video.currentTime = 0; } catch { /* not ready */ }
    const pending = video.play();
    if (pending && typeof pending.catch === "function") pending.catch(() => {});
  });
}

function playGroup(stack, slots, withBlur) {
  const layers = [];
  for (let i = 0; i < (slots.length > 1 ? 2 : 1); i += 1) {
    const layer = createLayer(withBlur);
    stack.appendChild(layer.wrap);
    layers.push(layer);
  }
  let timer = 0;
  let alive = true;

  function stop(layer) {
    [layer.blur, layer.sharp].forEach((video) => video && video.pause());
  }

  function activate(index) {
    layers.forEach((layer, layerIndex) => {
      layer.wrap.classList.toggle("is-active", layerIndex === index);
    });
  }

  function whenReady(video, fn) {
    if (video.readyState >= 2) fn();
    else video.addEventListener("loadeddata", fn, { once: true });
  }

  function schedule(layerIndex, slotIndex) {
    if (!alive || slots.length < 2) return;
    const video = layers[layerIndex].sharp;
    const arm = () => {
      const duration = Number.isFinite(video.duration) && video.duration > 0 ? video.duration : 8;
      const wait = Math.max(2800, (duration - 0.7) * 1000);
      window.clearTimeout(timer);
      timer = window.setTimeout(() => crossfade(layerIndex, slotIndex), wait);
    };
    if (video.readyState >= 1) arm();
    else video.addEventListener("loadedmetadata", arm, { once: true });
  }

  function crossfade(layerIndex, slotIndex) {
    if (!alive) return;
    const nextSlot = (slotIndex + 1) % slots.length;
    const nextLayer = (layerIndex + 1) % layers.length;
    loadSlot(layers[nextLayer], slots[nextSlot]);
    whenReady(layers[nextLayer].sharp, () => {
      if (!alive) return;
      playLayer(layers[nextLayer]);
      window.setTimeout(() => {
        activate(nextLayer);
        window.setTimeout(() => stop(layers[layerIndex]), FADE_MS);
        schedule(nextLayer, nextSlot);
      }, 80);
    });
  }

  loadSlot(layers[0], slots[0]);
  if (slots.length === 1) {
    layers[0].sharp.loop = true;
    if (layers[0].blur) layers[0].blur.loop = true;
  }
  whenReady(layers[0].sharp, () => {
    playLayer(layers[0]);
    activate(0);
    schedule(0, 0);
  });
  layers[0].sharp.addEventListener("error", () => {
    if (slots.length < 2) return;
    crossfade(0, 0);
  });

  window.addEventListener("pagehide", () => {
    alive = false;
    window.clearTimeout(timer);
  }, { once: true });
}

export async function mountVideos() {
  const nodes = document.querySelectorAll("[data-video-slot]");
  if (!nodes.length) return;
  let data;
  try {
    const response = await fetch("/data/videos.json");
    if (!response.ok) return;
    data = await response.json();
  } catch {
    return;
  }
  const still = reducedMotion();
  const withBlur = desktopBlur();
  nodes.forEach((node) => {
    const group = node.getAttribute("data-video-slot");
    const stack = node.querySelector(".media-stack") || node;
    const slots = (data.slots || []).filter((slot) => slot.group === group && slot.mp4);
    if (!slots.length) return;
    applyPoster(stack, slots[0]);
    if (still) return;
    const start = () => playGroup(stack, slots, withBlur);
    if ("requestIdleCallback" in window) window.requestIdleCallback(start, { timeout: 1500 });
    else window.setTimeout(start, 600);
  });
}
