/* Dota 2 Turbo Item Advisor - frontend logic (vanilla JS). */
"use strict";

const heroInput = document.getElementById("hero");
const enemyInputs = Array.from(document.querySelectorAll(".enemy"));
const heroList = document.getElementById("hero-list");
const errorBox = document.getElementById("error");
const recommendBtn = document.getElementById("recommend");
const randomBtn = document.getElementById("random");
const clearBtn = document.getElementById("clear");
const themeBtn = document.getElementById("theme-toggle");
const emptyBox = document.getElementById("empty");
const contentBox = document.getElementById("result-content");
const resultHead = document.getElementById("result-head");
const buildTitle = document.getElementById("build-title");
const cardsBox = document.getElementById("cards");
const summaryBox = document.getElementById("summary");

let heroNames = [];

/* ------------------------------------------------------------- helpers */
function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function showError(message) {
  errorBox.textContent = message;
  errorBox.hidden = false;
}

function hideError() {
  errorBox.hidden = true;
  errorBox.textContent = "";
}

function setLoading(loading) {
  recommendBtn.disabled = loading;
  randomBtn.disabled = loading;
  recommendBtn.innerHTML = loading
    ? '<span>Computing\u2026</span><b aria-hidden="true">&hellip;</b>'
    : '<span>Forge build</span><b aria-hidden="true">&rarr;</b>';
}

function enemyValues() {
  return enemyInputs.map((input) => input.value.trim()).filter(Boolean);
}

/* ----------------------------------------------------------------- theme */
function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  themeBtn.textContent = theme === "dark" ? "\u{1F311}" : "\u2600\uFE0F";
  themeBtn.setAttribute("aria-label",
    theme === "dark" ? "Switch to light mode" : "Switch to dark mode");
  try {
    localStorage.setItem("dta-theme", theme);
  } catch (_) { /* storage unavailable - ignore */ }
}

function initTheme() {
  let saved = null;
  try {
    saved = localStorage.getItem("dta-theme");
  } catch (_) { /* ignore */ }
  applyTheme(saved === "light" ? "light" : "dark");
}

/* ------------------------------------------------------------ hero list */
async function loadHeroes() {
  try {
    const response = await fetch("/api/heroes");
    if (!response.ok) throw new Error(response.status);
    const data = await response.json();
    heroNames = data.heroes;
    heroList.innerHTML = "";
    heroNames.forEach((name) => {
      const option = document.createElement("option");
      option.value = name;
      heroList.appendChild(option);
    });
  } catch (_) {
    showError("Could not load the hero list. Refresh the page.");
  }
}

/* --------------------------------------------------------------- render */
function iconFor(key) {
  return key ? `/static/icons/${key}.png` : "";
}

function iconEl(key) {
  const icon = document.createElement("img");
  icon.alt = "";
  icon.loading = "lazy";
  icon.src = iconFor(key);
  icon.addEventListener("error", () => { icon.style.display = "none"; });
  return icon;
}

function buildCard(pick) {
  const card = el("article", "card");
  card.appendChild(iconEl(pick.icon));
  card.appendChild(el("div", "name", pick.name));

  const meta = el("div", "meta", `~${pick.cost.toLocaleString()}g`);
  for (const tag of pick.tags) {
    const chip = el("span", "chip", tag);
    chip.style.marginLeft = "6px";
    meta.appendChild(chip);
  }
  card.appendChild(meta);
  card.appendChild(el("p", "reason", pick.reason));
  return card;
}

function swapCard(pick) {
  const card = el("article", "card");
  card.appendChild(iconEl(pick.icon));
  card.appendChild(el("div", "name", pick.name));
  card.appendChild(el("div", "meta",
    `~${pick.cost.toLocaleString()}g \u00b7 ${pick.matched}`));
  return card;
}

function bulletList(items) {
  const list = el("ul", "bullets");
  for (const text of items) list.appendChild(el("li", "", text));
  return list;
}

function render(data) {
  emptyBox.hidden = true;
  contentBox.hidden = false;

  const enemies = data.enemies.length ? data.enemies.join(", ")
                                      : "no enemy heroes selected";
  resultHead.textContent =
    `${data.hero.name} [${data.hero.style}] \u00b7 ${enemies}`;

  buildTitle.textContent = "Recommended 6 items \u2014 approx "
    + `${data.total_gold.toLocaleString()} gold`;

  cardsBox.innerHTML = "";
  data.build.forEach((pick, index) => {
    const card = buildCard(pick);
    card.style.animationDelay = `${index * 55}ms`;
    cardsBox.appendChild(card);
  });

  summaryBox.innerHTML = "";
  if (data.situational.length) {
    summaryBox.appendChild(el("h3", "", "Situational swaps"));
    const row = el("div", "swap-row");
    data.situational.forEach((pick, index) => {
      const card = swapCard(pick);
      card.style.animationDelay = `${index * 55}ms`;
      row.appendChild(card);
    });
    summaryBox.appendChild(row);
  }
  if (data.uncovered.length) {
    summaryBox.appendChild(el("h3", "", "Not covered by this build"));
    summaryBox.appendChild(bulletList(
      data.uncovered.map((info) =>
        `${info.label} (${info.heroes}) \u2014 ${info.advice}`)));
  }
  if (data.notes.length) {
    summaryBox.appendChild(el("h3", "", "Notes"));
    summaryBox.appendChild(bulletList(data.notes));
  }

  document.getElementById("results")
    .scrollIntoView({ behavior: "smooth", block: "start" });
}

/* -------------------------------------------------------------- actions */
async function recommend() {
  hideError();
  const hero = heroInput.value.trim();
  if (!hero) {
    showError("Pick a valid hero - type a few letters and pick one from "
      + "the list.");
    return;
  }
  setLoading(true);
  try {
    const params = new URLSearchParams({
      hero,
      enemies: enemyValues().join(","),
    });
    const response = await fetch(`/api/recommend?${params.toString()}`);
    const data = await response.json();
    if (!response.ok) {
      showError(data.error || "Could not build a recommendation.");
      return;
    }
    render(data);
  } catch (_) {
    showError("Network error - check your connection and try again.");
  } finally {
    setLoading(false);
  }
}

function randomTeam() {
  hideError();
  const hero = heroInput.value.trim();
  const pool = heroNames.filter((name) => name !== hero);
  const picks = [];
  while (picks.length < enemyInputs.length && pool.length) {
    const index = Math.floor(Math.random() * pool.length);
    picks.push(pool.splice(index, 1)[0]);
  }
  enemyInputs.forEach((input, i) => { input.value = picks[i] || ""; });
  recommend();
}

function clearAll() {
  hideError();
  enemyInputs.forEach((input) => { input.value = ""; });
  contentBox.hidden = true;
  emptyBox.hidden = false;
  heroInput.focus();
}

/* ----------------------------------------------------------------- boot */
initTheme();
loadHeroes();
recommendBtn.addEventListener("click", recommend);
randomBtn.addEventListener("click", randomTeam);
clearBtn.addEventListener("click", clearAll);
themeBtn.addEventListener("click", () => {
  const next = document.documentElement.dataset.theme === "dark"
    ? "light" : "dark";
  applyTheme(next);
});
heroInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter") recommend();
});
enemyInputs.forEach((input) => {
  input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") recommend();
  });
});

