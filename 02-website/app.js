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

// Set your Formspree endpoint (e.g., "https://formspree.io/f/your_id") to enable direct inbox delivery:
const FORMSPREE_ENDPOINT = "";

if (consignForm) {
  consignForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = new FormData(consignForm);
    const name = data.get("name") || "";
    const contact = data.get("contact") || "";
    const interest = data.get("interest") || "";
    const message = data.get("message") || "";

    if (FORMSPREE_ENDPOINT) {
      formStatus.textContent = "Sending inquiry...";
      try {
        const res = await fetch(FORMSPREE_ENDPOINT, {
          method: "POST",
          body: data,
          headers: { Accept: "application/json" }
        });
        if (res.ok) {
          formStatus.textContent = "Thank you! Your inquiry has been sent to The Golden Tree.";
          consignForm.reset();
          return;
        }
      } catch (_) {}
    }

    const subject = encodeURIComponent(`Gallery Inquiry: ${interest} (${name})`);
    const body = encodeURIComponent(`Name: ${name}\nContact: ${contact}\nInterest: ${interest}\n\nDetails:\n${message}`);
    formStatus.innerHTML = `Inquiry prepared! <a href="mailto:?subject=${subject}&body=${body}" style="color:#D4AF37;text-decoration:underline;">Open in Email App</a> or call <a href="tel:9892563040" style="color:#D4AF37;text-decoration:underline;">989-256-3040</a>.`;
    consignForm.reset();
  });
}

renderTreasures("all");
