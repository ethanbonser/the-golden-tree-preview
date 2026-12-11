const TREASURES = [
  {
    id: 1,
    category: "style",
    categoryLabel: "Style & Sparkle",
    title: "Victorian Gold Filigree Brooch",
    desc: "Handcrafted 14k gold filigree with seed pearl accents, circa 1895.",
    price: "$245",
    image: "../09-photography-samples/Sample (1).png"
  },
  {
    id: 2,
    category: "home",
    categoryLabel: "Home & Heritage",
    title: "Tiffany-Style Stained Glass Lamp",
    desc: "Warm amber & emerald leaded glass shade on cast bronze base.",
    price: "$390",
    image: "../09-photography-samples/Sample (2).png"
  },
  {
    id: 3,
    category: "rare",
    categoryLabel: "Rare Finds",
    title: "Gilded Bone China Tea Trio",
    desc: "Fine English porcelain with hand-painted gold trim & floral motif.",
    price: "$165",
    image: "../09-photography-samples/Sample (3).png"
  },
  {
    id: 4,
    category: "style",
    categoryLabel: "Style & Sparkle",
    title: "Engraved Brass Pocket Watch",
    desc: "Mechanical wind timepiece with fob chain, inspected & running.",
    price: "$210",
    image: "../09-photography-samples/Sample (4).png"
  },
  {
    id: 5,
    category: "home",
    categoryLabel: "Home & Heritage",
    title: "Carved Victorian Mahogany Armchair",
    desc: "Restored parlor chair with deep espresso velvet upholstery.",
    price: "$580",
    image: "../09-photography-samples/Sample (5).png"
  },
  {
    id: 6,
    category: "rare",
    categoryLabel: "Rare Finds",
    title: "Sterling Silver Tea & Crystal Set",
    desc: "Four-piece heirloom silver service paired with cut-crystal decanter.",
    price: "$640",
    image: "../09-photography-samples/Sample (6).png"
  }
];

const grid = document.getElementById("treasureGrid");
const filterBtns = document.querySelectorAll(".filter-btn");
const navToggle = document.getElementById("navToggle");
const mainNav = document.getElementById("mainNav");
const consignForm = document.getElementById("consignForm");
const formStatus = document.getElementById("formStatus");

function renderTreasures(filter = "all") {
  const items = filter === "all" ? TREASURES : TREASURES.filter((t) => t.category === filter);
  grid.innerHTML = items
    .map(
      (item) => `
      <article class="treasure-card">
        <img src="${item.image}" alt="${item.title}" loading="lazy" />
        <div class="treasure-info">
          <div>
            <span class="treasure-cat">${item.categoryLabel}</span>
            <h4>${item.title}</h4>
            <p>${item.desc}</p>
          </div>
          <span class="treasure-price">${item.price}</span>
        </div>
      </article>
    `
    )
    .join("");
}

filterBtns.forEach((btn) => {
  btn.addEventListener("click", () => {
    filterBtns.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    renderTreasures(btn.dataset.filter);
  });
});

if (navToggle) {
  navToggle.addEventListener("click", () => mainNav.classList.toggle("open"));
}

if (consignForm) {
  consignForm.addEventListener("submit", (e) => {
    e.preventDefault();
    formStatus.textContent = "Thank you! Our gallery team will contact you within 1 business day (or call 989-256-3040).";
    consignForm.reset();
  });
}

renderTreasures("all");
