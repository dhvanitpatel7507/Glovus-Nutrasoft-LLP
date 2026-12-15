/* Admin Dashboard Interactive CRUD, Cloudinary Upload & Content Management */
document.addEventListener("DOMContentLoaded", () => {
  const sidebarToggle = document.getElementById("adminSidebarToggle");
  const sidebar = document.getElementById("adminSidebar");
  if (sidebarToggle && sidebar) {
    sidebarToggle.addEventListener("click", () => sidebar.classList.toggle("open"));
  }

  // Live poll for new customer enquiries every 5s + on tab focus / visibility / back-forward cache
  if (document.getElementById("adminEnquiryBadge")) {
    setInterval(() => refreshAdminEnquiryBadge(true), 5000);
    window.addEventListener("focus", () => refreshAdminEnquiryBadge(true));
    window.addEventListener("pageshow", () => refreshAdminEnquiryBadge(true));
    document.addEventListener("visibilitychange", () => {
      if (!document.hidden) refreshAdminEnquiryBadge(true);
    });
  }
});

async function refreshAdminEnquiryBadge(notifyOnIncrease = false) {
  const badge = document.getElementById("adminEnquiryBadge");
  const countEl = document.getElementById("adminEnquiryCount");
  const topBtn = document.getElementById("adminTopEnquiryBtn");
  const topCountEl = document.getElementById("adminTopEnquiryCount");
  if (!badge || !countEl) return;

  try {
    const res = await fetch("/api/admin/stats/", { cache: "no-store" });
    if (!res.ok) return;
    const data = await res.json();
    const newCount = parseInt(data.unseen_enquiries ?? data.new_enquiries ?? "0", 10);
    const prevCount = parseInt(badge.dataset.count || "0", 10);

    countEl.textContent = String(newCount);
    badge.dataset.count = String(newCount);
    badge.classList.toggle("d-none", newCount <= 0);

    if (topBtn && topCountEl) {
      topCountEl.textContent = String(newCount);
      topBtn.dataset.count = String(newCount);
      topBtn.classList.toggle("d-none", newCount <= 0);
    }

    if (notifyOnIncrease && newCount > prevCount) {
      showAdminToast(
        `<i class="bi bi-bell-fill me-2"></i>New customer enquiry received! (${newCount} new)`
      );
      if (typeof loadEnquiries === "function") {
        loadEnquiries();
      }
    }
  } catch (err) {
    // Ignore transient network errors during background poll
  }
}

function adminCsrf() {
  const match = document.cookie.match(/csrftoken=([^;]+)/);
  return match ? decodeURIComponent(match[1]) : "";
}

function escapeAdminHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

function showAdminToast(message, type = "success") {
  const container = document.getElementById("adminToastArea");
  if (!container) return;
  const id = `toast-${Date.now()}`;
  const bg = type === "danger" ? "bg-danger" : type === "warning" ? "bg-warning text-dark" : "bg-success";
  container.insertAdjacentHTML(
    "beforeend",
    `<div id="${id}" class="toast align-items-center text-white ${bg} border-0 show mb-2" role="alert">
      <div class="d-flex">
        <div class="toast-body">${message}</div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" onclick="this.closest('.toast').remove()"></button>
      </div>
    </div>`
  );
  setTimeout(() => document.getElementById(id)?.remove(), 4500);
}

async function uploadAdminMedia(fileInput, folder = "products", allowPdf = false) {
  const file = fileInput?.files?.[0];
  if (!file) return null;
  const fd = new FormData();
  fd.append("file", file);
  fd.append("folder", folder);
  if (allowPdf) fd.append("allow_pdf", "true");

  const res = await fetch("/api/admin/upload/", {
    method: "POST",
    headers: { "X-CSRFToken": adminCsrf() },
    body: fd,
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.detail || "Upload failed");
  return data;
}
