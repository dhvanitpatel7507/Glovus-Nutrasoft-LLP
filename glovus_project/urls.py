"""Root URL configuration for Glovus Nutrasoft LLP."""
from django.urls import include, path, re_path

from core.media_service import serve_media_asset

urlpatterns = [
    path("api/", include("api.urls")),
    path("admin-panel/", include("dashboard.urls")),
    path("", include("website.urls")),
    re_path(r"^media/(?P<path>.*)$", serve_media_asset),
]

handler404 = "website.views.error_404"
handler500 = "website.views.error_500"
