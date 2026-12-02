export function mountAds(config) {
  const client = (config.adsense && config.adsense.client ? config.adsense.client : "").trim();
  const slots = (config.adsense && config.adsense.slots) || {};
  const nodes = [...document.querySelectorAll("[data-ad-slot]")];
  if (!client.startsWith("ca-pub-")) {
    nodes.forEach((node) => node.remove());
    return;
  }
  const script = document.createElement("script");
  script.async = true;
  script.src = `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${encodeURIComponent(client)}`;
  script.crossOrigin = "anonymous";
  document.head.appendChild(script);
  nodes.forEach((node) => {
    const key = node.getAttribute("data-ad-slot");
    const slot = (slots[key] || "").trim();
    if (!slot) {
      node.remove();
      return;
    }
    const ins = document.createElement("ins");
    ins.className = "adsbygoogle";
    ins.style.display = "block";
    ins.setAttribute("data-ad-client", client);
    ins.setAttribute("data-ad-slot", slot);
    ins.setAttribute("data-ad-format", "rectangle");
    ins.setAttribute("data-full-width-responsive", "true");
    node.appendChild(ins);
    try {
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    } catch {
      node.remove();
    }
  });
}
