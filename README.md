# Glovus Nutrasoft LLP — Pharmaceutical & Nutraceutical Manufacturing Platform

Full-stack corporate web platform & CMS built with **Django**, **Django REST Framework**, **MongoDB (PyMongo)**, **Bootstrap 5**, **AOS**, and **Cloudinary**.

## Technology Stack
- **Backend:** Python 3.13, Django 6.1, Django REST Framework
- **Database:** MongoDB via PyMongo (`DATABASES = {}` — SQLite is not used; sessions and admin auth run directly on MongoDB)
- **Frontend:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons, AOS Animations, Vanilla JS + Fetch AJAX
- **Media:** Cloudinary integration with local `media/uploads/` fallback when keys are unset
- **Integrations:** SMTP Email notifications, WhatsApp Business deep-links, Google Maps embed

## Brand System
- Primary Navy Blue: `#062653`
- Secondary Gold: `#D9A441`
- Background Surfaces: `#FFFFFF` / `#F7F8FA`
- Dark Text: `#17243A`

## Local Setup
1. Activate the virtual environment and install dependencies:
   ```powershell
   .\.venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Configure environment variables in `.env` (see `.env.example`):
   - `MONGODB_URI` & `MONGODB_DB_NAME`
   - `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` (optional in local dev)
   - `EMAIL_BACKEND`, `EMAIL_HOST`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`
3. Seed verified company content, categories, services, and default admin user into MongoDB:
   ```powershell
   python manage.py seed_db
   ```
4. Collect static files and start the server:
   ```powershell
   python manage.py collectstatic --noinput
   python manage.py runserver
   ```

## Key URLs
- Public Website: `http://127.0.0.1:8000/`
- Product Catalogue: `http://127.0.0.1:8000/products/`
- Contact & Business Enquiry: `http://127.0.0.1:8000/contact/`
- Admin Dashboard: `http://127.0.0.1:8000/admin-panel/`
  - Default seeded credentials (change via `.env` or MongoDB `users` collection): `admin` / `GlovusAdmin@2026`
- REST API Base: `http://127.0.0.1:8000/api/`

## Automated Verification
```powershell
python manage.py test core.tests -v 2
```
