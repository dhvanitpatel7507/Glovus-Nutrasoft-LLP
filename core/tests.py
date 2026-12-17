"""Automated verification tests for Glovus Nutrasoft LLP (MongoDB-backed)."""
import io
import json

from pathlib import Path

from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, SimpleTestCase
from PIL import Image

from core.db import enquiries_col, media_files_col, products_col


class GlovusPlatformTests(SimpleTestCase):
    def setUp(self):
        self.client = Client()

    def test_public_pages_render_200(self):
        routes = [
            "/",
            "/about/",
            "/products/",
            "/products/custom-softgel-capsule-rotary-die-series/",
            "/manufacturing/",
            "/infrastructure/",
            "/quality-certifications/",
            "/contact/",
            "/privacy-policy/",
            "/terms/",
        ]
        for route in routes:
            res = self.client.get(route)
            self.assertEqual(res.status_code, 200, f"Failed on {route}")

        # 404 handling
        res_404 = self.client.get("/non-existent-page-xyz/")
        self.assertEqual(res_404.status_code, 404)

    def test_public_api_products_and_categories(self):
        res_cats = self.client.get("/api/categories/")
        self.assertEqual(res_cats.status_code, 200)
        self.assertGreaterEqual(len(res_cats.json()["items"]), 6)

        res_prods = self.client.get("/api/products/?category=softgel-capsules&q=Softgel")
        self.assertEqual(res_prods.status_code, 200)
        data = res_prods.json()
        self.assertGreaterEqual(data["total"], 1)
        self.assertEqual(data["items"][0]["category_slug"], "softgel-capsules")

    def test_enquiry_validation_and_creation(self):
        bad_res = self.client.post(
            "/api/enquiries/",
            data=json.dumps({"full_name": "Test"}),
            content_type="application/json",
        )
        self.assertEqual(bad_res.status_code, 400)

        for invalid_phone in ("98765", "987654321012", "abcdefghij"):
            phone_err = self.client.post(
                "/api/enquiries/",
                data=json.dumps(
                    {
                        "full_name": "Phone Check",
                        "company_name": "Phone Check Pharma",
                        "email": "phonecheck@example.com",
                        "phone": invalid_phone,
                        "country": "India",
                        "message": "Invalid phone length test.",
                    }
                ),
                content_type="application/json",
            )
            self.assertEqual(phone_err.status_code, 400, f"Expected 400 for {invalid_phone}")

        ok_payload = {
            "full_name": "Verification Test Partner",
            "company_name": "Test Pharma Ltd",
            "email": "verify@example.com",
            "phone": "+91 9876543210",
            "country": "India",
            "product_interested": "Softgel Capsules",
            "service_required": "White Label Manufacturing",
            "message": "Automated test enquiry for verification.",
        }
        ok_res = self.client.post(
            "/api/enquiries/",
            data=json.dumps(ok_payload),
            content_type="application/json",
        )
        self.assertEqual(ok_res.status_code, 201)
        body = ok_res.json()
        self.assertIn("whatsapp_url", body)
        self.assertTrue(body["whatsapp_url"].startswith("https://wa.me/"))

        # Clean up test enquiry from MongoDB
        enquiries_col().delete_many({"email": "verify@example.com"})

    def test_admin_auth_product_crud_and_upload(self):
        # Unauthenticated dashboard redirects to login
        dash_anon = self.client.get("/admin-panel/")
        self.assertEqual(dash_anon.status_code, 302)
        self.assertIn("/admin-panel/login/", dash_anon["Location"])

        # Unauthenticated admin API denied
        api_anon = self.client.get("/api/admin/stats/")
        self.assertIn(api_anon.status_code, (401, 403))

        # Sign in with seeded admin credentials
        login_res = self.client.post(
            "/admin-panel/login/",
            {"username": "admin", "password": "GlovusAdmin@2026"},
        )
        self.assertEqual(login_res.status_code, 302)

        # Authenticated overview & all admin dashboard pages work
        admin_pages = [
            "/admin-panel/",
            "/admin-panel/products/",
            "/admin-panel/categories/",
            "/admin-panel/enquiries/",
            "/admin-panel/content/",
            "/admin-panel/gallery/",
            "/admin-panel/certifications/",
            "/admin-panel/account/",
        ]
        for page in admin_pages:
            res = self.client.get(page)
            self.assertEqual(res.status_code, 200, f"Admin page failed: {page}")
            body = res.content.decode("utf-8")
            self.assertNotIn("{{", body)
            self.assertNotIn("{%", body)

        # Verify statistics editor actually renders the 4 verified stat inputs
        content_page = self.client.get("/admin-panel/content/").content.decode("utf-8")
        self.assertIn("Year Established", content_page)
        self.assertIn("Formulations Manufactured", content_page)

        stats_res = self.client.get("/api/admin/stats/")
        self.assertEqual(stats_res.status_code, 200)
        self.assertGreaterEqual(stats_res.json()["total_products"], 6)

        # Test media upload (persistent MongoDB fallback even if local disk cache is deleted)
        buf = io.BytesIO()
        Image.new("RGB", (64, 64), color=(6, 38, 83)).save(buf, format="PNG")
        buf.seek(0)
        upload_file = SimpleUploadedFile("test_upload.png", buf.read(), content_type="image/png")
        up_res = self.client.post("/api/admin/upload/", {"file": upload_file, "folder": "products"})
        self.assertEqual(up_res.status_code, 201)
        up_data = up_res.json()
        self.assertIn("url", up_data)

        # Simulate container disk wipe (e.g. Render restart) and confirm image still serves 200 from MongoDB
        rel_path = up_data["url"].replace("/media/", "", 1)
        disk_cache = Path(settings.MEDIA_ROOT) / rel_path
        if disk_cache.exists():
            disk_cache.unlink()
        served_res = self.client.get(up_data["url"])
        self.assertEqual(served_res.status_code, 200)
        self.assertEqual(served_res["Content-Type"], "image/png")

        # Test valid SVG upload succeeds and malicious SVG is rejected
        svg_ok = SimpleUploadedFile(
            "seal.svg",
            b'<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><circle cx="10" cy="10" r="8"/></svg>',
            content_type="image/svg+xml",
        )
        svg_res = self.client.post("/api/admin/upload/", {"file": svg_ok, "folder": "certifications"})
        self.assertEqual(svg_res.status_code, 201)
        self.assertEqual(svg_res.json()["format"], "svg")
        media_files_col().delete_many({"public_id": svg_res.json()["public_id"]})

        svg_bad = SimpleUploadedFile(
            "bad.svg",
            b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>',
            content_type="image/svg+xml",
        )
        self.assertEqual(self.client.post("/api/admin/upload/", {"file": svg_bad, "folder": "certifications"}).status_code, 400)

        # Create, toggle, and delete a test product via Admin API
        cat_id = self.client.get("/api/admin/categories/").json()["items"][0]["id"]
        create_res = self.client.post(
            "/api/admin/products/",
            data=json.dumps(
                {
                    "name": "Temp Automated Test Softgel",
                    "category_id": cat_id,
                    "composition": "Test Specification",
                    "description": "Created during automated test.",
                    "packaging_info": "10x10 Blister",
                    "image_url": up_data["url"],
                    "image_public_id": up_data["public_id"],
                    "is_published": True,
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(create_res.status_code, 201)
        prod_id = create_res.json()["id"]

        del_res = self.client.delete(f"/api/admin/products/{prod_id}/")
        self.assertEqual(del_res.status_code, 200)
        self.assertIsNone(products_col().find_one({"name": "Temp Automated Test Softgel"}))

        # Test theme customization reflects on homepage and resets cleanly
        theme_res = self.client.patch(
            "/api/admin/content/",
            data=json.dumps({"section": "theme_settings", "data": {"secondary_color": "#E5B24C"}}),
            content_type="application/json",
        )
        self.assertEqual(theme_res.status_code, 200)
        home_html = self.client.get("/").content.decode("utf-8")
        self.assertIn("#E5B24C", home_html)
        self.client.patch(
            "/api/admin/content/",
            data=json.dumps({"section": "theme_settings", "data": {"secondary_color": "#D9A441"}}),
            content_type="application/json",
        )

        # Test Service CRUD via Admin API
        svc_create = self.client.post(
            "/api/admin/services/",
            data=json.dumps(
                {
                    "title": "Temp Test Service",
                    "short_description": "Short desc",
                    "full_description": "Full desc",
                    "highlights": "Item 1\nItem 2",
                    "is_active": True,
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(svc_create.status_code, 201)
        svc_id = svc_create.json()["id"]
        svc_patch = self.client.patch(
            f"/api/admin/services/{svc_id}/",
            data=json.dumps({"title": "Temp Test Service Updated"}),
            content_type="application/json",
        )
        self.assertEqual(svc_patch.status_code, 200)
        self.assertEqual(svc_patch.json()["title"], "Temp Test Service Updated")
        svc_del = self.client.delete(f"/api/admin/services/{svc_id}/")
        self.assertEqual(svc_del.status_code, 200)

        # Test Change Password rejects wrong current password cleanly
        pw_res = self.client.post(
            "/api/admin/change-password/",
            data=json.dumps({"current_password": "wrong", "new_password": "NewPassword123"}),
            content_type="application/json",
        )
        self.assertEqual(pw_res.status_code, 400)

        # Test Admin Profile update & restore, plus Admin Team CRUD
        prof_orig = self.client.get("/api/admin/profile/").json()
        prof_patch = self.client.patch(
            "/api/admin/profile/",
            data=json.dumps(
                {
                    "full_name": "Updated Admin Name",
                    "username": prof_orig["username"],
                    "email": prof_orig["email"],
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(prof_patch.status_code, 200)
        self.assertEqual(prof_patch.json()["full_name"], "Updated Admin Name")
        # Restore original admin profile name
        self.client.patch(
            "/api/admin/profile/",
            data=json.dumps(
                {
                    "full_name": prof_orig["full_name"],
                    "username": prof_orig["username"],
                    "email": prof_orig["email"],
                }
            ),
            content_type="application/json",
        )

        # Cannot delete self
        self_del = self.client.delete(f"/api/admin/users/{prof_orig['id']}/")
        self.assertEqual(self_del.status_code, 400)

        # Create, update details/password, and delete secondary admin user
        usr_create = self.client.post(
            "/api/admin/users/",
            data=json.dumps(
                {
                    "full_name": "Test Sub Admin",
                    "username": "testsubadmin",
                    "email": "testsubadmin@example.com",
                    "role": "editor",
                    "is_active": True,
                    "password": "SubAdminPass@1",
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(usr_create.status_code, 201)
        sub_id = usr_create.json()["id"]
        self.assertNotIn("password_hash", usr_create.json())

        usr_patch = self.client.patch(
            f"/api/admin/users/{sub_id}/",
            data=json.dumps(
                {
                    "full_name": "Test Sub Admin Updated",
                    "username": "testsubadmin",
                    "email": "testsubadmin@example.com",
                    "role": "admin",
                    "is_active": True,
                    "password": "SubAdminPass@2",
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(usr_patch.status_code, 200)
        self.assertEqual(usr_patch.json()["role"], "admin")
        self.assertEqual(self.client.delete(f"/api/admin/users/{sub_id}/").status_code, 200)

        # Test new enquiry shows notification dot & count on Admin Enquiries sidebar
        enq_res = self.client.post(
            "/api/enquiries/",
            data=json.dumps(
                {
                    "full_name": "Badge Dot Test Client",
                    "company_name": "Badge Dot Pharma",
                    "email": "badgedot@example.com",
                    "phone": "9016209471",
                    "country": "India",
                    "message": "Testing admin notification badge.",
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(enq_res.status_code, 201)
        admin_html = self.client.get("/admin-panel/").content.decode("utf-8")
        self.assertIn('id="adminEnquiryBadge"', admin_html)
        self.assertIn('data-count="1"', admin_html)

        # First check on Enquiries shows new enquiry as "New" and clears sidebar dot
        enq_id = enq_res.json()["enquiry_id"]
        enq_page = self.client.get("/admin-panel/enquiries/").content.decode("utf-8")
        self.assertIn('data-count="0"', enq_page)
        self.assertIn('enquiry-notif-badge d-none', enq_page)
        enq_first_list = self.client.get("/api/admin/enquiries/").json()["items"]
        first_doc = next(item for item in enq_first_list if item["id"] == enq_id)
        self.assertEqual(first_doc["status"], "New")
        self.assertTrue(first_doc["is_seen"])

        # Returning to Overview keeps the dot gone
        overview_after = self.client.get("/admin-panel/").content.decode("utf-8")
        self.assertIn('data-count="0"', overview_after)
        self.assertIn('enquiry-notif-badge d-none', overview_after)

        # Next check on Enquiries without answering moves it automatically to Pending
        self.client.get("/admin-panel/enquiries/")
        second_list = self.client.get("/api/admin/enquiries/").json()["items"]
        second_doc = next(item for item in second_list if item["id"] == enq_id)
        self.assertEqual(second_doc["status"], "Pending")

        # Answering / marking Completed persists as Completed across future visits
        comp_res = self.client.patch(
            f"/api/admin/enquiries/{enq_id}/",
            data=json.dumps({"status": "Completed", "admin_notes": "Sent quote on WhatsApp"}),
            content_type="application/json",
        )
        self.assertEqual(comp_res.status_code, 200)
        self.assertEqual(comp_res.json()["status"], "Completed")

        self.client.get("/admin-panel/enquiries/")
        third_list = self.client.get("/api/admin/enquiries/").json()["items"]
        third_doc = next(item for item in third_list if item["id"] == enq_id)
        self.assertEqual(third_doc["status"], "Completed")

        enquiries_col().delete_many({"email": "badgedot@example.com"})
