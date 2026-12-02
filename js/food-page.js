import { foodById, pickResult, searchFoods } from "/js/food-model.js";

const VERDICT = {
  safe: "OK to feed",
  limit: "Only a little",
  dangerous: "Do not feed"
};

const form = document.querySelector("#food-form");
const input = document.querySelector("#food-query");
const result = document.querySelector("#food-result");
let foods = [];

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderFood(food) {
  const link = food.article
    ? `<p><a href="${escapeHtml(food.article)}">Read more</a></p>`
    : "";
  result.innerHTML = `
    <div class="verdict verdict-${escapeHtml(food.verdict)}">
      <p class="verdict-label">${VERDICT[food.verdict] || "See the note"}</p>
      <h3>${escapeHtml(food.title)}</h3>
      <p>${escapeHtml(food.summary)}</p>
      <p>${escapeHtml(food.details)}</p>
      ${link}
    </div>`;
}

function renderMany(items) {
  const buttons = items.map(({ food }) => `
    <li><button type="button" class="choice" data-food-id="${escapeHtml(food.id)}">
      <strong>${escapeHtml(food.title)}</strong> — ${VERDICT[food.verdict] || ""}
    </button></li>`).join("");
  result.innerHTML = `
    <div class="verdict">
      <p class="verdict-label">Which one?</p>
      <h3>More than one food matches</h3>
      <p>Boiled and raw are different answers, and so are shell and a whole egg. Pick the closer one.</p>
      <ul class="choices">${buttons}</ul>
    </div>`;
}

function renderEmpty() {
  result.innerHTML = `
    <div class="verdict verdict-limit">
      <p class="verdict-label">Not in the list</p>
      <h3>That is not a yes</h3>
      <p>This food is not in the file. Do not put an unknown item in the feeder until you have checked it against the <a href="/guides/foods-toxic-to-birds/">list of toxic foods</a>. Poisonous plants and mold are on that list too.</p>
    </div>`;
}

function showQuery(query) {
  const picked = pickResult(searchFoods(foods, query));
  if (picked.type === "one") renderFood(picked.food);
  else if (picked.type === "many") renderMany(picked.items);
  else renderEmpty();
}

function remember(query) {
  const url = new URL(location.href);
  if (query) url.searchParams.set("q", query);
  else url.searchParams.delete("q");
  history.replaceState({}, "", url);
  try {
    sessionStorage.setItem("pavhen-food", query);
  } catch {
    /* private mode */
  }
}

async function init() {
  if (!form || !input || !result) return;
  const response = await fetch("/data/foods.json");
  foods = await response.json();
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const query = input.value.trim();
    if (!query) {
      result.innerHTML = `<p class="note">Type a food: egg, onion, dandelion, chocolate.</p>`;
      return;
    }
    remember(query);
    showQuery(query);
  });
  document.querySelectorAll("[data-food-id]").forEach((button) => {
    button.addEventListener("click", () => {
      const food = foodById(foods, button.getAttribute("data-food-id"));
      if (!food) return;
      input.value = food.title;
      remember(food.title);
      renderFood(food);
    });
  });
  result.addEventListener("click", (event) => {
    const button = event.target.closest("[data-food-id]");
    if (!button) return;
    const food = foodById(foods, button.getAttribute("data-food-id"));
    if (!food) return;
    input.value = food.title;
    remember(food.title);
    renderFood(food);
  });
  const params = new URLSearchParams(location.search);
  let initial = params.get("q") || "";
  if (!initial) {
    try { initial = sessionStorage.getItem("pavhen-food") || ""; } catch { initial = ""; }
  }
  if (initial) {
    input.value = initial;
    showQuery(initial);
  }
}

init();
