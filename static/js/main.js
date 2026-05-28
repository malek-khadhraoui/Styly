// ── CSRF helper ──
function getCookie(name) {
  let value = null;
  document.cookie.split(";").forEach((c) => {
    c = c.trim();
    if (c.startsWith(name + "="))
      value = decodeURIComponent(c.slice(name.length + 1));
  });
  return value;
}

// ── Update cart count globally ──
function updateCartCount(count) {
  const badge = document.getElementById("cartCount");
  if (!badge) return;
  badge.textContent = count;
  badge.style.display = count > 0 ? "flex" : "none";
}

// ── Search functionality ──
window.searchProducts = function () {
  const searchInput = document.getElementById("searchInput");
  const query = searchInput ? searchInput.value.trim() : "";
  if (query.length > 0) {
    window.location.href = `/?search=${encodeURIComponent(query)}`;
  }
};

// ── DOM Elements ──
const navbarElement = document.getElementById("navbar");
const hamburgerElement = document.querySelector(".hamburger");
const navLinksElement = document.querySelector(".nav-links");
const searchIconElement = document.getElementById("searchIcon");
const searchBarElement = document.getElementById("searchBar");

// ── Navbar scroll effect ──
if (navbarElement) {
  window.addEventListener("scroll", () => {
    navbarElement.classList.toggle("scrolled", window.scrollY > 20);
  });
}

// ── Hamburger menu ──
if (hamburgerElement && navLinksElement) {
  hamburgerElement.addEventListener("click", () => {
    hamburgerElement.classList.toggle("active");
    navLinksElement.classList.toggle("open");
  });
}

// ── Search toggle (only if elements exist) ──
if (searchIconElement && searchBarElement) {
  searchIconElement.addEventListener("click", (e) => {
    e.stopPropagation();
    searchBarElement.classList.toggle("open");
    if (searchBarElement.classList.contains("open")) {
      setTimeout(() => {
        const inp = document.getElementById("searchInput");
        if (inp) inp.focus();
      }, 100);
    }
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") searchBarElement.classList.remove("open");
  });

  document.addEventListener("click", (e) => {
    if (
      !searchBarElement.contains(e.target) &&
      !searchIconElement.contains(e.target)
    ) {
      searchBarElement.classList.remove("open");
    }
  });
}

// ── Add to cart (AJAX) ──
document.querySelectorAll(".btn-add-cart").forEach((btn) => {
  btn.addEventListener("click", async function () {
    const productId = this.dataset.productId;
    const originalText = this.textContent;
    this.disabled = true;
    this.textContent = "...";

    try {
      const formData = new FormData();
      formData.append("quantity", 1);

      const res = await fetch(`/cart/add/${productId}/`, {
        method: "POST",
        body: formData,
      });

      const data = await res.json();

      if (res.ok && data.success) {
        updateCartCount(data.cart_count);
        this.textContent = "✓ Ajouté";
        setTimeout(() => {
          this.textContent = originalText;
          this.disabled = false;
        }, 1800);
      } else {
        this.textContent = data.error || "Erreur";
        setTimeout(() => {
          this.textContent = originalText;
          this.disabled = false;
        }, 1800);
      }
    } catch (e) {
      console.error(e);
      this.textContent = "Erreur";
      setTimeout(() => {
        this.textContent = originalText;
        this.disabled = false;
      }, 1800);
    }
  });
});

// ── Cart quantity update ──
document.querySelectorAll(".qty-btn").forEach((btn) => {
  btn.addEventListener("click", async function () {
    const productId = this.dataset.productId;
    const action = this.dataset.action;
    const display = document.querySelector(
      `.qty-display[data-product-id="${productId}"]`,
    );
    let qty = parseInt(display.textContent);
    qty = action === "increase" ? qty + 1 : qty - 1;

    if (qty < 1) return;

    const formData = new FormData();
    formData.append("quantity", qty);

    const res = await fetch(`/cart/update/${productId}/`, {
      method: "POST",
      body: formData,
    });

    const data = await res.json();
    if (res.ok) {
      display.textContent = qty;
      updateCartCount(data.cart_count);

      const decreaseBtn = document.querySelector(
        `.qty-btn[data-product-id="${productId}"][data-action="decrease"]`,
      );
      if (decreaseBtn)
        decreaseBtn.style.visibility = qty <= 1 ? "hidden" : "visible";

      const totalEl = document.getElementById("cart-total");
      if (totalEl)
        totalEl.textContent = parseFloat(data.cart_total).toFixed(2) + " TND";

      const articlesTotalEl = document.getElementById("articles-total");
      if (articlesTotalEl)
        articlesTotalEl.textContent =
          parseFloat(data.cart_total).toFixed(2) + " TND";
    }
  });
});

// ── Auto-dismiss messages ──
setTimeout(() => {
  document.querySelectorAll(".message").forEach((m) => m.remove());
}, 4000);

// ── Initialize on page load ──
document.addEventListener("DOMContentLoaded", () => {
  // Enter key triggers search
  const searchInput = document.getElementById("searchInput");
  if (searchInput) {
    searchInput.addEventListener("keypress", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        window.searchProducts();
      }
    });
  }

  // Close mobile menu when clicking a link
  const allLinks = document.querySelectorAll(".nav-links a");
  allLinks.forEach((link) => {
    link.addEventListener("click", () => {
      if (window.innerWidth <= 768 && navLinksElement) {
        navLinksElement.classList.remove("open");
        if (hamburgerElement) hamburgerElement.classList.remove("active");
      }
    });
  });

  // Initialize cart count display
  const cartCount = document.getElementById("cartCount");
  if (cartCount) {
    cartCount.style.display =
      parseInt(cartCount.textContent) > 0 ? "flex" : "none";
  }
});

// ── Handle window resize ──
let resizeTimeout;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimeout);
  resizeTimeout = setTimeout(() => {
    if (window.innerWidth > 768 && navLinksElement) {
      navLinksElement.classList.remove("open");
      if (hamburgerElement) hamburgerElement.classList.remove("active");
    }
  }, 250);
});
