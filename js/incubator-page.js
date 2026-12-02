import {
  addISODays,
  buildTimeline,
  formatRu,
  groupTimeline,
  parseISODate,
  summarize,
  todayISO
} from "/js/incubator-model.js";
import { mountSubscribe } from "/js/subscribe.js";

const form = document.querySelector("#incubator-form");
const result = document.querySelector("#incubator-result");
const status = document.querySelector("#sub-status");
let catalog = null;
let current = null;

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function speciesById(id) {
  return catalog.species.find((item) => item.id === id) || null;
}

async function lettersFor(species) {
  if (!species.emails) return null;
  try {
    const response = await fetch(`/data/emails/${species.emails}.json`);
    if (!response.ok) return null;
    const json = await response.json();
    return json.messages || null;
  } catch {
    return null;
  }
}

function pills(item, passed) {
  const extra = item.day === passed ? `<span class="pill pill-now">Сейчас</span>` : "";
  const markers = item.markers.map((marker) => {
    const kind = marker.id === "lock" ? "pill-lock" : marker.id === "hatch" ? "pill-hatch" : "";
    return `<span class="pill ${kind}">${escapeHtml(marker.label)}</span>`;
  }).join("");
  return `<div class="pills">${extra}${markers}</div>`;
}

function renderTimeline(groups, passed) {
  return groups.map((group) => `
    <section class="stage">
      <h3>${escapeHtml(group.title)}</h3>
      <p>${escapeHtml(group.text)}</p>
      ${group.items.map((item) => `
        <div class="day${item.day === passed ? " is-today" : ""}">
          <div class="day-num">День ${item.day}</div>
          <div>
            <strong>${escapeHtml(item.subject)}</strong>
            ${item.text === group.text ? "" : `<p>${escapeHtml(item.text)}</p>`}
            ${pills(item, passed)}
            <details class="letter">
              <summary>Текст дневного письма</summary>
              <p>${escapeHtml(item.body)}</p>
            </details>
          </div>
        </div>`).join("")}
    </section>`).join("");
}

function renderSummary(species, summary) {
  const windowText = summary.early === summary.late
    ? formatRu(summary.typical)
    : `${formatRu(summary.early)} — ${formatRu(summary.late)}`;
  const candle = summary.candlingDates.length
    ? summary.candlingDates.map((item) => `${item.day}-й день, ${formatRu(item.date)}`).join("; ")
    : "для этого вида кладку лучше не просвечивать";
  const lockLabel = species.nest ? "Покой в гнезде" : "Локдаун";
  return `
    <div class="summary-grid">
      <article class="summary-card"><span>Типичный вывод</span><strong>${escapeHtml(formatRu(summary.typical))}</strong></article>
      <article class="summary-card"><span>Окно вывода</span><strong>${escapeHtml(windowText)}</strong></article>
      <article class="summary-card"><span>Овоскопия</span><strong>${escapeHtml(candle)}</strong></article>
      <article class="summary-card"><span>${lockLabel}</span><strong>с ${species.lockdown}-го дня, ${escapeHtml(formatRu(summary.lockdownDate))}</strong></article>
    </div>
    <p class="note">${escapeHtml(summary.progress)} ${escapeHtml(species.care)}</p>`;
}

function parkSubscribe() {
  const park = document.querySelector("#subscribe-park");
  const block = document.querySelector("#podpiska");
  if (park && block) {
    park.appendChild(block);
    block.hidden = true;
  }
}

async function render(speciesId, startValue) {
  const species = speciesById(speciesId);
  const start = parseISODate(startValue);
  if (!species || !start) {
    parkSubscribe();
    result.innerHTML = `<p class="note">Выберите вид и настоящую дату закладки между 2000 и 2100 годом.</p>`;
    current = null;
    return;
  }
  const letters = await lettersFor(species);
  const summary = summarize(species, start, todayISO());
  const timeline = buildTimeline(species, catalog.stages, letters);
  const groups = groupTimeline(timeline);
  const passed = summary.passed;
  current = {
    form: "pavhen-incubation",
    speciesId: species.id,
    speciesName: species.name,
    startDate: start,
    hatchDate: summary.typical,
    days: species.days,
    page: location.href
  };
  parkSubscribe();
  result.innerHTML = `
    <div class="result-card" id="rezultat">
      <h2>Срок для: ${escapeHtml(species.name)}</h2>
      <p>${escapeHtml(species.latin)}. Типичная длительность — ${species.days} суток${species.range[0] === species.range[1] ? "" : `, окно ${species.range[0]}–${species.range[1]}`}. День закладки считается нулевым: сутки 1 — следующий календарный день, типичный вывод — дата закладки плюс ${species.days} дней (${escapeHtml(formatRu(addISODays(start, species.days)))}).</p>
      ${renderSummary(species, summary)}
      <div id="subscribe-slot"></div>
      ${letters ? `<p>Дальше — тексты писем по суткам. Их же можно отправлять рассылкой.</p>` : `<p>Для этого вида письма собраны из стадий развития: отдельных писем на каждые сутки в архиве нет, есть честный каркас.</p>`}
      ${renderTimeline(groups, passed)}
      <p class="disclaimer">Срок зависит от вида, свежести яйца, температуры, влажности и поворота. Дата — ориентир, не обещание. Если птенец запищал раньше календаря, поворот останавливают сразу. Не вскрывайте скорлупу «чтобы помочь», пока не уверены, что сосуды уже сухие: ранняя помощь сушит птенца.</p>
    </div>`;
  const slot = document.querySelector("#subscribe-slot");
  const block = document.querySelector("#podpiska");
  if (slot && block) {
    slot.appendChild(block);
    block.hidden = false;
  }
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const top = Math.max(0, result.getBoundingClientRect().top + window.scrollY - 88);
  window.scrollTo({ top, behavior: reduce ? "auto" : "smooth" });
}

async function init() {
  if (!form || !result) return;
  const response = await fetch("/data/incubation.json");
  catalog = await response.json();
  const params = new URLSearchParams(location.search);
  let species = params.get("species") || "";
  let start = params.get("start") || "";
  if (!species || !start) {
    try {
      const saved = JSON.parse(sessionStorage.getItem("pavhen-incubator") || "null");
      if (saved) {
        species = species || saved.species;
        start = start || saved.start;
      }
    } catch {
      /* ignore broken storage */
    }
  }
  if (species && speciesById(species)) form.species.value = species;
  if (start && parseISODate(start)) form.start.value = start;
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const nextSpecies = form.species.value;
    const nextStart = form.start.value;
    const url = new URL(location.href);
    url.searchParams.set("species", nextSpecies);
    url.searchParams.set("start", nextStart);
    history.replaceState({}, "", url);
    try {
      sessionStorage.setItem("pavhen-incubator", JSON.stringify({ species: nextSpecies, start: nextStart }));
    } catch {
      /* ignore */
    }
    await render(nextSpecies, nextStart);
  });
  mountSubscribe(document.querySelector("#sub-form"), status, () => current);
  if (form.species.value && parseISODate(form.start.value)) {
    await render(form.species.value, form.start.value);
  }
}

init();
