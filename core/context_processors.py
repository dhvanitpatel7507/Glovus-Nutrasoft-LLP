"""
Global template context processor supplying MongoDB site content & categories.
"""
from django.conf import settings

from core.db import categories_col, enquiries_col, products_col, serialize_docs, services_col, site_content_col
from core.notifications import build_whatsapp_url


def _get_content_map() -> dict:
    docs = site_content_col().find({})
    return {doc["_id"]: doc for doc in docs}


def site_globals(request):
    """Inject company profile, categories, services, and WhatsApp URL into templates."""
    try:
        content_map = _get_content_map()
        categories = serialize_docs(
            categories_col().find({"is_active": True}).sort("display_order", 1)
        )
        services = serialize_docs(
            services_col().find({"is_active": True}).sort("display_order", 1)
        )
        products = serialize_docs(
            products_col().find({"is_active": True}, {"name": 1}).sort("name", 1)
        )
    except Exception:
        content_map = {}
        categories = []
        services = []
        products = []

    company = content_map.get("company_profile", {})
    whatsapp_num = company.get("whatsapp") or settings.WHATSAPP_NUMBER
    maps_url = company.get("google_maps_embed_url") or settings.GOOGLE_MAPS_EMBED_URL
    new_enquiries_count = 0
    if getattr(request, "path", "").startswith("/admin-panel"):
        try:
            new_enquiries_count = enquiries_col().count_documents({"is_seen": False})
        except Exception:
            new_enquiries_count = 0
    return {
        "site_company": company,
        "admin_new_enquiries_count": new_enquiries_count,
        "site_hero": content_map.get("hero_banner", {}),
        "site_stats": content_map.get("statistics", {}),
        "site_about": content_map.get("about_content", {}),
        "site_quality": content_map.get("quality_content", {}),
        "site_global_work": content_map.get("global_collaboration", {}),
        "site_theme": content_map.get("theme_settings", {}),
        "site_legal": content_map.get("legal_content", {}),
        "nav_categories": categories,
        "nav_services": services,
        "nav_products": products,
        "whatsapp_default_url": build_whatsapp_url(
            "Hello Glovus Nutrasoft LLP, I would like to request a manufacturing quote.",
            phone_number=whatsapp_num,
        ),
        "google_maps_embed_url": maps_url,
    }
