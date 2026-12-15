"""Admin Dashboard URL routes."""
from django.urls import path

from dashboard import views

urlpatterns = [
    path("login/", views.admin_login, name="dashboard_login"),
    path("logout/", views.admin_logout, name="dashboard_logout"),
    path("", views.dashboard_overview, name="dashboard_overview"),
    path("products/", views.dashboard_products, name="dashboard_products"),
    path("categories/", views.dashboard_categories, name="dashboard_categories"),
    path("enquiries/", views.dashboard_enquiries, name="dashboard_enquiries"),
    path("content/", views.dashboard_content, name="dashboard_content"),
    path("gallery/", views.dashboard_gallery, name="dashboard_gallery"),
    path("certifications/", views.dashboard_certifications, name="dashboard_certifications"),
    path("account/", views.dashboard_account, name="dashboard_account"),
]
