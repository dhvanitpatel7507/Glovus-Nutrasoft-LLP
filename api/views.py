"""
Django REST Framework API views backed directly by MongoDB collections.
"""
import math
import re

from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers import (
    AdminProfileSerializer,
    AdminUserManageSerializer,
    CategorySerializer,
    EnquiryCreateSerializer,
    EnquiryStatusSerializer,
    ProductSerializer,
)
from core.auth import IsMongoAdmin, MongoSessionAuthentication, hash_password, verify_password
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
    slugify_text,
    users_col,
    utc_now,
)
from core.media_service import delete_media_file, upload_media_file
from core.notifications import (
    build_enquiry_whatsapp_message,
    build_whatsapp_url,
    send_enquiry_notifications,
)


def _unique_slug(collection, base_text: str, exclude_id=None) -> str:
    base = slugify_text(base_text)
    slug = base
    counter = 1
    while True:
        query = {"slug": slug}
        if exclude_id:
            query["_id"] = {"$ne": exclude_id}
        if not collection.find_one(query, {"_id": 1}):
            return slug
        counter += 1
        slug = f"{base}-{counter}"


class PublicProductListAPIView(APIView):
    """Search, filter, and paginate published products."""

    permission_classes = [AllowAny]

    def get(self, request):
        query = {"is_published": True}
        category = (request.query_params.get("category") or "").strip()
        search = (request.query_params.get("q") or "").strip()

        if category and category != "all":
            query["category_slug"] = category

        if search:
            regex = {"$regex": re.escape(search), "$options": "i"}
            query["$or"] = [
                {"name": regex},
                {"composition": regex},
                {"description": regex},
                {"category_name": regex},
                {"packaging_info": regex},
            ]

        try:
            page = max(int(request.query_params.get("page", 1)), 1)
        except ValueError:
            page = 1
        try:
            page_size = min(max(int(request.query_params.get("page_size", 9)), 1), 48)
        except ValueError:
            page_size = 9

        total = products_col().count_documents(query)
        total_pages = max(math.ceil(total / page_size), 1)
        if page > total_pages:
            page = total_pages

        cursor = (
            products_col()
            .find(query)
            .sort([("featured", -1), ("created_at", -1)])
            .skip((page - 1) * page_size)
            .limit(page_size)
        )
        return Response(
            {
                "items": serialize_docs(cursor),
                "total": total,
                "page": page,
                "page_size": page_size,
                "total_pages": total_pages,
            }
        )


class PublicProductDetailAPIView(APIView):
    """Fetch a single published product by slug."""

    permission_classes = [AllowAny]

    def get(self, request, slug):
        doc = products_col().find_one({"slug": slug, "is_published": True})
        if not doc:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(serialize_doc(doc))


class PublicCategoryListAPIView(APIView):
    """List active product categories with published product counts."""

    permission_classes = [AllowAny]

    def get(self, request):
        cats = serialize_docs(
            categories_col().find({"is_active": True}).sort("display_order", 1)
        )
        for cat in cats:
            cat["product_count"] = products_col().count_documents(
                {"category_slug": cat["slug"], "is_published": True}
            )
        return Response({"items": cats})


class PublicEnquiryCreateAPIView(APIView):
    """Validate and save a customer enquiry in MongoDB + send email & return WhatsApp link."""

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = EnquiryCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"detail": "Please review the highlighted fields.", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = serializer.validated_data
        now = utc_now()
        doc = {
            **data,
            "status": "New",
            "is_seen": False,
            "admin_notes": "",
            "created_at": now,
            "updated_at": now,
        }
        res = enquiries_col().insert_one(doc)
        doc["_id"] = res.inserted_id

        email_sent = send_enquiry_notifications(doc)
        company_doc = site_content_col().find_one({"_id": "company_profile"}) or {}
        whatsapp_url = build_whatsapp_url(
            build_enquiry_whatsapp_message(doc),
            phone_number=company_doc.get("whatsapp", ""),
        )

        return Response(
            {
                "message": "Thank you! Your business enquiry has been received by our team.",
                "enquiry_id": str(res.inserted_id),
                "email_dispatched": email_sent,
                "whatsapp_url": whatsapp_url,
            },
            status=status.HTTP_201_CREATED,
        )


class PublicSiteContentAPIView(APIView):
    """Expose verified public site content, stats, and services."""

    permission_classes = [AllowAny]

    def get(self, request):
        content = {doc["_id"]: serialize_doc(doc) for doc in site_content_col().find({})}
        services = serialize_docs(
            services_col().find({"is_active": True}).sort("display_order", 1)
        )
        certifications = serialize_docs(
            certifications_col().find({"is_verified": True}).sort("display_order", 1)
        )
        return Response(
            {
                "content": content,
                "services": services,
                "certifications": certifications,
            }
        )


# ---------------------------------------------------------------------------
# ADMIN PROTECTED REST API ENDPOINTS
# ---------------------------------------------------------------------------

class AdminBaseAPIView(APIView):
    authentication_classes = [MongoSessionAuthentication]
    permission_classes = [IsMongoAdmin]


class AdminDashboardStatsAPIView(AdminBaseAPIView):
    def get(self, request):
        recent = serialize_docs(
            enquiries_col().find({}).sort("created_at", -1).limit(5)
        )
        return Response(
            {
                "total_products": products_col().count_documents({}),
                "published_products": products_col().count_documents({"is_published": True}),
                "total_categories": categories_col().count_documents({}),
                "total_enquiries": enquiries_col().count_documents({}),
                "new_enquiries": enquiries_col().count_documents({"status": {"$in": ["New", "Pending"]}}),
                "pending_enquiries": enquiries_col().count_documents({"status": "Pending"}),
                "completed_enquiries": enquiries_col().count_documents({"status": "Completed"}),
                "unseen_enquiries": enquiries_col().count_documents({"is_seen": False}),
                "total_gallery": gallery_col().count_documents({}),
                "total_certifications": certifications_col().count_documents({}),
                "recent_enquiries": recent,
            }
        )


class AdminMediaUploadAPIView(AdminBaseAPIView):
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        uploaded = request.FILES.get("file")
        folder = (request.data.get("folder") or "products").strip()
        allow_pdf = str(request.data.get("allow_pdf", "")).lower() in ("true", "1")
        allowed_folders = (
            "products",
            "categories",
            "gallery",
            "certifications",
            "banners",
            "branding",
            "services",
            "about",
            "quality",
        )
        if folder not in allowed_folders:
            folder = "products"
        try:
            meta = upload_media_file(uploaded, folder=folder, allow_pdf=allow_pdf)
            return Response(meta, status=status.HTTP_201_CREATED)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as exc:
            return Response(
                {"detail": f"Upload failed: {exc}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class AdminProductListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        query = {}
        search = (request.query_params.get("q") or "").strip()
        category = (request.query_params.get("category") or "").strip()
        if category and category != "all":
            query["category_slug"] = category
        if search:
            regex = {"$regex": re.escape(search), "$options": "i"}
            query["$or"] = [{"name": regex}, {"composition": regex}, {"category_name": regex}]
        items = serialize_docs(products_col().find(query).sort("created_at", -1))
        return Response({"items": items})

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        cat_oid = parse_object_id(data["category_id"])
        category_doc = categories_col().find_one({"_id": cat_oid}) if cat_oid else None
        if not category_doc:
            return Response(
                {"detail": "Selected category does not exist."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        now = utc_now()
        doc = {
            "name": data["name"],
            "slug": _unique_slug(products_col(), data["name"]),
            "category_id": str(category_doc["_id"]),
            "category_slug": category_doc["slug"],
            "category_name": category_doc["name"],
            "composition": data.get("composition", ""),
            "description": data["description"],
            "packaging_info": data.get("packaging_info", ""),
            "specifications": data.get("specifications", {}),
            "image_url": data.get("image_url") or category_doc.get("image_url", "/static/img/cat-softgel.jpg"),
            "image_public_id": data.get("image_public_id", ""),
            "image_meta": data.get("image_meta", {}),
            "is_published": data.get("is_published", True),
            "featured": data.get("featured", False),
            "created_at": now,
            "updated_at": now,
        }
        res = products_col().insert_one(doc)
        doc["_id"] = res.inserted_id
        return Response(serialize_doc(doc), status=status.HTTP_201_CREATED)


class AdminProductDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = products_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)

        # Support partial toggle (e.g., publish/unpublish) cleanly
        if set(request.data.keys()).issubset({"is_published", "featured"}):
            updates = {k: bool(v) for k, v in request.data.items()}
            updates["updated_at"] = utc_now()
            products_col().update_one({"_id": oid}, {"$set": updates})
            return Response(serialize_doc(products_col().find_one({"_id": oid})))

        merged = {
            "name": request.data.get("name", existing["name"]),
            "category_id": request.data.get("category_id", existing["category_id"]),
            "composition": request.data.get("composition", existing.get("composition", "")),
            "description": request.data.get("description", existing.get("description", "")),
            "packaging_info": request.data.get("packaging_info", existing.get("packaging_info", "")),
            "specifications": request.data.get("specifications", existing.get("specifications", {})),
            "image_url": request.data.get("image_url", existing.get("image_url", "")),
            "image_public_id": request.data.get("image_public_id", existing.get("image_public_id", "")),
            "image_meta": request.data.get("image_meta", existing.get("image_meta", {})),
            "is_published": request.data.get("is_published", existing.get("is_published", True)),
            "featured": request.data.get("featured", existing.get("featured", False)),
        }
        serializer = ProductSerializer(data=merged)
        if not serializer.is_valid():
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        cat_oid = parse_object_id(data["category_id"])
        category_doc = categories_col().find_one({"_id": cat_oid}) if cat_oid else None
        if not category_doc:
            return Response({"detail": "Invalid category."}, status=status.HTTP_400_BAD_REQUEST)

        updates = {
            **data,
            "slug": _unique_slug(products_col(), data["name"], exclude_id=oid),
            "category_id": str(category_doc["_id"]),
            "category_slug": category_doc["slug"],
            "category_name": category_doc["name"],
            "updated_at": utc_now(),
        }
        products_col().update_one({"_id": oid}, {"$set": updates})
        return Response(serialize_doc(products_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = products_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Product not found."}, status=status.HTTP_404_NOT_FOUND)
        if existing.get("image_public_id"):
            delete_media_file(existing["image_public_id"])
        products_col().delete_one({"_id": oid})
        return Response({"deleted": True, "id": item_id})


class AdminCategoryListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        cats = serialize_docs(categories_col().find({}).sort("display_order", 1))
        for cat in cats:
            cat["product_count"] = products_col().count_documents({"category_id": cat["id"]})
        return Response({"items": cats})

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        data = serializer.validated_data
        doc = {
            **data,
            "slug": _unique_slug(categories_col(), data["name"]),
            "image_url": data.get("image_url") or "/static/img/cat-pharma.jpg",
            "created_at": utc_now(),
        }
        res = categories_col().insert_one(doc)
        doc["_id"] = res.inserted_id
        return Response(serialize_doc(doc), status=status.HTTP_201_CREATED)


class AdminCategoryDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = categories_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Category not found."}, status=status.HTTP_404_NOT_FOUND)

        merged = {
            "name": request.data.get("name", existing["name"]),
            "description": request.data.get("description", existing.get("description", "")),
            "image_url": request.data.get("image_url", existing.get("image_url", "")),
            "image_public_id": request.data.get("image_public_id", existing.get("image_public_id", "")),
            "display_order": request.data.get("display_order", existing.get("display_order", 10)),
            "is_active": request.data.get("is_active", existing.get("is_active", True)),
        }
        serializer = CategorySerializer(data=merged)
        if not serializer.is_valid():
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        data = serializer.validated_data
        new_slug = _unique_slug(categories_col(), data["name"], exclude_id=oid)
        categories_col().update_one({"_id": oid}, {"$set": {**data, "slug": new_slug}})
        # Keep denormalized product category name/slug in sync
        products_col().update_many(
            {"category_id": item_id},
            {"$set": {"category_name": data["name"], "category_slug": new_slug}},
        )
        return Response(serialize_doc(categories_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = categories_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Category not found."}, status=status.HTTP_404_NOT_FOUND)
        if products_col().count_documents({"category_id": item_id}) > 0:
            return Response(
                {"detail": "Cannot delete a category that still has products assigned."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        categories_col().delete_one({"_id": oid})
        return Response({"deleted": True})


class AdminEnquiryListAPIView(AdminBaseAPIView):
    def get(self, request):
        query = {}
        status_filter = (request.query_params.get("status") or "").strip()
        search = (request.query_params.get("q") or "").strip()
        if status_filter and status_filter != "all":
            query["status"] = status_filter
        if search:
            regex = {"$regex": re.escape(search), "$options": "i"}
            query["$or"] = [
                {"full_name": regex},
                {"company_name": regex},
                {"email": regex},
                {"country": regex},
                {"product_interested": regex},
            ]
        items = serialize_docs(enquiries_col().find(query).sort("created_at", -1))
        return Response({"items": items})


class AdminEnquiryDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = enquiries_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Enquiry not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = EnquiryStatusSerializer(data=request.data)
        if not serializer.is_valid():
            return Response({"errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
        updates = {
            **serializer.validated_data,
            "is_seen": True,
            "updated_at": utc_now(),
        }
        enquiries_col().update_one({"_id": oid}, {"$set": updates})
        return Response(serialize_doc(enquiries_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        res = enquiries_col().delete_one({"_id": oid}) if oid else None
        if not res or res.deleted_count == 0:
            return Response({"detail": "Enquiry not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"deleted": True})


class AdminSiteContentAPIView(AdminBaseAPIView):
    parser_classes = [JSONParser]

    def get(self, request):
        docs = {doc["_id"]: serialize_doc(doc) for doc in site_content_col().find({})}
        services = serialize_docs(services_col().find({}).sort("display_order", 1))
        return Response({"content": docs, "services": services})

    def patch(self, request):
        section = request.data.get("section")
        payload = request.data.get("data")
        if section not in (
            "company_profile",
            "hero_banner",
            "statistics",
            "about_content",
            "quality_content",
            "why_choose_us",
            "global_collaboration",
            "theme_settings",
            "legal_content",
            "product_finder_config",
        ) or not isinstance(payload, dict):
            return Response(
                {"detail": "Valid section key and data object are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        payload.pop("_id", None)
        payload.pop("id", None)
        payload["updated_at"] = utc_now()
        site_content_col().update_one(
            {"_id": section}, {"$set": payload}, upsert=True
        )
        return Response(serialize_doc(site_content_col().find_one({"_id": section})))


class AdminServiceListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        items = serialize_docs(services_col().find({}).sort("display_order", 1))
        return Response({"items": items})

    def post(self, request):
        title = (request.data.get("title") or "").strip()
        if not title:
            return Response({"detail": "Service title is required."}, status=status.HTTP_400_BAD_REQUEST)
        highlights = request.data.get("highlights", [])
        if isinstance(highlights, str):
            highlights = [line.strip() for line in highlights.splitlines() if line.strip()]
        doc = {
            "title": title,
            "slug": _unique_slug(services_col(), title),
            "short_description": (request.data.get("short_description") or "").strip(),
            "full_description": (request.data.get("full_description") or "").strip(),
            "icon": (request.data.get("icon") or "bi-gear-wide-connected").strip(),
            "highlights": highlights,
            "image_url": (request.data.get("image_url") or "/static/img/svc-whitelabel.jpg").strip(),
            "image_public_id": (request.data.get("image_public_id") or "").strip(),
            "display_order": int(request.data.get("display_order") or 10),
            "show_on_home": bool(request.data.get("show_on_home", False)),
            "is_active": bool(request.data.get("is_active", True)),
        }
        res = services_col().insert_one(doc)
        doc["_id"] = res.inserted_id
        return Response(serialize_doc(doc), status=status.HTTP_201_CREATED)


class AdminServiceDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = services_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Service not found."}, status=status.HTTP_404_NOT_FOUND)
        allowed_fields = (
            "title",
            "short_description",
            "full_description",
            "icon",
            "highlights",
            "image_url",
            "image_public_id",
            "display_order",
            "is_active",
            "show_on_home",
        )
        updates = {k: request.data[k] for k in allowed_fields if k in request.data}
        if "highlights" in updates and isinstance(updates["highlights"], str):
            updates["highlights"] = [
                line.strip() for line in updates["highlights"].splitlines() if line.strip()
            ]
        if "display_order" in updates:
            updates["display_order"] = int(updates["display_order"])
        if "title" in updates and updates["title"].strip():
            updates["title"] = updates["title"].strip()
            updates["slug"] = _unique_slug(services_col(), updates["title"], exclude_id=oid)
        services_col().update_one({"_id": oid}, {"$set": updates})
        return Response(serialize_doc(services_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = services_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Service not found."}, status=status.HTTP_404_NOT_FOUND)
        if existing.get("image_public_id"):
            delete_media_file(existing["image_public_id"])
        services_col().delete_one({"_id": oid})
        return Response({"deleted": True})


class AdminGalleryListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        items = serialize_docs(gallery_col().find({}).sort("display_order", 1))
        return Response({"items": items})

    def post(self, request):
        title = (request.data.get("title") or "").strip()
        image_url = (request.data.get("image_url") or "").strip()
        if not title or not image_url:
            return Response(
                {"detail": "Title and image are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        doc = {
            "title": title,
            "section": (request.data.get("section") or "Facility").strip(),
            "caption": (request.data.get("caption") or "").strip(),
            "image_url": image_url,
            "image_public_id": request.data.get("image_public_id", ""),
            "display_order": int(request.data.get("display_order") or 10),
            "is_active": bool(request.data.get("is_active", True)),
            "created_at": utc_now(),
        }
        res = gallery_col().insert_one(doc)
        doc["_id"] = res.inserted_id
        return Response(serialize_doc(doc), status=status.HTTP_201_CREATED)


class AdminGalleryDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = gallery_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Gallery item not found."}, status=status.HTTP_404_NOT_FOUND)
        allowed = ("title", "section", "caption", "image_url", "image_public_id", "display_order", "is_active")
        updates = {k: request.data[k] for k in allowed if k in request.data}
        if "display_order" in updates:
            updates["display_order"] = int(updates["display_order"])
        gallery_col().update_one({"_id": oid}, {"$set": updates})
        return Response(serialize_doc(gallery_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = gallery_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Gallery item not found."}, status=status.HTTP_404_NOT_FOUND)
        if existing.get("image_public_id"):
            delete_media_file(existing["image_public_id"])
        gallery_col().delete_one({"_id": oid})
        return Response({"deleted": True})


class AdminCertificationListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        items = serialize_docs(certifications_col().find({}).sort("display_order", 1))
        return Response({"items": items})

    def post(self, request):
        title = (request.data.get("title") or "").strip()
        if not title:
            return Response({"detail": "Title is required."}, status=status.HTTP_400_BAD_REQUEST)
        doc = {
            "title": title,
            "authority": (request.data.get("authority") or "").strip(),
            "badge_label": (request.data.get("badge_label") or title[:12]).strip(),
            "badge_image_url": (request.data.get("badge_image_url") or "").strip(),
            "badge_image_public_id": (request.data.get("badge_image_public_id") or "").strip(),
            "description": (request.data.get("description") or "").strip(),
            "document_url": (request.data.get("document_url") or "").strip(),
            "document_public_id": (request.data.get("document_public_id") or "").strip(),
            "is_verified": bool(request.data.get("is_verified", True)),
            "display_order": int(request.data.get("display_order") or 10),
            "created_at": utc_now(),
        }
        res = certifications_col().insert_one(doc)
        doc["_id"] = res.inserted_id
        return Response(serialize_doc(doc), status=status.HTTP_201_CREATED)


class AdminCertificationDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = certifications_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        allowed = (
            "title",
            "authority",
            "badge_label",
            "badge_image_url",
            "badge_image_public_id",
            "description",
            "document_url",
            "document_public_id",
            "display_order",
            "is_verified",
        )
        updates = {k: request.data[k] for k in allowed if k in request.data}
        if "display_order" in updates:
            updates["display_order"] = int(updates["display_order"])
        certifications_col().update_one({"_id": oid}, {"$set": updates})
        return Response(serialize_doc(certifications_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        oid = parse_object_id(item_id)
        existing = certifications_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Certification not found."}, status=status.HTTP_404_NOT_FOUND)
        if existing.get("document_public_id"):
            delete_media_file(existing["document_public_id"])
        if existing.get("badge_image_public_id"):
            delete_media_file(existing["badge_image_public_id"])
        certifications_col().delete_one({"_id": oid})
        return Response({"deleted": True})


class AdminChangePasswordAPIView(AdminBaseAPIView):
    def post(self, request):
        current_pw = request.data.get("current_password") or ""
        new_pw = request.data.get("new_password") or ""
        if len(new_pw) < 8:
            return Response(
                {"detail": "New password must be at least 8 characters long."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        oid = parse_object_id(request.user.id)
        user_doc = users_col().find_one({"_id": oid}) if oid else None
        if not user_doc or not verify_password(current_pw, user_doc.get("password_hash", "")):
            return Response(
                {"detail": "Current password is incorrect."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        users_col().update_one(
            {"_id": oid},
            {"$set": {"password_hash": hash_password(new_pw)}},
        )
        return Response({"message": "Admin password updated successfully."})


def _serialize_admin_user(doc: dict) -> dict:
    item = serialize_doc(doc)
    item.pop("password_hash", None)
    return item


class AdminProfileAPIView(AdminBaseAPIView):
    def get(self, request):
        oid = parse_object_id(request.user.id)
        doc = users_col().find_one({"_id": oid}) if oid else None
        if not doc:
            return Response({"detail": "Admin account not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(_serialize_admin_user(doc))

    def patch(self, request):
        oid = parse_object_id(request.user.id)
        existing = users_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Admin account not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = AdminProfileSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"detail": "Please check your profile inputs.", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = serializer.validated_data
        email_lower = data["email"].lower()
        conflict = users_col().find_one(
            {
                "_id": {"$ne": oid},
                "$or": [{"username": data["username"]}, {"email": email_lower}],
            }
        )
        if conflict:
            return Response(
                {"detail": "Another admin already uses that username or email."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        users_col().update_one(
            {"_id": oid},
            {
                "$set": {
                    "full_name": data["full_name"],
                    "username": data["username"],
                    "email": email_lower,
                }
            },
        )
        updated = _serialize_admin_user(users_col().find_one({"_id": oid}))
        django_req = getattr(request, "_request", request)
        if hasattr(django_req, "session"):
            django_req.session["glovus_admin_meta"] = {
                "id": updated["id"],
                "username": updated["username"],
                "email": updated["email"],
                "full_name": updated["full_name"],
                "role": updated.get("role", "admin"),
            }
        return Response(updated)


class AdminUsersListCreateAPIView(AdminBaseAPIView):
    def get(self, request):
        users = [_serialize_admin_user(doc) for doc in users_col().find({}).sort("created_at", 1)]
        return Response({"items": users})

    def post(self, request):
        if getattr(request.user, "role", "") not in ("superadmin", "admin"):
            return Response(
                {"detail": "Only Superadmin or Admin roles can add admin accounts."},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = AdminUserManageSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"detail": "Please review the admin account fields.", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = serializer.validated_data
        password = data.pop("password", "") or ""
        if len(password) < 8:
            return Response(
                {"detail": "Password must be at least 8 characters long."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        email_lower = data["email"].lower()
        if users_col().find_one({"$or": [{"username": data["username"]}, {"email": email_lower}]}):
            return Response(
                {"detail": "An admin with that username or email already exists."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        now = utc_now()
        doc = {
            "username": data["username"],
            "email": email_lower,
            "full_name": data["full_name"],
            "password_hash": hash_password(password),
            "role": data["role"],
            "is_active": data["is_active"],
            "last_login": None,
            "created_at": now,
        }
        res = users_col().insert_one(doc)
        created = users_col().find_one({"_id": res.inserted_id})
        return Response(_serialize_admin_user(created), status=status.HTTP_201_CREATED)


class AdminUserDetailAPIView(AdminBaseAPIView):
    def patch(self, request, item_id):
        if getattr(request.user, "role", "") not in ("superadmin", "admin"):
            return Response(
                {"detail": "Only Superadmin or Admin roles can edit admin accounts."},
                status=status.HTTP_403_FORBIDDEN,
            )

        oid = parse_object_id(item_id)
        existing = users_col().find_one({"_id": oid}) if oid else None
        if not existing:
            return Response({"detail": "Admin account not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = AdminUserManageSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"detail": "Please review the admin account fields.", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = serializer.validated_data
        new_password = (data.pop("password", "") or "").strip()
        if new_password and len(new_password) < 8:
            return Response(
                {"detail": "New password must be at least 8 characters long."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if str(oid) == request.user.id and not data["is_active"]:
            return Response(
                {"detail": "You cannot disable your own active admin account."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        email_lower = data["email"].lower()
        conflict = users_col().find_one(
            {
                "_id": {"$ne": oid},
                "$or": [{"username": data["username"]}, {"email": email_lower}],
            }
        )
        if conflict:
            return Response(
                {"detail": "Another admin already uses that username or email."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        updates = {
            "full_name": data["full_name"],
            "username": data["username"],
            "email": email_lower,
            "role": data["role"],
            "is_active": data["is_active"],
        }
        if new_password:
            updates["password_hash"] = hash_password(new_password)

        users_col().update_one({"_id": oid}, {"$set": updates})
        return Response(_serialize_admin_user(users_col().find_one({"_id": oid})))

    def delete(self, request, item_id):
        if getattr(request.user, "role", "") not in ("superadmin", "admin"):
            return Response(
                {"detail": "Only Superadmin or Admin roles can remove admin accounts."},
                status=status.HTTP_403_FORBIDDEN,
            )

        oid = parse_object_id(item_id)
        if not oid:
            return Response({"detail": "Admin account not found."}, status=status.HTTP_404_NOT_FOUND)
        if str(oid) == request.user.id:
            return Response(
                {"detail": "You cannot delete your own active admin account."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        res = users_col().delete_one({"_id": oid})
        if res.deleted_count == 0:
            return Response({"detail": "Admin account not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response({"deleted": True})
