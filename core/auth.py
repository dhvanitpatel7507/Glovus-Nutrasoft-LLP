"""
MongoDB-backed authentication and authorization helpers.

Provides PBKDF2-SHA256 password hashing, session user management,
view protection decorators, and DRF authentication/permission classes.
"""
import hashlib
import hmac
import secrets
from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect
from rest_framework.authentication import BaseAuthentication
from rest_framework.permissions import BasePermission

from core.db import parse_object_id, serialize_doc, users_col, utc_now

SESSION_USER_KEY = "glovus_admin_user_id"


class MongoUser:
    """Lightweight authenticated user representation backed by MongoDB."""

    def __init__(self, doc: dict):
        self.id = str(doc.get("_id") or doc.get("id"))
        self.username = doc.get("username", "")
        self.email = doc.get("email", "")
        self.full_name = doc.get("full_name", self.username)
        self.role = doc.get("role", "admin")
        self.is_active = bool(doc.get("is_active", True))
        self.is_authenticated = True
        self.is_staff = self.role in ("superadmin", "admin", "editor")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "full_name": self.full_name,
            "role": self.role,
        }


def hash_password(raw_password: str) -> str:
    """Hash a password using PBKDF2-HMAC-SHA256 with a random salt."""
    salt = secrets.token_hex(16)
    iterations = 260_000
    digest = hashlib.pbkdf2_hmac(
        "sha256", raw_password.encode("utf-8"), salt.encode("utf-8"), iterations
    ).hex()
    return f"pbkdf2_sha256${iterations}${salt}${digest}"


def verify_password(raw_password: str, stored_hash: str) -> bool:
    """Constant-time password verification against stored PBKDF2 hash."""
    try:
        algorithm, iter_str, salt, expected_hex = stored_hash.split("$", 3)
        if algorithm != "pbkdf2_sha256":
            return False
        iterations = int(iter_str)
        actual_hex = hashlib.pbkdf2_hmac(
            "sha256", raw_password.encode("utf-8"), salt.encode("utf-8"), iterations
        ).hex()
        return hmac.compare_digest(actual_hex, expected_hex)
    except Exception:
        return False


def authenticate_admin(username_or_email: str, password: str) -> MongoUser | None:
    """Validate credentials against the MongoDB `users` collection."""
    ident = (username_or_email or "").strip()
    if not ident or not password:
        return None
    doc = users_col().find_one(
        {
            "$or": [{"username": ident}, {"email": ident.lower()}],
            "is_active": True,
        }
    )
    if not doc or not verify_password(password, doc.get("password_hash", "")):
        return None
    users_col().update_one({"_id": doc["_id"]}, {"$set": {"last_login": utc_now()}})
    return MongoUser(doc)


def login_admin(request, user: MongoUser) -> None:
    """Attach authenticated admin user ID to the MongoDB session."""
    request.session.cycle_key()
    request.session[SESSION_USER_KEY] = user.id
    request.session["glovus_admin_meta"] = user.to_dict()


def logout_admin(request) -> None:
    """Clear the current admin session."""
    request.session.pop(SESSION_USER_KEY, None)
    request.session.pop("glovus_admin_meta", None)
    request.session.flush()


def get_current_admin(request) -> MongoUser | None:
    """Resolve the logged-in MongoDB admin user from the session."""
    uid = request.session.get(SESSION_USER_KEY)
    oid = parse_object_id(uid) if uid else None
    if not oid:
        return None
    doc = users_col().find_one({"_id": oid, "is_active": True})
    if not doc:
        return None
    return MongoUser(doc)


def admin_required(view_func):
    """Decorator protecting dashboard HTML views."""

    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        admin_user = get_current_admin(request)
        if not admin_user:
            messages.warning(request, "Please sign in to access the Admin Dashboard.")
            return redirect(f"/admin-panel/login/?next={request.path}")
        request.admin_user = admin_user
        return view_func(request, *args, **kwargs)

    return _wrapped


class MongoSessionAuthentication(BaseAuthentication):
    """DRF Authentication class using the MongoDB-backed session."""

    def authenticate(self, request):
        django_request = getattr(request, "_request", request)
        admin_user = get_current_admin(django_request)
        if not admin_user:
            return None
        return (admin_user, None)


class IsMongoAdmin(BasePermission):
    """DRF Permission ensuring request is authenticated as an active admin."""

    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        return bool(user and getattr(user, "is_authenticated", False) and getattr(user, "is_staff", False))
