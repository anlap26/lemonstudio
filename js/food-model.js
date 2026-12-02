const STOP = new Set([
  "можно", "ли", "давать", "дать", "птицам", "птице", "птица", "курам", "курицам",
  "павлинам", "павлину", "цыплятам", "цыпленку", "это", "есть", "кушать", "кормить",
  "корм", "еду", "еда", "им", "их", "мой", "моя", "мои", "птичка", "птичке"
]);

export function normalize(value) {
  return String(value || "")
    .toLowerCase()
    .replace(/ё/g, "е")
    .replace(/[^a-zа-я0-9\s-]/gi, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function words(value) {
  return normalize(value).split(" ").filter((word) => word && !STOP.has(word));
}

function nameWords(name) {
  return name.split(/[\s-]+/).filter(Boolean);
}

function scoreName(name, q, tokens) {
  if (!name || !q) return 0;
  if (name === q) return 100;
  const parts = nameWords(name);
  if (tokens.length && tokens.every((token) => parts.includes(token))) {
    const extras = parts.filter((part) => !tokens.includes(part));
    return extras.length ? 74 : 96;
  }
  if (name.startsWith(q)) return 82;
  if (q.length > 4 && name.includes(q)) return 70;
  return 0;
}

export function searchFoods(foods, query) {
  const q = normalize(query);
  const tokens = words(query);
  if (!q && !tokens.length) return [];
  const scored = [];
  foods.forEach((food) => {
    const names = [food.title, ...(food.aliases || [])].map(normalize).filter(Boolean);
    let best = 0;
    names.forEach((name) => {
      best = Math.max(best, scoreName(name, q, tokens));
    });
    if (best >= 80) scored.push({ food, score: best });
  });
  scored.sort((a, b) => b.score - a.score || a.food.title.localeCompare(b.food.title, "ru"));
  return scored;
}

export function pickResult(scored) {
  if (!scored.length) return { type: "empty" };
  const first = scored[0];
  const close = scored.filter((item) => item.score >= first.score - 12).slice(0, 6);
  if (close.length > 1) return { type: "many", items: close };
  return { type: "one", food: first.food };
}

export function foodById(foods, id) {
  return foods.find((food) => food.id === id) || null;
}
