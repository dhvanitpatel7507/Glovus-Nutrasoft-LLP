"""
Idempotent seed data for Glovus Nutrasoft LLP.

Uses only verified company details from the official company profile & flyer.
Does NOT fabricate medical claims, dosages, or unverified certifications.
"""
import os

from core.auth import hash_password
from core.media_service import media_exists
from core.db import (
    categories_col,
    certifications_col,
    gallery_col,
    products_col,
    services_col,
    site_content_col,
    users_col,
    utc_now,
)


def seed_all() -> dict:
    """Populate MongoDB collections idempotently. Returns summary counts."""
    now = utc_now()
    summary = {}

    # 1. Site Content Documents
    site_docs = [
        {
            "_id": "company_profile",
            "company_name": "Glovus Nutrasoft LLP",
            "short_name": "Glovus Nutrasoft",
            "tagline": "Premium Nutraceutical Softgel Manufacturer",
            "hero_headline": "YOUR BRAND. OUR MANUFACTURING EXPERTISE.",
            "hero_subheadline": "Your Trusted Partner in Pharmaceutical & Nutraceutical Manufacturing.",
            "intro_title": "About Glovus Nutrasoft LLP",
            "intro_text": (
                "Glovus Nutrasoft LLP is a trusted name in the nutraceutical industry, "
                "delivering high-quality softgel, tablet, capsule and syrup formulations "
                "that support better health and well-being. Established in 2015, with 11+ "
                "years of expertise, we manufacture 500+ formulations for global partners "
                "under White Label and Third-Party Manufacturing."
            ),
            "intro_subtext": (
                "Quality, innovation and customer satisfaction are at the heart of "
                "everything we do."
            ),
            "phone": "+91 9016209471",
            "whatsapp": "919016209471",
            "founder_name": "Mrs. Rekha Vashishtha",
            "founder_role": "Founder",
            "email": "info.glovusnutrasoft@gmail.com",
            "website": "www.glovusnutrasoft.com",
            "address": "Plant: 11, Paradise I Park, Chacharvadi Vasna, Ahmedabad (Guj.) 382213, India",
            "logo_url": "/static/img/glovus-logo.png",
            "logo_public_id": "",
            "favicon_url": "/static/img/glovus-logo.png",
            "google_maps_embed_url": "https://www.google.com/maps?q=Paradise+I+Park,+Chacharvadi+Vasna,+Ahmedabad,+Gujarat+382213,+India&output=embed",
            "footer_copyright": "Glovus Nutrasoft LLP. All rights reserved.",
            "export_countries": [
                {"name": "Philippines", "code": "PH"},
                {"name": "Kazakhstan", "code": "KZ"},
                {"name": "Uganda", "code": "UG"},
                {"name": "Nepal", "code": "NP"},
                {"name": "Vietnam", "code": "VN"},
                {"name": "Brazil", "code": "BR"},
                {"name": "Sri Lanka", "code": "LK"},
            ],
            "social_links": {
                "linkedin": "https://www.linkedin.com",
                "facebook": "https://www.facebook.com/share/1FXU1i4LVv/",
                "instagram": "https://www.instagram.com/glovus_nutrasoft/?utm_source=ig_web_button_share_sheet",
            },
            "updated_at": now,
        },
        {
            "_id": "hero_banner",
            "eyebrow": "WHO-GMP & ISO CERTIFIED MANUFACTURING PARTNER",
            "headline": "YOUR BRAND. OUR MANUFACTURING EXPERTISE.",
            "subtext": (
                "Your Trusted Partner in Pharmaceutical & Nutraceutical Manufacturing — "
                "delivering softgel, tablet, hard gelatin capsule, and syrup formulations "
                "across global markets since 2015."
            ),
            "primary_cta_label": "Explore Our Products",
            "primary_cta_url": "/products/",
            "secondary_cta_label": "Become Our Partner",
            "secondary_cta_url": "/contact/",
            "image_url": "/static/img/hero-pharma.jpg",
            "cta_headline": "LET'S BUILD YOUR BRAND TOGETHER.",
            "cta_subtext": (
                "Partner with Glovus Nutrasoft LLP for scalable White Label, Private Label, "
                "and Third-Party Pharmaceutical & Nutraceutical Manufacturing."
            ),
            "updated_at": now,
        },
        {
            "_id": "statistics",
            "items": [
                {
                    "key": "year_established",
                    "value": 2015,
                    "suffix": "",
                    "label": "Year Established",
                    "icon": "bi-calendar-check",
                },
                {
                    "key": "years_experience",
                    "value": 11,
                    "suffix": "+",
                    "label": "Years of Experience",
                    "icon": "bi-award",
                },
                {
                    "key": "formulations_manufactured",
                    "value": 500,
                    "suffix": "+",
                    "label": "Formulations Manufactured",
                    "icon": "bi-capsule-pill",
                },
                {
                    "key": "countries_served",
                    "value": 8,
                    "suffix": "+",
                    "label": "Countries Served",
                    "icon": "bi-globe2",
                },
            ],
            "updated_at": now,
        },
        {
            "_id": "why_choose_us",
            "items": [
                {
                    "title": "Manufacturing Expertise",
                    "description": "Over 11 years of focused pharmaceutical and nutraceutical dosage manufacturing across 500+ formulations since 2015.",
                    "icon": "bi-gear-wide-connected",
                },
                {
                    "title": "Quality Assurance",
                    "description": "WHO-GMP and ISO aligned manufacturing discipline with rigorous in-process and finished-batch quality checks.",
                    "icon": "bi-shield-check",
                },
                {
                    "title": "Advanced Infrastructure",
                    "description": "Dedicated cleanroom lines in Ahmedabad, Gujarat engineered for softgels, tablets, hard capsules, and liquid syrups.",
                    "icon": "bi-building-check",
                },
                {
                    "title": "Custom Formulations",
                    "description": "Flexible formulation development tailored to partner specifications, regulatory dossiers, and regional market preferences.",
                    "icon": "bi-eyedropper",
                },
                {
                    "title": "Reliable Partnerships",
                    "description": "Transparent timelines, consistent batch-to-batch reproducibility, and dedicated account coordination from pilot to scale.",
                    "icon": "bi-people",
                },
                {
                    "title": "International Business Support",
                    "description": "Export-ready packaging, stability documentation support, and proven fulfillment across 8+ international markets.",
                    "icon": "bi-globe-americas",
                },
            ],
            "updated_at": now,
        },
        {
            "_id": "about_content",
            "history": (
                "Founded in 2015 in Ahmedabad, Gujarat (India), Glovus Nutrasoft LLP began with "
                "a clear focus on precision softgel and nutraceutical manufacturing. Over 11+ years "
                "of continuous operational growth, we have expanded into a full-spectrum contract "
                "manufacturing partner serving domestic and international healthcare brands across "
                "500+ formulations."
            ),
            "vision": (
                "To be a globally preferred pharmaceutical and nutraceutical manufacturing partner "
                "recognized for formulation excellence, regulatory integrity, and dependable supply."
            ),
            "mission": (
                "To empower healthcare brands worldwide with high-quality softgel, tablet, capsule, "
                "and syrup formulations manufactured under stringent WHO-GMP and ISO quality systems."
            ),
            "core_values": [
                {"title": "Quality First", "text": "Uncompromising adherence to documented GMP protocols at every production stage."},
                {"title": "Partner Transparency", "text": "Clear communication, protected client formulations, and reliable batch scheduling."},
                {"title": "Continuous Innovation", "text": "Ongoing refinement of encapsulation, coating, and packaging capabilities."},
                {"title": "Global Integrity", "text": "Compliance-driven export documentation supporting partners across 8+ countries."},
            ],
            "milestones": [
                {"year": "2015", "title": "Foundation in Ahmedabad", "detail": "Established Glovus Nutrasoft LLP with dedicated nutraceutical manufacturing operations."},
                {"year": "2018", "title": "Dosage Line Expansion", "detail": "Scaled multi-dosage manufacturing covering Softgels, Tablets, Capsules, and Syrups."},
                {"year": "2021", "title": "Global Export Footprint", "detail": "Expanded international export partnerships across Asia, Africa, and South America."},
                {"year": "2026", "title": "500+ Formulations & 8+ Countries", "detail": "Surpassed 500+ active formulations manufactured across 11+ years of industry experience."},
            ],
            "image_url": "/static/img/about-rnd.jpg",
            "facility_image_url": "/static/img/facility-exterior.jpg",
            "updated_at": now,
        },
        {
            "_id": "quality_content",
            "overview": (
                "Quality management at Glovus Nutrasoft LLP spans every stage of the product "
                "lifecycle—from vendor qualification and raw material quarantine to in-process "
                "manufacturing controls, analytical laboratory release, and export-grade packaging."
            ),
            "qc_image_url": "/static/img/infra-lab-qc.jpg",
            "stages": [
                {
                    "step": "01",
                    "title": "Raw Material Inspection",
                    "description": "Every incoming active ingredient, excipient, gelatin, and packaging component undergoes identity verification, COA review, and quarantine sampling prior to release.",
                    "icon": "bi-box-seam",
                },
                {
                    "step": "02",
                    "title": "Manufacturing Quality Checks",
                    "description": "In-process quality control (IPQC) monitors weight variation, shell thickness, disintegration, friability, pH, viscosity, and cleanroom environmental parameters.",
                    "icon": "bi-sliders",
                },
                {
                    "step": "03",
                    "title": "Analytical Product Testing",
                    "description": "Finished batches are evaluated in our quality control laboratory for uniformity, microbial limits, stability indicators, and specification conformance.",
                    "icon": "bi-clipboard2-pulse",
                },
                {
                    "step": "04",
                    "title": "Packaging & Release Quality",
                    "description": "Leak testing on blister strips, tamper-evident bottle sealing verification, batch coding accuracy, and final QA disposition prior to dispatch.",
                    "icon": "bi-patch-check",
                },
            ],
            "updated_at": now,
        },
        {
            "_id": "global_collaboration",
            "eyebrow": "Global Presence • Exporting to 8+ Countries & Many More",
            "title": "Global Presence",
            "subtitle": (
                "From our WHO-GMP & ISO certified plant in Ahmedabad, India, Glovus Nutrasoft LLP "
                "supplies White Label, Third-Party, Private Label, and Custom Formulations to "
                "international healthcare partners worldwide."
            ),
            "markets": [
                {
                    "slug": "philippines",
                    "name": "Philippines",
                    "eyebrow": "Southeast Asia Export Partner • Philippines",
                    "title": "Supplying Softgel & Nutraceutical Brands in the Philippines",
                    "description": "Export-ready White Label, Private Label, and Third-Party manufacturing across Softgel Capsules, Tablets, Hard Gelatin Capsules, and Oral Syrups.",
                },
                {
                    "slug": "kazakhstan",
                    "name": "Kazakhstan",
                    "eyebrow": "Central Asia Export Partner • Kazakhstan",
                    "title": "Contract & Private Label Supply for Kazakhstan",
                    "description": "Dedicated WHO-GMP & ISO aligned production with export packaging, stability support, and batch COA documentation for Central Asian distributors.",
                },
                {
                    "slug": "uganda",
                    "name": "Uganda",
                    "eyebrow": "East Africa Export Partner • Uganda",
                    "title": "Pharmaceutical & Nutraceutical Exports to Uganda",
                    "description": "Reliable contract manufacturing and white-label supply supporting East African healthcare brands and pharmaceutical importers.",
                },
                {
                    "slug": "nepal",
                    "name": "Nepal",
                    "eyebrow": "South Asia Export Partner • Nepal",
                    "title": "Third-Party & White Label Manufacturing for Nepal",
                    "description": "Full-portfolio manufacturing of Softgels, Tablets, Hard Capsules, and Syrups tailored to Nepalese partner specifications.",
                },
                {
                    "slug": "vietnam",
                    "name": "Vietnam",
                    "eyebrow": "Southeast Asia Export Partner • Vietnam",
                    "title": "Export Manufacturing Partnerships in Vietnam",
                    "description": "Custom formulations, private-label packaging, and scalable production backed by 11+ years of nutraceutical expertise.",
                },
                {
                    "slug": "brazil",
                    "name": "Brazil",
                    "eyebrow": "South America Export Partner • Brazil",
                    "title": "International Formulation Supply for Brazil",
                    "description": "Partnering with South American wellness and nutraceutical brands across 500+ validated softgel and solid-dosage formulations.",
                },
                {
                    "slug": "sri-lanka",
                    "name": "Sri Lanka",
                    "eyebrow": "South Asia Export Partner • Sri Lanka",
                    "title": "Trusted Manufacturing Partner for Sri Lanka",
                    "description": "Turnkey White Label and Third-Party supply across Softgel, Tablet, Capsule, and Syrup dosage sections.",
                },
            ],
            "updated_at": now,
        },
        {
            "_id": "theme_settings",
            "primary_color": "#062653",
            "secondary_color": "#D9A441",
            "light_bg_color": "#F7F8FA",
            "dark_text_color": "#17243A",
            "heading_font": "Montserrat",
            "body_font": "Inter",
            "show_whatsapp_float": True,
            "show_top_utility_bar": True,
            "updated_at": now,
        },
        {
            "_id": "legal_content",
            "privacy_title": "Privacy Policy",
            "privacy_subtitle": "Glovus Nutrasoft LLP data handling & enquiry confidentiality.",
            "privacy_sections": [
                {
                    "heading": "1. Information We Collect",
                    "body": "When you submit a business enquiry or quote request on the Glovus Nutrasoft LLP website, we collect your name, company name, business email, phone number, country, and formulation requirements solely to evaluate and respond to your manufacturing request.",
                },
                {
                    "heading": "2. Formulation & NDA Confidentiality",
                    "body": "Client-supplied compositions, specifications, and brand artwork shared during third-party, contract, or private-label discussions are treated as strictly confidential.",
                },
                {
                    "heading": "3. Contact",
                    "body": "For privacy questions, email us at info.glovusnutrasoft@gmail.com.",
                },
            ],
            "terms_title": "Terms & Conditions",
            "terms_subtitle": "Terms governing use of the Glovus Nutrasoft LLP corporate portal.",
            "terms_sections": [
                {
                    "heading": "1. B2B Manufacturing Scope",
                    "body": "Information on this website describes contract, white-label, and third-party manufacturing capabilities offered by Glovus Nutrasoft LLP to authorized pharmaceutical and nutraceutical businesses.",
                },
                {
                    "heading": "2. Regulatory & Product Approvals",
                    "body": "All commercial formulations are manufactured strictly against mutually approved specification sheets and applicable regional regulatory approvals.",
                },
                {
                    "heading": "3. Intellectual Property",
                    "body": "All trademarks, logos, and website content belong to Glovus Nutrasoft LLP.",
                },
            ],
            "updated_at": now,
        },
        {
            "_id": "product_finder_config",
            "brand_title": "Glovus Nutrasoft LLP",
            "step1_eyebrow": "STEP 1 OF 3",
            "step1_title": "What manufacturing partnership fits your brand?",
            "step1_subtitle": "Select your preferred manufacturing model",
            "step2_eyebrow": "STEP 2 OF 3",
            "step2_title": "Which dosage forms do you wish to manufacture?",
            "step2_subtitle": "Select one or more product categories",
            "step3_eyebrow": "STEP 3 OF 3",
            "step3_title": "Choose packaging & target market",
            "step3_subtitle": "Select packaging formats and distribution region",
            "results_title": "Your Matched Manufacturing Formulations",
            "results_subtitle": "Explore formulations matching your criteria or send this brief directly to our team.",
            "updated_at": now,
        },
    ]

    for doc in site_docs:
        site_content_col().update_one({"_id": doc["_id"]}, {"$setOnInsert": doc}, upsert=True)
    summary["site_content"] = site_content_col().count_documents({})

    # 2. Categories (6 required categories)
    categories_seed = [
        {
            "name": "Softgel Capsules",
            "slug": "softgel-capsules",
            "description": "Precision rotary-die soft gelatin capsules engineered for optimal seal integrity, uniform fill weight, and clean visual presentation.",
            "image_url": "/static/img/cat-softgel.jpg",
            "image_public_id": "",
            "display_order": 1,
            "is_active": True,
            "created_at": now,
        },
        {
            "name": "Tablets",
            "slug": "tablets",
            "description": "Uncoated, film-coated, enteric-coated, and chewable tablet manufacturing with consistent compression and blister/bottle packaging.",
            "image_url": "/static/img/cat-tablets.jpg",
            "image_public_id": "",
            "display_order": 2,
            "is_active": True,
            "created_at": now,
        },
        {
            "name": "Hard Gelatin Capsules",
            "slug": "hard-gelatin-capsules",
            "description": "Two-piece hard gelatin and HPMC capsule filling across powder, granule, and pellet formats in customizable shell colours.",
            "image_url": "/static/img/cat-capsules.jpg",
            "image_public_id": "",
            "display_order": 3,
            "is_active": True,
            "created_at": now,
        },
        {
            "name": "Syrups",
            "slug": "syrups",
            "description": "Palatable oral liquid syrups and suspensions filled in amber glass or PET bottles with tamper-evident closures and measuring caps.",
            "image_url": "/static/img/cat-syrups.jpg",
            "image_public_id": "",
            "display_order": 4,
            "is_active": True,
            "created_at": now,
        },
        {
            "name": "Nutraceutical Products",
            "slug": "nutraceutical-products",
            "description": "Comprehensive white-label and private-label nutraceutical formulations tailored to client specifications and export markets.",
            "image_url": "/static/img/cat-nutraceutical.jpg",
            "image_public_id": "",
            "display_order": 5,
            "is_active": True,
            "created_at": now,
        },
        {
            "name": "Other Pharmaceutical Products",
            "slug": "other-pharmaceutical-products",
            "description": "Specialized pharmaceutical dosage presentations, sachets, and custom contract manufacturing solutions built to approved dossiers.",
            "image_url": "/static/img/cat-pharma.jpg",
            "image_public_id": "",
            "display_order": 6,
            "is_active": True,
            "created_at": now,
        },
    ]

    for cat in categories_seed:
        categories_col().update_one({"slug": cat["slug"]}, {"$setOnInsert": cat}, upsert=True)
    summary["categories"] = categories_col().count_documents({})

    # 3. Manufacturing Services (6 dedicated services)
    services_seed = [
        {
            "title": "White Label Manufacturing",
            "slug": "white-label-manufacturing",
            "short_description": "Market-ready formulations manufactured under your brand name with rapid turnaround and turnkey packaging.",
            "full_description": (
                "Launch quickly with Glovus Nutrasoft LLP's White Label Manufacturing program. "
                "Select from our 500+ established, quality-tested formulations across softgels, "
                "tablets, hard capsules, and syrups, customized with your brand artwork and packaging."
            ),
            "icon": "bi-box2-heart",
            "highlights": [
                "Access to 500+ validated dosage formulations",
                "Custom brand labelling, cartons & blister artwork",
                "Predictable lead times for domestic & export launch",
            ],
            "image_url": "/static/img/svc-whitelabel.jpg",
            "display_order": 1,
            "show_on_home": True,
            "is_active": True,
        },
        {
            "title": "Third-Party Manufacturing",
            "slug": "third-party-manufacturing",
            "short_description": "Reliable, scalable third-party production backed by WHO-GMP and ISO aligned quality systems.",
            "full_description": (
                "Outsource your commercial manufacturing to our Ahmedabad facility with confidence. "
                "We handle raw material sourcing, production, in-process quality checks, analytical "
                "testing, and final dispatch under strict confidentiality agreements."
            ),
            "icon": "bi-building-gear",
            "highlights": [
                "End-to-end procurement, production & QA release",
                "Flexible batch sizes for growing and established brands",
                "Full batch documentation & Certificate of Analysis",
            ],
            "image_url": "/static/img/svc-contract.jpg",
            "display_order": 2,
            "show_on_home": True,
            "is_active": True,
        },
        {
            "title": "Private Label Solutions",
            "slug": "private-label-solutions",
            "short_description": "Bespoke product identity, bottle/blister selection, and export-compliant packaging tailored for your market.",
            "full_description": (
                "Build a distinctive healthcare or nutraceutical brand with tailored private label "
                "solutions. From capsule shell colour and bottle style to multi-language export "
                "cartons, our team aligns every detail with your market positioning."
            ),
            "icon": "bi-award",
            "highlights": [
                "Custom shell colours, bottle finishes & blister formats",
                "Export-ready labelling support for 8+ countries",
                "Dedicated brand coordination from brief to delivery",
            ],
            "image_url": "/static/img/cat-nutraceutical.jpg",
            "display_order": 3,
            "show_on_home": True,
            "is_active": True,
        },
        {
            "title": "Custom Formulations",
            "slug": "custom-formulations",
            "short_description": "Client-specific formulation development engineered by experienced R&D and analytical teams.",
            "full_description": (
                "Collaborate with our formulation specialists to manufacture proprietary blends "
                "to your exact specification sheet. We evaluate excipient compatibility, capsule "
                "size optimization, stability parameters, and manufacturability at commercial scale."
            ),
            "icon": "bi-eyedropper",
            "highlights": [
                "Protected client formulation IP & NDA governance",
                "Pilot trials, excipient compatibility & stability checks",
                "Seamless tech transfer to commercial rotary lines",
            ],
            "image_url": "/static/img/about-rnd.jpg",
            "display_order": 4,
            "show_on_home": True,
            "is_active": True,
        },
        {
            "title": "Contract Manufacturing",
            "slug": "contract-manufacturing",
            "short_description": "Long-term dedicated capacity agreements for international pharmaceutical and nutraceutical marketers.",
            "full_description": (
                "Establish predictable supply chains through structured contract manufacturing "
                "agreements. We support recurring export schedules, safety-stock planning, and "
                "dossier-aligned production runs."
            ),
            "icon": "bi-file-earmark-check",
            "highlights": [
                "Scheduled production capacity & supply continuity",
                "Dossier-aligned quality control & audit readiness",
                "Dedicated logistics coordination for sea & air freight",
            ],
            "image_url": "/static/img/infra-packaging.jpg",
            "display_order": 5,
            "show_on_home": False,
            "is_active": True,
        },
        {
            "title": "Product Development",
            "slug": "product-development",
            "short_description": "From concept feasibility and lab-scale prototyping to stability evaluation and commercial launch.",
            "full_description": (
                "Bring new dosage concepts to life with structured product development support. "
                "Our R&D and QC teams collaborate on palatability optimization for syrups, shell "
                "plasticizer balance for softgels, and coating aesthetics for tablets."
            ),
            "icon": "bi-lightbulb",
            "highlights": [
                "Lab-scale feasibility & organoleptic refinement",
                "Accelerated & real-time stability study support",
                "Packaging compatibility & shelf-life validation",
            ],
            "image_url": "/static/img/infra-lab-qc.jpg",
            "display_order": 6,
            "show_on_home": False,
            "is_active": True,
        },
    ]

    for svc in services_seed:
        services_col().update_one({"slug": svc["slug"]}, {"$setOnInsert": svc}, upsert=True)
    summary["services"] = services_col().count_documents({})

    # 4. Products Catalog (Dosage-Form Capabilities — zero invented medical claims or dosages)
    cat_map = {c["slug"]: c for c in categories_col().find({})}
    products_seed = [
        {
            "name": "Custom Softgel Capsule Formulation (Rotary Die Series)",
            "slug": "custom-softgel-capsule-rotary-die-series",
            "category_id": str(cat_map["softgel-capsules"]["_id"]),
            "category_slug": "softgel-capsules",
            "category_name": "Softgel Capsules",
            "composition": "Manufactured strictly per client-approved specification & active ingredient sheet (managed via Admin Dashboard).",
            "description": (
                "Precision rotary-die soft gelatin capsules engineered for oil-based, suspension, "
                "and paste fills. Available in oval, oblong, and round geometries with customizable "
                "natural or opaque shell finishes."
            ),
            "packaging_info": "Alu-PVC / Alu-Alu Blister Packs (10s / 15s) or HDPE Bottles (30s / 60s / 90s)",
            "specifications": {
                "Dosage Form": "Soft Gelatin Capsule",
                "Shell Options": "Bovine / Vegetarian Softgel (Custom Colour)",
                "Manufacturing Standard": "WHO-GMP & ISO Aligned Cleanroom",
                "Service Availability": "White Label, Private Label & Third-Party",
            },
            "image_url": "/static/img/cat-softgel.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
        {
            "name": "Film-Coated & Uncoated Tablet Manufacturing Series",
            "slug": "film-coated-uncoated-tablet-series",
            "category_id": str(cat_map["tablets"]["_id"]),
            "category_slug": "tablets",
            "category_name": "Tablets",
            "composition": "Manufactured strictly per client-approved formulation dossier & excipient profile.",
            "description": (
                "High-speed rotary compression tablet line supporting plain, film-coated, "
                "enteric-coated, bilayer, and chewable tablet formats with uniform hardness and dissolution."
            ),
            "packaging_info": "Alu-Alu, Alu-PVC Blisters, Strip Packs, or Tamper-Evident HDPE Jars",
            "specifications": {
                "Dosage Form": "Compressed / Film-Coated Tablet",
                "Shapes Available": "Round, Oval, Caplet (Custom Debossing)",
                "Manufacturing Standard": "WHO-GMP & ISO Aligned Facility",
                "Service Availability": "Contract & Third-Party Manufacturing",
            },
            "image_url": "/static/img/cat-tablets.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
        {
            "name": "Two-Piece Hard Gelatin & HPMC Capsule Series",
            "slug": "two-piece-hard-gelatin-hpmc-capsule-series",
            "category_id": str(cat_map["hard-gelatin-capsules"]["_id"]),
            "category_slug": "hard-gelatin-capsules",
            "category_name": "Hard Gelatin Capsules",
            "composition": "Manufactured strictly per client-approved powder, granule, or pellet formulation.",
            "description": (
                "Precision automated capsule filling across sizes 00, 0, 1, and 2 in hard gelatin "
                "or vegetarian HPMC shells, with optional band-sealing and custom two-tone colour matching."
            ),
            "packaging_info": "Blister Strips (10x10 Cartons) or HDPE / Amber Glass Bottles",
            "specifications": {
                "Dosage Form": "Two-Piece Hard Capsule",
                "Capsule Sizes": "Size 00, 0, 1, 2",
                "Shell Material": "Pharmaceutical Grade Gelatin / Vegetarian HPMC",
                "Service Availability": "White Label & Custom Formulation",
            },
            "image_url": "/static/img/cat-capsules.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
        {
            "name": "Oral Liquid Syrup & Suspension Manufacturing Series",
            "slug": "oral-liquid-syrup-suspension-series",
            "category_id": str(cat_map["syrups"]["_id"]),
            "category_slug": "syrups",
            "category_name": "Syrups",
            "composition": "Manufactured strictly per client-approved liquid formulation & flavour profile.",
            "description": (
                "Dedicated liquid oral section producing clear syrups, homogeneous suspensions, "
                "and drops with automated filling, ROPP/screw capping, and induction sealing."
            ),
            "packaging_info": "60 ml, 100 ml, 200 ml & 450 ml Amber Glass / PET Bottles with Measuring Cup",
            "specifications": {
                "Dosage Form": "Oral Liquid Syrup / Suspension",
                "Container Options": "Amber Glass & Food/Pharma Grade PET",
                "Quality Checks": "pH, Specific Gravity, Viscosity & Microbial Limit",
                "Service Availability": "Private Label & Third-Party Manufacturing",
            },
            "image_url": "/static/img/cat-syrups.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
        {
            "name": "Turnkey White-Label Nutraceutical Line",
            "slug": "turnkey-white-label-nutraceutical-line",
            "category_id": str(cat_map["nutraceutical-products"]["_id"]),
            "category_slug": "nutraceutical-products",
            "category_name": "Nutraceutical Products",
            "composition": "Configurable across 500+ company-validated nutraceutical formulations (details supplied upon enquiry).",
            "description": (
                "Export-ready nutraceutical product formats spanning softgels, capsules, tablets, "
                "and liquid supplements crafted for domestic wellness brands and international distributors."
            ),
            "packaging_info": "Retail Cartons, Blisters, HDPE Bottles & Foil-Sealed Jars",
            "specifications": {
                "Portfolio Depth": "500+ Formulations Manufactured",
                "Export Readiness": "Multi-Country Labelling & Export Packing",
                "Manufacturing Standard": "WHO-GMP & ISO Certified Operations",
                "Service Availability": "White Label & Private Label Solutions",
            },
            "image_url": "/static/img/cat-nutraceutical.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
        {
            "name": "Specialized Pharmaceutical Contract Formulations",
            "slug": "specialized-pharmaceutical-contract-formulations",
            "category_id": str(cat_map["other-pharmaceutical-products"]["_id"]),
            "category_slug": "other-pharmaceutical-products",
            "category_name": "Other Pharmaceutical Products",
            "composition": "Produced exclusively against client-approved regulatory formulation specifications.",
            "description": (
                "Flexible contract manufacturing for specialized solid, liquid, and sachet "
                "presentations requiring controlled humidity zones and validated packaging lines."
            ),
            "packaging_info": "Laminated Aluminum Sachets, Blister Packs & Bulk Export Drums",
            "specifications": {
                "Dosage Scope": "Sachets, Granules & Specialty Oral Formats",
                "Quality Documentation": "COA, Stability & Batch Manufacturing Records",
                "Export Footprint": "Serving 8+ Countries Globally",
                "Service Availability": "Contract & Custom Manufacturing",
            },
            "image_url": "/static/img/cat-pharma.jpg",
            "image_public_id": "",
            "is_published": True,
            "featured": True,
            "created_at": now,
            "updated_at": now,
        },
    ]

    for prod in products_seed:
        products_col().update_one({"slug": prod["slug"]}, {"$setOnInsert": prod}, upsert=True)
    summary["products"] = products_col().count_documents({})

    # 5. Certifications (only the 2 verified flyer certifications; certificate document scans remain empty until admin upload)
    certs_seed = [
        {
            "title": "WHO-GMP Certified",
            "authority": "World Health Organization Good Manufacturing Practice",
            "badge_label": "WHO-GMP",
            "badge_image_url": "/static/img/cert-who-gmp.svg",
            "description": (
                "Manufacturing facility operations aligned with WHO Good Manufacturing Practice "
                "guidelines covering cleanroom hygiene, equipment qualification, and batch traceability."
            ),
            "document_url": "",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 1,
            "created_at": now,
        },
        {
            "title": "ISO Certified",
            "authority": "International Organization for Standardization",
            "badge_label": "ISO",
            "badge_image_url": "/static/img/cert-iso.svg",
            "description": (
                "Structured Quality Management System supporting consistent manufacturing processes, "
                "documented SOP adherence, and continuous partner satisfaction."
            ),
            "document_url": "",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 2,
            "created_at": now,
        },
        {
            "title": "HACCP Certified",
            "authority": "MQA Certification Services (UKAF-CB-011)",
            "badge_label": "HACCP",
            "badge_image_url": "/static/img/cert-haccp.svg",
            "description": (
                "Hazard Analysis & Critical Control Points (Cert. No: HACCP/26M05490) for Pharmaceutical "
                "Formulations and Nutraceutical Softgel Capsules, Tablets, Capsules, Oral Liquids & Powders."
            ),
            "document_url": "/static/certs/mqa-haccp-26m05490.pdf",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 3,
            "created_at": now,
        },
        {
            "title": "HALAL Certified",
            "authority": "MQA Certification Services (UKAF-CB-011)",
            "badge_label": "HALAL",
            "badge_image_url": "/static/img/cert-halal.svg",
            "description": (
                "Halal Compliance Certificate (Cert. No: HALAL/26M05492) verifying Islamic Shariah ingredient "
                "compliance across Pharmaceuticals Formulations & Nutraceutical Softgels, Tablets, Capsules & Syrups."
            ),
            "document_url": "/static/certs/mqa-halal-26m05492.pdf",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 4,
            "created_at": now,
        },
        {
            "title": "ISO 22000:2018 Certified",
            "authority": "MQA Certification Services (UKAF-CB-011)",
            "badge_label": "ISO 22000:2018",
            "badge_image_url": "/static/img/cert-iso-22000.svg",
            "description": (
                "Food Safety Management Systems ISO 22000:2018 (Cert. No: FSMS/26M05489) covering Oral Liquids, "
                "External Preparations, Powders, Tablets, Capsules & Nutraceutical Softgel Capsules."
            ),
            "document_url": "/static/certs/mqa-iso22000-26m05489.pdf",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 5,
            "created_at": now,
        },
        {
            "title": "GMP Certified (MQA)",
            "authority": "MQA Certification Services (UKAF-CB-011)",
            "badge_label": "GMP",
            "badge_image_url": "/static/img/cert-gmp.svg",
            "description": (
                "Good Manufacturing Practices Certificate (Cert. No: GMP/26M05491) for Pharmaceutical Formulations "
                "& Nutraceutical Tablets, Capsules, Oral Liquids, Powders & Softgel Capsules."
            ),
            "document_url": "/static/certs/mqa-gmp-26m05491.pdf",
            "document_public_id": "",
            "is_verified": True,
            "display_order": 6,
            "created_at": now,
        },
    ]
    for cert in certs_seed:
        certifications_col().update_one({"title": cert["title"]}, {"$setOnInsert": cert}, upsert=True)
        # Migrate legacy /media/uploads/certifications/ paths to static/certs/ for cloud deploys
        if cert["document_url"]:
            legacy_url = cert["document_url"].replace("/static/certs/", "/media/uploads/certifications/")
            certifications_col().update_one(
                {"title": cert["title"], "document_url": legacy_url},
                {"$set": {"document_url": cert["document_url"], "document_public_id": ""}},
            )
    summary["certifications"] = certifications_col().count_documents({})

    # 6. Infrastructure & Manufacturing Gallery
    gallery_seed = [
        {
            "title": "Corporate Manufacturing Facility",
            "section": "Facility",
            "caption": "Glovus Nutrasoft LLP manufacturing campus located at Chacharvadi Vasna, Ahmedabad, Gujarat.",
            "image_url": "/static/img/facility-exterior.jpg",
            "image_public_id": "",
            "display_order": 1,
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Rotary Encapsulation & Compression Line",
            "section": "Machinery",
            "caption": "High-precision stainless steel rotary softgel encapsulation and tablet compression cleanroom line.",
            "image_url": "/static/img/infra-machinery.jpg",
            "image_public_id": "",
            "display_order": 2,
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Research & Formulation Laboratory",
            "section": "Laboratory",
            "caption": "Dedicated R&D laboratory supporting custom formulation development and stability evaluation.",
            "image_url": "/static/img/about-rnd.jpg",
            "image_public_id": "",
            "display_order": 3,
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Analytical Quality Control Testing",
            "section": "Quality Testing",
            "caption": "Modern QC laboratory equipped for chromatography, dissolution, and physical parameter verification.",
            "image_url": "/static/img/infra-lab-qc.jpg",
            "image_public_id": "",
            "display_order": 4,
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Automated Packaging & Climate Storage",
            "section": "Packaging",
            "caption": "Cleanroom blister packing, bottle labelling, and organized temperature-controlled storage bay.",
            "image_url": "/static/img/infra-packaging.jpg",
            "image_public_id": "",
            "display_order": 5,
            "is_active": True,
            "created_at": now,
        },
        {
            "title": "Export-Ready Nutraceutical Presentation",
            "section": "Packaging",
            "caption": "White label and private label softgel cartons and blister packs prepared for international markets.",
            "image_url": "/static/img/svc-whitelabel.jpg",
            "image_public_id": "",
            "display_order": 6,
            "is_active": True,
            "created_at": now,
        },
    ]
    for item in gallery_seed:
        gallery_col().update_one({"title": item["title"]}, {"$setOnInsert": item}, upsert=True)
    summary["gallery"] = gallery_col().count_documents({})

    # 7. Default Admin User
    admin_username = os.getenv("ADMIN_USERNAME", "admin")
    admin_email = os.getenv("ADMIN_EMAIL", "info.glovusnutrasoft@gmail.com").lower()
    admin_password = os.getenv("ADMIN_PASSWORD", "GlovusAdmin@2026")
    users_col().update_one(
        {"username": admin_username},
        {
            "$setOnInsert": {
                "username": admin_username,
                "email": admin_email,
                "full_name": "Glovus Administrator",
                "password_hash": hash_password(admin_password),
                "role": "superadmin",
                "is_active": True,
                "last_login": None,
                "created_at": now,
            }
        },
        upsert=True,
    )
    summary["users"] = users_col().count_documents({})

    # Repair orphaned ephemeral /media/uploads/... URLs that no longer exist on disk or in MongoDB
    about_doc = site_content_col().find_one({"_id": "about_content"}) or {}
    about_updates = {}
    fac_url = about_doc.get("facility_image_url", "")
    if fac_url.startswith("/media/") and not media_exists(fac_url):
        about_updates["facility_image_url"] = "/static/img/facility-exterior.jpg"
    rnd_url = about_doc.get("image_url", "")
    if rnd_url.startswith("/media/") and not media_exists(rnd_url):
        about_updates["image_url"] = "/static/img/about-rnd.jpg"
    if about_updates:
        site_content_col().update_one({"_id": "about_content"}, {"$set": about_updates})

    gallery_defaults = {item["title"]: item["image_url"] for item in gallery_seed}
    for gdoc in gallery_col().find({"image_url": {"$regex": "^/media/"}}):
        if not media_exists(gdoc.get("image_url", "")):
            fallback = gallery_defaults.get(gdoc.get("title", ""), "/static/img/facility-exterior.jpg")
            gallery_col().update_one(
                {"_id": gdoc["_id"]},
                {"$set": {"image_url": fallback, "image_public_id": ""}},
            )

    return summary
