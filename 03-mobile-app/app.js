const CATALOG = [
  { id: 1, cat: "style", title: "Victorian Gold Brooch", price: "$245", img: "../09-photography-samples/Sample (1).png" },
  { id: 2, cat: "home", title: "Tiffany-Style Lamp", price: "$390", img: "../09-photography-samples/Sample (2).png" },
  { id: 3, cat: "rare", title: "Gilded Bone China Trio", price: "$165", img: "../09-photography-samples/Sample (3).png" },
  { id: 4, cat: "style", title: "Brass Pocket Watch", price: "$210", img: "../09-photography-samples/Sample (4).png" },
  { id: 5, cat: "home", title: "Mahogany Armchair", price: "$580", img: "../09-photography-samples/Sample (5).png" },
  { id: 6, cat: "rare", title: "Sterling Tea Service", price: "$640", img: "../09-photography-samples/Sample (6).png" },
  { id: 7, cat: "home", title: "Natural Light Heirloom", price: "$145", img: "../09-photography-samples/Sample (6).jpg" },
  { id: 8, cat: "rare", title: "Gallery Collector Piece", price: "$195", img: "../09-photography-samples/Sample (2).JPG" },
  { id: 9, cat: "style", title: "Vintage Showcase Find", price: "$120", img: "../09-photography-samples/Sample (4).JPG" },
  { id: 10, cat: "rare", title: "Curated Estate Treasure", price: "$275", img: "../09-photography-samples/Sample (3).JPG" }
];

const savedIds = new Set(JSON.parse(localStorage.getItem("gt_saved") || "[]"));
let activeCat = "all";

function switchTab(tabName) {
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
  document.querySelectorAll(".nav-btn").forEach((b) => b.classList.remove("active"));
  document.getElementById(`tab-${tabName}`)?.classList.add("active");
  document.querySelector(`.nav-btn[data-tab="${tabName}"]`)?.classList.add("active");
}

document.querySelectorAll(".nav-btn").forEach((btn) => {
  btn.addEventListener("click", () => switchTab(btn.dataset.tab));
});

document.querySelectorAll("[data-go]").forEach((btn) => {
  btn.addEventListener("click", () => switchTab(btn.dataset.go));
});

function renderCatalog() {
  const q = (document.getElementById("searchInput")?.value || "").toLowerCase();
  const grid = document.getElementById("catalogGrid");
  const filtered = CATALOG.filter((item) => {
    const matchCat =
      activeCat === "all" ||
      (activeCat === "saved" ? savedIds.has(item.id) : item.cat === activeCat);
    const matchText = item.title.toLowerCase().includes(q);
    return matchCat && matchText;
  });

  document.getElementById("savedCount").textContent = savedIds.size;
  grid.innerHTML = filtered
    .map(
      (item) => `
      <article class="item-card">
        <img src="${item.img}" alt="${item.title}" />
        <div class="item-body">
          <h4>${item.title}</h4>
          <div class="item-foot">
            <span>${item.price}</span>
            <button class="save-btn ${savedIds.has(item.id) ? "saved" : ""}" data-save="${item.id}">
              ${savedIds.has(item.id) ? "Saved" : "Save"}
            </button>
          </div>
        </div>
      </article>
    `
    )
    .join("");

  grid.querySelectorAll("[data-save]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = Number(btn.dataset.save);
      if (savedIds.has(id)) savedIds.delete(id);
      else savedIds.add(id);
      localStorage.setItem("gt_saved", JSON.stringify([...savedIds]));
      renderCatalog();
    });
  });
}

document.querySelectorAll(".chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    document.querySelectorAll(".chip").forEach((c) => c.classList.remove("active"));
    chip.classList.add("active");
    activeCat = chip.dataset.cat;
    renderCatalog();
  });
});

document.getElementById("searchInput")?.addEventListener("input", renderCatalog);
renderCatalog();
