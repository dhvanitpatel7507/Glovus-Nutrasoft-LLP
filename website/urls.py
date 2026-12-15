"""Public website URL routes."""
from django.urls import path

from website import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("products/", views.products, name="products"),
    path("products/download-catalogue/", views.download_catalogue_pdf, name="download_catalogue_pdf"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"),
    path("manufacturing/", views.manufacturing, name="manufacturing"),
    path("infrastructure/", views.infrastructure, name="infrastructure"),
    path("quality-certifications/", views.quality, name="quality"),
    path("contact/", views.contact, name="contact"),
    path("privacy-policy/", views.privacy_policy, name="privacy_policy"),
    path("terms/", views.terms_of_use, name="terms"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("sitemap.xml", views.sitemap_xml, name="sitemap_xml"),
]
