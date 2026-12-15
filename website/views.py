"""Public-facing corporate views for Glovus Nutrasoft LLP."""
import math
import re

from xml.sax.saxutils import escape as xml_escape

from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse

from core.catalog_pdf import DEFAULT_PDF_PATH, generate_catalogue_pdf

from core.db import (
    categories_col,
    certifications_col,
    gallery_col,
    products_col,
    serialize_doc,
    serialize_docs,
    services_col,
    site_content_col,
)


def _load_content():
    return {doc["_id"]: serialize_doc(doc) for doc in site_content_col().find({})}


def home(request):
    content = _load_content()
    home_services = serialize_docs(
        services_col()
        .find({"is_active": True, "show_on_home": True})
        .sort("display_order", 1)
        .limit(4)
    )
    categories = serialize_docs(
        categories_col().find({"is_active": True}).sort("display_order", 1)
    )
    certifications = serialize_docs(
        certifications_col().find({"is_verified": True}).sort("display_order", 1)
    )
    gallery_items = serialize_docs(
        gallery_col().find({"is_active": True}).sort("display_order", 1).limit(6)
    )
    featured_products = serialize_docs(
        products_col()
        .find({"is_published": True})
        .sort([("featured", -1), ("created_at", -1)])
        .limit(6)
    )

    return render(
        request,
        "website/home.html",
        {
            "page_title": "Glovus Nutrasoft LLP | Pharmaceutical & Nutraceutical Manufacturing",
            "meta_description": (
                "Glovus Nutrasoft LLP is a WHO-GMP & ISO certified pharmaceutical and "
                "nutraceutical manufacturer specializing in softgels, tablets, hard capsules, "
                "and syrups under white-label and third-party manufacturing."
            ),
            "home_services": home_services,
            "categories": categories,
            "why_choose_items": content.get("why_choose_us", {}).get("items", []),
            "statistics": content.get("statistics", {}).get("items", []),
            "certifications": certifications,
            "gallery_items": gallery_items,
            "featured_products": featured_products,
        },
    )


def about(request):
    content = _load_content()
    return render(
        request,
        "website/about.html",
        {
            "page_title": "About Us | Glovus Nutrasoft LLP",
            "meta_description": (
                "Established in 2015 in Ahmedabad, India, Glovus Nutrasoft LLP delivers "
                "500+ pharmaceutical and nutraceutical formulations across 8+ countries."
            ),
            "about": content.get("about_content", {}),
            "statistics": content.get("statistics", {}).get("items", []),
            "why_choose_items": content.get("why_choose_us", {}).get("items", []),
        },
    )


def products(request):
    categories = serialize_docs(
        categories_col().find({"is_active": True}).sort("display_order", 1)
    )
    selected_category = (request.GET.get("category") or "all").strip()
    search_query = (request.GET.get("q") or "").strip()

    try:
        page = max(int(request.GET.get("page", 1)), 1)
    except ValueError:
        page = 1
    page_size = 9

    query = {"is_published": True}
    if selected_category and selected_category != "all":
        query["category_slug"] = selected_category
    if search_query:
        regex = {"$regex": re.escape(search_query), "$options": "i"}
        query["$or"] = [
            {"name": regex},
            {"composition": regex},
            {"description": regex},
            {"category_name": regex},
        ]

    total = products_col().count_documents(query)
    total_pages = max(math.ceil(total / page_size), 1)
    if page > total_pages:
        page = total_pages

    product_list = serialize_docs(
        products_col()
        .find(query)
        .sort([("featured", -1), ("created_at", -1)])
        .skip((page - 1) * page_size)
        .limit(page_size)
    )

    return render(
        request,
        "website/products.html",
        {
            "page_title": "Product Catalogue | Glovus Nutrasoft LLP",
            "meta_description": (
                "Explore softgel capsules, tablets, hard gelatin capsules, syrups, "
                "and nutraceutical formulations manufactured by Glovus Nutrasoft LLP."
            ),
            "categories": categories,
            "products": product_list,
            "selected_category": selected_category,
            "search_query": search_query,
            "total_products": total,
            "current_page": page,
            "total_pages": total_pages,
        },
    )


def download_catalogue_pdf(request):
    """Stream the branded Glovus Nutrasoft LLP 334-formulation product catalogue PDF."""
    if not DEFAULT_PDF_PATH.exists():
        generate_catalogue_pdf(DEFAULT_PDF_PATH)
    return FileResponse(
        open(DEFAULT_PDF_PATH, "rb"),
        as_attachment=True,
        filename="Glovus_Nutrasoft_LLP_Product_Catalogue.pdf",
        content_type="application/pdf",
    )


def product_detail(request, slug):
    doc = products_col().find_one({"slug": slug, "is_published": True})
    if not doc:
        raise Http404("Product not found")
    product = serialize_doc(doc)
    related = serialize_docs(
        products_col()
        .find(
            {
                "is_published": True,
                "slug": {"$ne": slug},
            }
        )
        .sort([("category_slug", 1), ("created_at", -1)])
        .limit(3)
    )
    return render(
        request,
        "website/product_detail.html",
        {
            "page_title": f"{product['name']} | Glovus Nutrasoft LLP",
            "meta_description": product.get("description", "")[:155],
            "product": product,
            "related_products": related,
        },
    )


def manufacturing(request):
    services = serialize_docs(
        services_col().find({"is_active": True}).sort("display_order", 1)
    )
    return render(
        request,
        "website/manufacturing.html",
        {
            "page_title": "Manufacturing Services | Glovus Nutrasoft LLP",
            "meta_description": (
                "Third-party manufacturing, contract manufacturing, private label, "
                "white label, custom formulations, and product development services."
            ),
            "services": services,
        },
    )


def infrastructure(request):
    items = serialize_docs(
        gallery_col().find({"is_active": True}).sort("display_order", 1)
    )
    sections = []
    seen = set()
    for item in items:
        sec = item.get("section", "Facility")
        if sec not in seen:
            seen.add(sec)
            sections.append(sec)

    return render(
        request,
        "website/infrastructure.html",
        {
            "page_title": "Infrastructure & Facility | Glovus Nutrasoft LLP",
            "meta_description": (
                "Explore our WHO-GMP aligned manufacturing facility, rotary machinery, "
                "analytical QC laboratory, packaging lines, and storage infrastructure."
            ),
            "gallery_items": items,
            "sections": sections,
        },
    )


def quality(request):
    content = _load_content()
    certifications = serialize_docs(
        certifications_col().find({"is_verified": True}).sort("display_order", 1)
    )
    return render(
        request,
        "website/quality.html",
        {
            "page_title": "Quality & Certifications | Glovus Nutrasoft LLP",
            "meta_description": (
                "WHO-GMP & ISO certified quality management spanning raw material "
                "inspection, in-process checks, analytical testing, and packaging release."
            ),
            "quality_data": content.get("quality_content", {}),
            "certifications": certifications,
        },
    )


def contact(request):
    categories = serialize_docs(
        categories_col().find({"is_active": True}).sort("display_order", 1)
    )
    services = serialize_docs(
        services_col().find({"is_active": True}).sort("display_order", 1)
    )
    products_list = serialize_docs(
        products_col().find({"is_published": True}).sort("name", 1)
    )
    prefill_product = (request.GET.get("product") or "").strip()
    prefill_service = (request.GET.get("service") or "").strip()
    prefill_country = (request.GET.get("country") or "").strip()
    return render(
        request,
        "website/contact.html",
        {
            "page_title": "Contact & Business Enquiry | Glovus Nutrasoft LLP",
            "meta_description": (
                "Request a quote for third-party, white-label, or custom pharmaceutical "
                "and nutraceutical manufacturing with Glovus Nutrasoft LLP."
            ),
            "categories": categories,
            "services": services,
            "products_list": products_list,
            "prefill_product": prefill_product,
            "prefill_service": prefill_service,
            "prefill_country": prefill_country,
        },
    )


def privacy_policy(request):
    return render(
        request,
        "website/privacy.html",
        {
            "page_title": "Privacy Policy | Glovus Nutrasoft LLP",
            "meta_description": "Privacy Policy for Glovus Nutrasoft LLP.",
        },
    )


def terms_of_use(request):
    return render(
        request,
        "website/terms.html",
        {
            "page_title": "Terms & Conditions | Glovus Nutrasoft LLP",
            "meta_description": "Terms and Conditions for Glovus Nutrasoft LLP.",
        },
    )


def robots_txt(request):
    """Serve search-engine crawl directives & dynamic sitemap URL."""
    sitemap_url = request.build_absolute_uri(reverse("sitemap_xml"))
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin-panel/",
        "Disallow: /api/admin/",
        f"Sitemap: {sitemap_url}",
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain; charset=utf-8")


def sitemap_xml(request):
    """Generate dynamic XML sitemap of public pages and published products for Google Search Console."""
    static_routes = [
        ("home", "weekly", "1.0"),
        ("about", "monthly", "0.8"),
        ("products", "weekly", "0.9"),
        ("download_catalogue_pdf", "monthly", "0.8"),
        ("manufacturing", "monthly", "0.8"),
        ("infrastructure", "monthly", "0.8"),
        ("quality", "monthly", "0.8"),
        ("contact", "monthly", "0.9"),
        ("privacy_policy", "yearly", "0.3"),
        ("terms", "yearly", "0.3"),
    ]
    urls_xml = []
    for route_name, freq, priority in static_routes:
        loc = xml_escape(request.build_absolute_uri(reverse(route_name)))
        urls_xml.append(
            f"  <url><loc>{loc}</loc><changefreq>{freq}</changefreq><priority>{priority}</priority></url>"
        )

    for prod in products_col().find({"is_published": True}, {"slug": 1}):
        slug = prod.get("slug")
        if slug:
            loc = xml_escape(request.build_absolute_uri(reverse("product_detail", args=[slug])))
            urls_xml.append(
                f"  <url><loc>{loc}</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>"
            )

    xml_body = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls_xml)
        + "\n</urlset>\n"
    )
    return HttpResponse(xml_body, content_type="application/xml; charset=utf-8")


def error_404(request, exception=None):
    return render(request, "404.html", status=404)


def error_500(request):
    return render(request, "500.html", status=500)
