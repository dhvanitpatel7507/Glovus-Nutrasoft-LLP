/* Dynamic AJAX Product Catalogue Search, Category Filtering, and Pagination */
document.addEventListener("DOMContentLoaded", () => {
  const grid = document.getElementById("productsGrid");
  if (!grid) return;

  const searchInput = document.getElementById("productSearchInput");
  const filterBtns = document.querySelectorAll(".category-filter-btn");
  const paginationWrap = document.getElementById("productsPagination");
  const countEl = document.getElementById("productCountLabel");
  const loaderEl = document.getElementById("productsLoader");

  let state = {
    category: grid.dataset.initialCategory || "all",
    q: grid.dataset.initialQuery || "",
    page: parseInt(grid.dataset.initialPage || "1", 10),
  };

  let debounceTimer = null;

  async function fetchProducts() {
    if (loaderEl) loaderEl.classList.remove("d-none");
    grid.style.opacity = "0.55";

    const params = new URLSearchParams({
      category: state.category,
      q: state.q,
      page: String(state.page),
      page_size: "9",
    });

    try {
      const res = await fetch(`/api/products/?${params.toString()}`);
      const data = await res.json();
      renderProducts(data.items || []);
      renderPagination(data.page || 1, data.total_pages || 1);
      if (countEl) {
        countEl.textContent = `Showing ${data.items.length} of ${data.total} formulations`;
      }
      const nextUrl = new URL(window.location.href);
      nextUrl.searchParams.set("category", state.category);
      if (state.q) nextUrl.searchParams.set("q", state.q);
      else nextUrl.searchParams.delete("q");
      nextUrl.searchParams.set("page", String(state.page));
      window.history.replaceState({}, "", nextUrl);
    } catch (err) {
      grid.innerHTML =
        '<div class="col-12"><div class="alert alert-warning">Unable to load products right now. Please refresh.</div></div>';
    } finally {
      if (loaderEl) loaderEl.classList.add("d-none");
      grid.style.opacity = "1";
    }
  }

  function renderProducts(items) {
    if (!items.length) {
      grid.innerHTML = `
        <div class="col-12 text-center py-5">
          <div class="p-5 bg-light-surface rounded-4 border">
            <i class="bi bi-search fs-1 text-navy opacity-50"></i>
            <h5 class="mt-3">No matching products found</h5>
            <p class="text-muted mb-3">Try clearing your search filter or send us your custom formulation requirement.</p>
            <a href="/contact/" class="btn btn-gn-gold">Request Custom Formulation</a>
          </div>
        </div>`;
      return;
    }

    grid.innerHTML = items
      .map(
        (p) => `
      <div class="col-md-6 col-lg-4">
        <div class="gn-card d-flex flex-column">
          <div class="img-zoom-wrap" style="height: 230px;">
            <img src="${escapeHtml(p.image_url || "/static/img/cat-softgel.jpg")}"
                 alt="${escapeHtml(p.name)}" loading="lazy">
          </div>
          <div class="p-4 d-flex flex-column flex-grow-1">
            <div class="mb-2">
              <span class="badge-category">${escapeHtml(p.category_name)}</span>
            </div>
            <h5 class="fw-bold mb-2">${escapeHtml(p.name)}</h5>
            <p class="text-muted small mb-3 flex-grow-1">${escapeHtml((p.description || "").slice(0, 125))}${(p.description || "").length > 125 ? "..." : ""}</p>
            <div class="small text-secondary mb-3">
              <i class="bi bi-box-seam text-gold me-1"></i>
              <strong>Packaging:</strong> ${escapeHtml(p.packaging_info || "Customizable")}
            </div>
            <div class="d-flex gap-2 mt-auto">
              <a href="/products/${escapeHtml(p.slug)}/" class="btn btn-sm btn-gn-navy flex-grow-1">View Details</a>
              <button type="button"
                      class="btn btn-sm btn-gn-gold"
                      data-bs-toggle="modal"
                      data-bs-target="#quoteEnquiryModal"
                      data-product="${escapeHtml(p.name)}">
                Enquire
              </button>
            </div>
          </div>
        </div>
      </div>`
      )
      .join("");
  }

  function renderPagination(page, totalPages) {
    if (!paginationWrap) return;
    if (totalPages <= 1) {
      paginationWrap.innerHTML = "";
      return;
    }
    let html = '<ul class="pagination justify-content-center mb-0">';
    html += `<li class="page-item ${page <= 1 ? "disabled" : ""}">
      <button class="page-link" data-page="${page - 1}" type="button">&laquo;</button>
    </li>`;
    for (let i = 1; i <= totalPages; i++) {
      html += `<li class="page-item ${i === page ? "active" : ""}">
        <button class="page-link" data-page="${i}" type="button">${i}</button>
      </li>`;
    }
    html += `<li class="page-item ${page >= totalPages ? "disabled" : ""}">
      <button class="page-link" data-page="${page + 1}" type="button">&raquo;</button>
    </li>`;
    html += "</ul>";
    paginationWrap.innerHTML = html;

    paginationWrap.querySelectorAll("button[data-page]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const nextPage = parseInt(btn.dataset.page, 10);
        if (nextPage >= 1 && nextPage <= totalPages && nextPage !== state.page) {
          state.page = nextPage;
          fetchProducts();
          window.scrollTo({ top: grid.offsetTop - 130, behavior: "smooth" });
        }
      });
    });
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.category = btn.dataset.category || "all";
      state.page = 1;
      fetchProducts();
    });
  });

  if (searchInput) {
    searchInput.addEventListener("input", () => {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(() => {
        state.q = searchInput.value.trim();
        state.page = 1;
        fetchProducts();
      }, 300);
    });
  }
});
