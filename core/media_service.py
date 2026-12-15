"""
Media management service integrating Cloudinary with safe local fallback.

Uploads images/documents to Cloudinary when credentials are configured in `.env`,
or stores them in `MEDIA_ROOT/uploads/<folder>/` for local development.
"""
import os
import re
import uuid
from pathlib import Path

import cloudinary
import cloudinary.uploader
from django.conf import settings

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

    # Local fallback storage in MEDIA_ROOT/uploads/<folder>/
    target_dir = Path(settings.MEDIA_ROOT) / "uploads" / folder
    target_dir.mkdir(parents=True, exist_ok=True)
    safe_name = f"{uuid.uuid4().hex}{ext}"
    dest_path = target_dir / safe_name
    with dest_path.open("wb+") as fh:
        for chunk in uploaded_file.chunks():
            fh.write(chunk)

    rel_url = f"{settings.MEDIA_URL}uploads/{folder}/{safe_name}".replace("\\", "/")
    return {
        "url": rel_url,
        "public_id": f"local:uploads/{folder}/{safe_name}",
        "width": None,
        "height": None,
        "format": ext.lstrip("."),
        "bytes": uploaded_file.size,
        "storage": "local",
    }


def delete_media_file(public_id: str) -> None:
    """Remove an uploaded asset from Cloudinary or local storage."""
    if not public_id:
        return
    if public_id.startswith("local:"):
        rel = public_id.split("local:", 1)[1]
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
