export function parseISODate(iso) {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(iso || ""));
  if (!match) return null;
  const year = Number(match[1]);
  const month = Number(match[2]);
  const day = Number(match[3]);
  if (year < 2000 || year > 2100) return null;
  const date = new Date(Date.UTC(year, month - 1, day));
  if (date.getUTCFullYear() !== year || date.getUTCMonth() !== month - 1 || date.getUTCDate() !== day) return null;
  return `${match[1]}-${match[2]}-${match[3]}`;
}

export function todayISO(now = new Date()) {
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

export function addISODays(iso, days) {
  const [year, month, day] = iso.split("-").map(Number);
  const date = new Date(Date.UTC(year, month - 1, day + days));
  return date.toISOString().slice(0, 10);
}

export function calendarDiff(startISO, today) {
  const start = Date.parse(`${startISO}T00:00:00Z`);
  const end = Date.parse(`${today}T00:00:00Z`);
  return Math.round((end - start) / 86400000);
}

export function formatRu(iso) {
  const [year, month, day] = iso.split("-").map(Number);
  return new Intl.DateTimeFormat("ru-RU", {
    weekday: "long",
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC"
  }).format(new Date(Date.UTC(year, month - 1, day)));
}

export function stageForDay(day, total, stages) {
  const fraction = (day - 0.5) / total;
  return stages.find((stage) => fraction >= stage.from && fraction < stage.to) || stages[stages.length - 1];
}

export function buildTimeline(species, stages, letters) {
  const byId = Object.fromEntries(stages.map((stage) => [stage.id, stage]));
  const items = [];
  for (let day = 1; day <= species.days; day += 1) {
    const fractionStage = stageForDay(day, species.days, stages);
    const letter = letters ? letters.find((item) => item.day === day) : null;
    const stage = (letter && byId[letter.stage]) || fractionStage;
    const markers = [];
    if ((species.candling || []).includes(day)) markers.push({ id: "candle", label: "Овоскопия" });
    if (day === species.lockdown) markers.push({ id: "lock", label: species.nest ? "Покой в гнезде" : "Локдаун" });
    if (day === species.days) markers.push({ id: "hatch", label: "Типичный вывод" });
    items.push({
      day,
      stageId: stage.id,
      stageTitle: stage.title,
      stageText: stage.text,
      text: letter ? letter.timeline : stage.text,
      subject: letter ? letter.subject : `День ${day} — ${stage.title}`,
      body: letter ? letter.body : letterFromStage(species, day, stage),
      markers
    });
  }
  return items;
}

export function letterFromStage(species, day, stage) {
  return `${species.name}: день ${day} из ${species.days}. ${stage.text} ${species.care}`;
}

export function groupTimeline(items) {
  const groups = [];
  items.forEach((item) => {
    const last = groups[groups.length - 1];
    if (!last || last.id !== item.stageId) {
      groups.push({ id: item.stageId, title: item.stageTitle, text: item.stageText, items: [item] });
    } else {
      last.items.push(item);
    }
  });
  return groups;
}

export function summarize(species, startISO, today) {
  const typical = addISODays(startISO, species.days);
  const early = addISODays(startISO, species.range[0]);
  const late = addISODays(startISO, species.range[1]);
  const passed = calendarDiff(startISO, today);
  let progress = "Дата ещё впереди: это план, не текущие сутки.";
  if (passed === 0) progress = "Сегодня день закладки. Сутки 1 начнутся со следующего календарного дня.";
  else if (passed > 0 && passed < species.days) progress = `Сейчас идут сутки ${passed} из ${species.days}.`;
  else if (passed === species.days) progress = "Сегодня типичный день вывода.";
  else if (passed > species.days) progress = "Типичный день вывода уже прошёл. Смотрите окно и то, был ли наклёв.";
  return {
    typical,
    early,
    late,
    passed,
    progress,
    lockdownDate: addISODays(startISO, species.lockdown),
    candlingDates: (species.candling || []).map((day) => ({ day, date: addISODays(startISO, day) }))
  };
}
