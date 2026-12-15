"""Admin Dashboard views backed by MongoDB and DRF APIs."""
from django.contrib import messages
from django.shortcuts import redirect, render

from core.auth import (
    admin_required,
    authenticate_admin,
    get_current_admin,
    login_admin,
    logout_admin,
)
from core.db import (
    categories_col,
    certifications_col,
    enquiries_col,
    gallery_col,
    parse_object_id,
    products_col,
    serialize_doc,
    serialize_docs,
    services_col,
    site_content_col,
    users_col,
    utc_now,
)


def admin_login(request):
    if get_current_admin(request):
        return redirect("dashboard_overview")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate_admin(username, password)
        if user:
            login_admin(request, user)
            next_url = request.POST.get("next") or request.GET.get("next") or "/admin-panel/"
            if not next_url.startswith("/admin-panel"):
                next_url = "/admin-panel/"
            messages.success(request, f"Welcome back, {user.full_name}.")
            return redirect(next_url)
        messages.error(request, "Invalid username/email or password.")

    return render(
        request,
        "dashboard/login.html",
        {"page_title": "Admin Sign In | Glovus Nutrasoft LLP"},
    )


def admin_logout(request):
    logout_admin(request)
    messages.info(request, "You have been signed out.")
    return redirect("dashboard_login")


@admin_required
def dashboard_overview(request):
    stats = {
        "total_products": products_col().count_documents({}),
        "published_products": products_col().count_documents({"is_published": True}),
        "total_categories": categories_col().count_documents({}),
        "total_enquiries": enquiries_col().count_documents({}),
        "new_enquiries": enquiries_col().count_documents({"status": {"$in": ["New", "Pending"]}}),
        "pending_enquiries": enquiries_col().count_documents({"status": "Pending"}),
        "completed_enquiries": enquiries_col().count_documents({"status": "Completed"}),
        "total_gallery": gallery_col().count_documents({}),
        "total_certifications": certifications_col().count_documents({}),
    }
    recent_enquiries = serialize_docs(
        enquiries_col().find({}).sort("created_at", -1).limit(8)
    )
    return render(
        request,
        "dashboard/overview.html",
        {
            "page_title": "Dashboard Overview | Glovus Admin",
            "active_nav": "overview",
            "stats": stats,
            "recent_enquiries": recent_enquiries,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_products(request):
    categories = serialize_docs(categories_col().find({}).sort("display_order", 1))
    products = serialize_docs(products_col().find({}).sort("created_at", -1))
    return render(
        request,
        "dashboard/products.html",
        {
            "page_title": "Product Management | Glovus Admin",
            "active_nav": "products",
            "categories": categories,
            "products": products,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_categories(request):
    categories = serialize_docs(categories_col().find({}).sort("display_order", 1))
    for cat in categories:
        cat["product_count"] = products_col().count_documents({"category_id": cat["id"]})
    return render(
        request,
        "dashboard/categories.html",
        {
            "page_title": "Category Management | Glovus Admin",
            "active_nav": "categories",
            "categories": categories,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_enquiries(request):
    now = utc_now()
    # Any enquiry already seen in an earlier check and left unanswered becomes Pending
    enquiries_col().update_many(
        {"status": "New", "is_seen": {"$ne": False}},
        {"$set": {"status": "Pending", "updated_at": now}},
    )
    # Fetch enquiries so brand-new unseen ones display as "New" on this first check
    enquiries = serialize_docs(enquiries_col().find({}).sort("created_at", -1))
    # Clear the unseen notification dot now that admin opened Enquiries
    enquiries_col().update_many(
        {"is_seen": False},
        {"$set": {"is_seen": True, "updated_at": now}},
    )
    return render(
        request,
        "dashboard/enquiries.html",
        {
            "page_title": "Enquiry Management | Glovus Admin",
            "active_nav": "enquiries",
            "enquiries": enquiries,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_content(request):
    content_map = {doc["_id"]: serialize_doc(doc) for doc in site_content_col().find({})}
    services = serialize_docs(services_col().find({}).sort("display_order", 1))
    about_doc = content_map.get("about_content", {})
    quality_doc = content_map.get("quality_content", {})
    global_doc = content_map.get("global_collaboration", {})
    legal_doc = content_map.get("legal_content", {})
    return render(
        request,
        "dashboard/content.html",
        {
            "page_title": "Website Customizer | Glovus Admin",
            "active_nav": "content",
            "content": content_map,
            "statistics": content_map.get("statistics", {}).get("items", []),
            "why_choose_items": content_map.get("why_choose_us", {}).get("items", []),
            "core_values": about_doc.get("core_values", []),
            "milestones": about_doc.get("milestones", []),
            "quality_stages": quality_doc.get("stages", []),
            "global_markets": global_doc.get("markets", []),
            "privacy_sections": legal_doc.get("privacy_sections", []),
            "terms_sections": legal_doc.get("terms_sections", []),
            "services": services,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_gallery(request):
    items = serialize_docs(gallery_col().find({}).sort("display_order", 1))
    return render(
        request,
        "dashboard/gallery.html",
        {
            "page_title": "Infrastructure Gallery | Glovus Admin",
            "active_nav": "gallery",
            "gallery_items": items,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_certifications(request):
    certs = serialize_docs(certifications_col().find({}).sort("display_order", 1))
    return render(
        request,
        "dashboard/certifications.html",
        {
            "page_title": "Quality Certifications | Glovus Admin",
            "active_nav": "certifications",
            "certifications": certs,
            "admin_user": request.admin_user,
        },
    )


@admin_required
def dashboard_account(request):
    oid = parse_object_id(request.admin_user.id)
    current_doc = serialize_doc(users_col().find_one({"_id": oid})) if oid else {}
    current_doc.pop("password_hash", None)

    admin_users = []
    for doc in users_col().find({}).sort("created_at", 1):
        item = serialize_doc(doc)
        item.pop("password_hash", None)
        admin_users.append(item)

    return render(
        request,
        "dashboard/account.html",
        {
            "page_title": "Admin Account & Security | Glovus Admin",
            "active_nav": "account",
            "admin_user": request.admin_user,
            "current_profile": current_doc,
            "admin_users": admin_users,
        },
    )
