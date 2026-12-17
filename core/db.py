"""
MongoDB database layer using PyMongo.

Provides singleton connection pooling, named collection accessors,
index initialization, and clean BSON-to-JSON serialization helpers.
"""
import logging
import re
from datetime import datetime, timezone
from functools import lru_cache

from bson import ObjectId
from bson.errors import InvalidId
from django.conf import settings
from pymongo import ASCENDING, DESCENDING, TEXT, MongoClient

logger = logging.getLogger(__name__)

_indexes_initialized = False


@lru_cache(maxsize=1)
def get_mongo_client() -> MongoClient:
    """Return a cached thread-safe PyMongo client."""
    return MongoClient(
        settings.MONGODB_URI,
        serverSelectionTimeoutMS=5000,
        connectTimeoutMS=5000,
        retryWrites=True,
    )


def get_db():
    """Return the configured primary MongoDB database."""
    client = get_mongo_client()
    db = client[settings.MONGODB_DB_NAME]
    ensure_indexes(db)
    return db


def ensure_indexes(db) -> None:
    """Create required MongoDB indexes once per process."""
    global _indexes_initialized
    if _indexes_initialized:
        return
    try:
        db.categories.create_index([("slug", ASCENDING)], unique=True)
        db.categories.create_index([("display_order", ASCENDING)])

        db.products.create_index([("slug", ASCENDING)], unique=True)
        db.products.create_index([("category_slug", ASCENDING), ("is_published", ASCENDING)])
        db.products.create_index([("name", TEXT), ("composition", TEXT), ("description", TEXT)])

        db.enquiries.create_index([("status", ASCENDING), ("created_at", DESCENDING)])
        db.enquiries.create_index([("email", ASCENDING)])

        db.users.create_index([("username", ASCENDING)], unique=True)
        db.users.create_index([("email", ASCENDING)], unique=True)

        db.services.create_index([("slug", ASCENDING)], unique=True)
        db.services.create_index([("display_order", ASCENDING)])

        db.gallery.create_index([("section", ASCENDING), ("display_order", ASCENDING)])
        db.certifications.create_index([("display_order", ASCENDING)])
        db.media_files.create_index([("rel_path", ASCENDING)], unique=True)

        # TTL index for Django sessions stored in MongoDB
        db.sessions.create_index([("expire_date", ASCENDING)], expireAfterSeconds=0)
        _indexes_initialized = True
    except Exception as exc:  # pragma: no cover - defensive logging if DB unavailable
        logger.warning("Could not initialize MongoDB indexes: %s", exc)


def products_col():
    return get_db().products


def categories_col():
    return get_db().categories


def enquiries_col():
    return get_db().enquiries


def users_col():
    return get_db().users


def services_col():
    return get_db().services


def site_content_col():
    return get_db().site_content


def gallery_col():
    return get_db().gallery


def certifications_col():
    return get_db().certifications


def sessions_col():
    return get_db().sessions


def media_files_col():
    return get_db().media_files


def parse_object_id(value: str):
    """Safely parse a string into a BSON ObjectId, returning None if invalid."""
    try:
        return ObjectId(str(value))
    except (InvalidId, TypeError):
        return None


def serialize_doc(doc: dict | None) -> dict | None:
    """Convert MongoDB document BSON fields into JSON/template-safe types."""
    if not doc:
        return None
    out = {}
    for key, val in doc.items():
        if key == "_id":
            out["id"] = str(val)
        elif isinstance(val, ObjectId):
            out[key] = str(val)
        elif isinstance(val, datetime):
            out[key] = val.isoformat()
        elif isinstance(val, list):
            out[key] = [
                serialize_doc(item) if isinstance(item, dict) else (str(item) if isinstance(item, ObjectId) else item)
                for item in val
            ]
        elif isinstance(val, dict):
            out[key] = serialize_doc(val)
        else:
            out[key] = val
    return out


def serialize_docs(cursor) -> list[dict]:
    """Serialize an iterable of MongoDB documents."""
    return [serialize_doc(doc) for doc in cursor]


def slugify_text(text: str) -> str:
    """Generate a URL-safe slug from text."""
    cleaned = re.sub(r"[^a-zA-Z0-9\s-]", "", (text or "").strip().lower())
    return re.sub(r"[-\s]+", "-", cleaned).strip("-") or "item"


def utc_now() -> datetime:
    """Return timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)
