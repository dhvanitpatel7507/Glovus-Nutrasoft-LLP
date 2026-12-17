"""
Media management service integrating Cloudinary with persistent MongoDB storage.

Uploads images/documents to Cloudinary when credentials are configured,
or stores binary assets directly in MongoDB (`media_files` collection) with
a fast local disk cache under `MEDIA_ROOT/uploads/<folder>/` so uploads survive
ephemeral container restarts on cloud hosts like Render.
"""
import mimetypes
import os
import re
import uuid
from pathlib import Path

from bson.binary import Binary
import cloudinary
import cloudinary.uploader
from django.conf import settings
from django.http import Http404, HttpResponse
from django.utils._os import safe_join

from core.db import media_files_col, utc_now

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".svg"}
ALLOWED_DOC_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".svg", ".pdf"}
MAX_UPLOAD_BYTES = 8 * 1024 * 1024  # 8 MB


def is_cloudinary_configured() -> bool:
    """Return True if all Cloudinary credentials are present."""
    return bool(
        settings.CLOUDINARY_CLOUD_NAME
        and settings.CLOUDINARY_API_KEY
        and settings.CLOUDINARY_API_SECRET
    )


def _configure_cloudinary() -> None:
    cloudinary.config(
        cloud_name=settings.CLOUDINARY_CLOUD_NAME,
        api_key=settings.CLOUDINARY_API_KEY,
        api_secret=settings.CLOUDINARY_API_SECRET,
        secure=True,
    )


def _guess_content_type(filename: str, fallback: str = "application/octet-stream") -> str:
    guessed, _ = mimetypes.guess_type(filename)
    return guessed or fallback


def upload_media_file(uploaded_file, folder: str = "products", allow_pdf: bool = False) -> dict:
    """
    Validate and upload an image/document file.

    Returns dict: {url, public_id, width, height, format, bytes, storage}.
    """
    if not uploaded_file:
        raise ValueError("No file provided.")

    ext = Path(uploaded_file.name).suffix.lower()
    allowed = ALLOWED_DOC_EXTENSIONS if allow_pdf else ALLOWED_IMAGE_EXTENSIONS
    if ext not in allowed:
        raise ValueError(
            f"Unsupported file format '{ext}'. Allowed: {', '.join(sorted(allowed))}."
        )

    if uploaded_file.size > MAX_UPLOAD_BYTES:
        raise ValueError("File exceeds maximum allowed size of 8 MB.")

    if ext == ".svg":
        raw_svg = uploaded_file.read().decode("utf-8", errors="ignore").lower()
        uploaded_file.seek(0)
        if "<svg" not in raw_svg:
            raise ValueError("Uploaded SVG file does not contain a valid <svg> element.")
        if re.search(r"(<script|\bon[a-z]+\s*=|javascript:)", raw_svg):
            raise ValueError("SVG contains disallowed active script content.")

    if is_cloudinary_configured():
        _configure_cloudinary()
        resource_type = "auto" if allow_pdf else "image"
        result = cloudinary.uploader.upload(
            uploaded_file,
            folder=f"glovus_nutrasoft/{folder}",
            resource_type=resource_type,
            use_filename=True,
            unique_filename=True,
            overwrite=False,
        )
        return {
            "url": result.get("secure_url"),
            "public_id": result.get("public_id", ""),
            "width": result.get("width"),
            "height": result.get("height"),
            "format": result.get("format", ext.lstrip(".")),
            "bytes": result.get("bytes", uploaded_file.size),
            "storage": "cloudinary",
        }

    # Persistent MongoDB binary storage + local disk cache
    file_bytes = b"".join(uploaded_file.chunks())
    safe_name = f"{uuid.uuid4().hex}{ext}"
    rel_path = f"uploads/{folder}/{safe_name}".replace("\\", "/")
    public_id = f"mongo:{rel_path}"
    content_type = _guess_content_type(
        uploaded_file.name,
        getattr(uploaded_file, "content_type", "") or "application/octet-stream",
    )

    media_files_col().update_one(
        {"rel_path": rel_path},
        {
            "$set": {
                "rel_path": rel_path,
                "public_id": public_id,
                "filename": uploaded_file.name,
                "content_type": content_type,
                "data": Binary(file_bytes),
                "bytes": len(file_bytes),
                "created_at": utc_now(),
            }
        },
        upsert=True,
    )

    try:
        dest_path = Path(settings.MEDIA_ROOT) / rel_path
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        dest_path.write_bytes(file_bytes)
    except OSError:
        pass

    rel_url = f"{settings.MEDIA_URL}{rel_path}".replace("\\", "/")
    return {
        "url": rel_url,
        "public_id": public_id,
        "width": None,
        "height": None,
        "format": ext.lstrip("."),
        "bytes": len(file_bytes),
        "storage": "mongodb",
    }


def media_exists(rel_url: str) -> bool:
    """Return True if a /media/... file exists either on disk or in MongoDB."""
    if not rel_url or not rel_url.startswith(settings.MEDIA_URL):
        return False
    rel_path = rel_url[len(settings.MEDIA_URL):].lstrip("/").replace("\\", "/")
    try:
        disk_path = Path(safe_join(str(settings.MEDIA_ROOT), rel_path))
        if disk_path.is_file():
            return True
    except ValueError:
        return False
    return bool(media_files_col().find_one({"rel_path": rel_path}, {"_id": 1}))


def serve_media_asset(request, path: str) -> HttpResponse:
    """Serve uploaded media from local disk cache or persistent MongoDB storage."""
    rel_path = (path or "").lstrip("/").replace("\\", "/")
    if not rel_path:
        raise Http404("Media file not found.")

    try:
        disk_path = Path(safe_join(str(settings.MEDIA_ROOT), rel_path))
    except ValueError:
        raise Http404("Invalid media path.")

    if disk_path.is_file():
        resp = HttpResponse(disk_path.read_bytes(), content_type=_guess_content_type(str(disk_path)))
        resp["Cache-Control"] = "public, max-age=86400"
        return resp

    doc = media_files_col().find_one({"rel_path": rel_path})
    if doc and doc.get("data"):
        raw_bytes = bytes(doc["data"])
        try:
            disk_path.parent.mkdir(parents=True, exist_ok=True)
            disk_path.write_bytes(raw_bytes)
        except OSError:
            pass
        resp = HttpResponse(
            raw_bytes,
            content_type=doc.get("content_type") or _guess_content_type(rel_path),
        )
        resp["Cache-Control"] = "public, max-age=86400"
        return resp

    raise Http404("Media file not found.")


def delete_media_file(public_id: str) -> None:
    """Remove an uploaded asset from MongoDB, local disk cache, or Cloudinary."""
    if not public_id:
        return
    if public_id.startswith(("local:", "mongo:")):
        rel = public_id.split(":", 1)[1].lstrip("/").replace("\\", "/")
        try:
            media_files_col().delete_many({"$or": [{"public_id": public_id}, {"rel_path": rel}]})
        except Exception:
            pass
        target = Path(settings.MEDIA_ROOT) / rel
        if target.exists() and target.is_file():
            try:
                os.remove(target)
            except OSError:
                pass
    elif is_cloudinary_configured():
        _configure_cloudinary()
        try:
            cloudinary.uploader.destroy(public_id, invalidate=True)
        except Exception:
            pass
