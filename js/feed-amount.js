// Feed amount calculator by species (lemonstudiocy.com). Planning figures only.
const SPECIES = [
  { id: "hen", g: 113, en: "Laying hen" },
  { id: "rooster", g: 113, en: "Rooster or non-laying chicken" },
  { id: "peafowl", g: 170, en: "Adult peafowl (110–225 g)" },
  { id: "duck", g: 120, en: "Laying duck" },
  { id: "bigduck", g: 200, en: "Large duck, e.g. Pekin (estimate)" },
  { id: "quail", g: 28, en: "Adult quail (estimate)" },
];
const T = {
  en: { day: "Per day", week: "Per week", month: "Per 30 days", bag: "One bag lasts", days: "days", cost: "Feed cost per month", empty: "Enter at least one bird.", treats: "Treats, at most (10%)", water: "Water per day, roughly" },
};
const lang = document.documentElement.lang === "ru" ? "ru" : "en";
// Non-English strings live in the page itself: <script type="application/json" id="fa-i18n">
let i18n = null;
try { i18n = JSON.parse(document.getElementById("fa-i18n")?.textContent || "null"); } catch (e) { i18n = null; }
const t = Object.assign({}, T.en, i18n?.t || {});
const label = (s) => (i18n?.species?.[s.id]) || s.en;
const unitG = i18n?.gday || "g/day";
const form = document.getElementById("fa-form");
const out = document.getElementById("fa-result");
const U = Object.assign({ kg: "kg", g: "g", l: "l", ml: "ml" }, i18n?.units || {});
const big = (v) => (v / 1000).toLocaleString(lang, { maximumFractionDigits: 2 });
const fmt = (g) => (g >= 1000 ? big(g) + " " + U.kg : Math.round(g) + " " + U.g);
const fmtW = (ml) => (ml >= 1000 ? big(ml) + " " + U.l : Math.round(ml) + " " + U.ml);
const num = (id) => { const v = parseFloat(String(document.getElementById(id)?.value || "").replace(",", ".")); return Number.isFinite(v) && v > 0 ? v : 0; };

function rows() {
  return SPECIES.map((s) => `<div class="fa-row"><label>${label(s)}<input id="n-${s.id}" type="number" min="0" step="1" inputmode="numeric" value="${s.id === "hen" ? 6 : 0}"></label><label class="fa-g">${unitG}<input id="g-${s.id}" type="number" min="1" step="1" inputmode="numeric" value="${s.g}"></label></div>`).join("");
}
document.getElementById("fa-rows").innerHTML = rows();

function run(e) {
  if (e) e.preventDefault();
  let day = 0;
  for (const s of SPECIES) day += Math.round(num("n-" + s.id)) * (num("g-" + s.id) || s.g);
  if (!day) { out.innerHTML = `<p>${t.empty}</p>`; return; }
  const bag = (num("fa-bag") || 25) * 1000;
  const price = num("fa-price");
  const list = [
    [t.day, `<strong>${fmt(day)}</strong>`],
    [t.week, fmt(day * 7)],
    [t.month, fmt(day * 30)],
    [t.bag, `${Math.floor(bag / day)} ${t.days}`],
    [t.treats, fmt(day * 0.1)],
    [t.water, `${fmtW(day * 2)} – ${fmtW(day * 3)}`],
  ];
  if (price) list.push([t.cost, "€" + ((day * 30 / bag) * price).toFixed(2)]);
  out.innerHTML = "<table><tbody>" + list.map(([a, b]) => `<tr><th>${a}</th><td>${b}</td></tr>`).join("") + "</tbody></table>";
  if (window.gtag) window.gtag("event", "calculator_use", { calculator: "feed_amount_by_species" });
}
form.addEventListener("submit", run);
form.addEventListener("input", () => run());
run();
