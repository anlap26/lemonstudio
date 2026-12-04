// Search and filter for the safe/unsafe food table. Without JavaScript the full table stays visible.
const root = document.querySelector("[data-food-filter]");
const table = document.querySelector("[data-food-table]");

if (root && table) {
  const input = root.querySelector("[data-food-search]");
  const buttons = [...root.querySelectorAll("[data-food-verdict]")];
  const count = root.querySelector("[data-food-count]");
  const empty = document.querySelector("[data-food-empty]");
  const rows = [...table.querySelectorAll("tbody tr")];
  let verdict = "all";

  function apply() {
    const q = input.value.trim().toLowerCase();
    let shown = 0;
    rows.forEach((row) => {
      const okVerdict = verdict === "all" || row.dataset.verdictRow === verdict;
      const okText = !q || row.dataset.search.includes(q);
      const visible = okVerdict && okText;
      row.hidden = !visible;
      if (visible) shown += 1;
    });
    const tpl = root.dataset.countText || "{shown} of {total} foods shown";
    count.textContent = tpl.replace("{shown}", shown).replace("{total}", rows.length);
    if (empty) empty.hidden = shown !== 0;
  }

  input.addEventListener("input", apply);
  buttons.forEach((button) => {
    button.addEventListener("click", () => {
      verdict = button.dataset.foodVerdict;
      buttons.forEach((b) => b.classList.toggle("is-active", b === button));
      apply();
    });
  });
  apply();
}
