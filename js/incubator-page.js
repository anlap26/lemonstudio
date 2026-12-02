import {
  addISODays,
  buildTimeline,
  formatDate,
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
  const extra = item.day === passed ? `<span class="pill pill-now">Now</span>` : "";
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
          <div class="day-num">Day ${item.day}</div>
          <div>
            <strong>${escapeHtml(item.subject)}</strong>
            ${item.text === group.text ? "" : `<p>${escapeHtml(item.text)}</p>`}
            ${pills(item, passed)}
            <details class="letter">
              <summary>Daily letter</summary>
              <p>${escapeHtml(item.body)}</p>
            </details>
          </div>
        </div>`).join("")}
    </section>`).join("");
}

function renderSummary(species, summary) {
  const windowText = summary.early === summary.late
    ? formatDate(summary.typical)
    : `${formatDate(summary.early)} — ${formatDate(summary.late)}`;
  const candle = summary.candlingDates.length
    ? summary.candlingDates.map((item) => `day ${item.day}, ${formatDate(item.date)}`).join("; ")
    : "better not to candle this species";
  const lockLabel = species.nest ? "Leave the nest" : "Lockdown";
  return `
    <div class="summary-grid">
      <article class="summary-card"><span>Typical hatch</span><strong>${escapeHtml(formatDate(summary.typical))}</strong></article>
      <article class="summary-card"><span>Hatch window</span><strong>${escapeHtml(windowText)}</strong></article>
      <article class="summary-card"><span>Candling</span><strong>${escapeHtml(candle)}</strong></article>
      <article class="summary-card"><span>${lockLabel}</span><strong>from day ${species.lockdown}, ${escapeHtml(formatDate(summary.lockdownDate))}</strong></article>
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
    result.innerHTML = `<p class="note">Choose a species and a real set date between the years 2000 and 2100.</p>`;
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
      <h2>Schedule for ${escapeHtml(species.name)}</h2>
      <p>${escapeHtml(species.latin)}. Typical length is ${species.days} days${species.range[0] === species.range[1] ? "" : `, window ${species.range[0]}–${species.range[1]}`}. Set day counts as day 0. Day 1 is the next calendar day. The typical hatch is the set date plus ${species.days} days (${escapeHtml(formatDate(addISODays(start, species.days)))}).</p>
      ${renderSummary(species, summary)}
      <div id="subscribe-slot"></div>
      ${letters ? `<p>Below are the day-by-day letters. The same copy is what a mailing list would send.</p>` : `<p>Letters for this species are built from the development stages. There is no separate letter file for every day, just an honest outline.</p>`}
      ${renderTimeline(groups, passed)}
      <p class="disclaimer">The date depends on species, egg freshness, temperature, humidity, and turning. It is a guide, not a promise. If a chick calls early, stop turning that egg at once. Do not chip the shell to help until the vessels in it have dried. Early help dries the chick out.</p>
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
