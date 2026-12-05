import { addISODays, calendarDiff, parseISODate, stageForDay, todayISO } from "/js/incubator-model.js";

const dataEl = document.querySelector("#candling-data");
const form = document.querySelector("#candle-form");
const out = document.querySelector("#candle-result");

if (dataEl && form && out) {
  const data = JSON.parse(dataEl.textContent);
  const ui = data.ui;
  const lang = document.documentElement.lang || "en";

  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const fmt = (iso) => {
    const [y, m, d] = iso.split("-").map(Number);
    return new Intl.DateTimeFormat(lang === "ru" ? "ru-RU" : "en-GB", { weekday: "short", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })
      .format(new Date(Date.UTC(y, m - 1, d)));
  };
  const tpl = (s, vars) => s.replace(/\{(\w+)\}/g, (_, k) => (vars[k] === undefined ? "" : vars[k]));

  function render(speciesId, startISO, dayInput) {
    const sp = data.species.find((s) => s.id === speciesId);
    if (!sp) { out.innerHTML = ""; return; }
    let day = null;
    if (startISO) day = calendarDiff(startISO, todayISO());
    else if (dayInput !== null && dayInput !== "" && !Number.isNaN(Number(dayInput))) day = Math.round(Number(dayInput));
    if (day === null) { out.innerHTML = `<p class="note">${esc(ui.need)}</p>`; return; }

    const dateOf = (n) => (startISO ? ` (${fmt(addISODays(startISO, n))})` : "");
    const parts = [];
    if (day < 1) {
      parts.push(`<h3>${esc(ui.notStarted)}</h3><p>${esc(tpl(ui.firstCandle, { day: sp.candling[0] }))}${esc(dateOf(sp.candling[0]))}</p>`);
    } else if (day > sp.days) {
      parts.push(`<h3>${esc(tpl(ui.pastHatch, { name: sp.name, days: sp.days }))}</h3><p>${esc(tpl(ui.window, { a: sp.range[0], b: sp.range[1] }))}</p>`);
    } else {
      const stage = stageForDay(day, sp.days, data.stages);
      parts.push(`<p class="eyebrow">${esc(sp.name)}${esc(dateOf(day))}</p><h3>${esc(tpl(ui.dayOf, { day, total: sp.days }))}: ${esc(stage.title)}</h3><p>${esc(stage.text)}</p>`);
      let action;
      if (day > sp.lockdown) action = ui.afterLock;
      else if (day === sp.lockdown) action = ui.lockToday;
      else if (sp.candling.includes(day)) action = ui.candleToday;
      else {
        const next = sp.candling.find((c) => c > day);
        action = next ? tpl(ui.nextCandle, { day: next, left: next - day }) + dateOf(next) : tpl(ui.noMoreCandle, { lock: sp.lockdown });
      }
      parts.push(`<p><strong>${esc(ui.today)}:</strong> ${esc(action)}</p>`);
    }
    const bits = [
      tpl(ui.candleDays, { days: sp.candling.join(", ") }),
      tpl(ui.lockDay, { day: sp.lockdown }) + dateOf(sp.lockdown),
      tpl(ui.hatch, { days: sp.days }) + dateOf(sp.days),
      sp.range[0] !== sp.range[1] ? tpl(ui.window, { a: sp.range[0], b: sp.range[1] }) : ""
    ].filter(Boolean);
    parts.push(`<ul class="result-list">${bits.map((b) => `<li>${esc(b)}</li>`).join("")}</ul>`);
    out.innerHTML = `<div class="result-card">${parts.join("")}</div>`;
  }

  function read() {
    const fd = new FormData(form);
    return [fd.get("species"), fd.get("start") ? parseISODate(fd.get("start")) : null, fd.get("day")];
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const [s, start, day] = read();
    render(s, start, day);
    const url = new URL(window.location.href);
    url.searchParams.set("species", s);
    if (start) { url.searchParams.set("start", start); url.searchParams.delete("day"); }
    else if (day) { url.searchParams.set("day", day); url.searchParams.delete("start"); }
    window.history.replaceState(null, "", url);
  });
  const params = new URLSearchParams(window.location.search);
  if (params.get("species")) {
    form.elements.species.value = params.get("species");
    if (params.get("start")) form.elements.start.value = params.get("start");
    if (params.get("day")) form.elements.day.value = params.get("day");
    const [s, start, day] = read();
    if (s) render(s, start, day);
  }
}
