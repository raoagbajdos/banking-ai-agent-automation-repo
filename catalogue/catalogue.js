"use strict";
const workflows = JSON.parse(document.getElementById("catalogue-data").textContent);
const controls = ["search", "department", "input_format", "output_format", "maturity", "host"];
function displayCatalogue() {
  const values = Object.fromEntries(controls.map(key => [key, document.getElementById(key).value.toLowerCase()]));
  const matches = workflows.filter(row => {
    const searchText = [row.name, row.id, row.department, ...row.inputs, ...row.tools].join(" ").toLowerCase();
    return searchText.includes(values.search) && controls.slice(1).every(key => !values[key] || row[key].toLowerCase().includes(values[key]));
  });
  const cards = document.getElementById("cards");
  cards.replaceChildren();
  for (const row of matches) {
    const card = document.createElement("article");
    card.className = "card";
    const category = document.createElement("small");
    category.textContent = `${row.id} / ${row.department}`;
    const title = document.createElement("h2");
    title.textContent = row.name;
    const maturity = document.createElement("span");
    maturity.className = "badge";
    maturity.textContent = row.maturity;
    const outputs = document.createElement("p");
    const outputLabel = row.maturity === "deterministic-demo" ? "Available outputs" : "Proposed outputs";
    outputs.textContent = `${outputLabel}: ${row.output_format}`;
    const link = document.createElement("a");
    link.href = `${row.id}.html`;
    link.textContent = row.maturity === "deterministic-demo" ? "View example and evidence →" : "View proposed workflow →";
    card.append(category, title, maturity, outputs, link);
    cards.append(card);
  }
  document.getElementById("count").textContent = `${matches.length} of ${workflows.length} workflows`;
}
for (const key of controls) document.getElementById(key).addEventListener("input", displayCatalogue);
displayCatalogue();
