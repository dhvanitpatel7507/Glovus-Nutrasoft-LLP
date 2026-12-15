"""DRF Serializers for public and admin API endpoints."""
import re

from rest_framework import serializers


class EnquiryCreateSerializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=120, trim_whitespace=True)
    company_name = serializers.CharField(max_length=150, trim_whitespace=True)
    email = serializers.EmailField(max_length=150)
    phone = serializers.CharField(max_length=40, trim_whitespace=True)
    country = serializers.CharField(max_length=80, trim_whitespace=True)
    product_interested = serializers.CharField(
        max_length=200, required=False, allow_blank=True, default=""
    )
    service_required = serializers.CharField(
        max_length=120, required=False, allow_blank=True, default=""
    )
    message = serializers.CharField(max_length=3000, trim_whitespace=True)
    source = serializers.CharField(
        max_length=40, required=False, allow_blank=True, default="contact_form"
    )

    def validate_phone(self, value):
        raw = (value or "").strip()
        if any(ch.isalpha() for ch in raw):
            raise serializers.ValidationError("Please enter a valid 10-digit phone number.")
        match = re.match(r"^\+(\d{1,4})\s+(.+)$", raw)
        if match:
            dial_code = match.group(1)
            sub_digits = "".join(ch for ch in match.group(2) if ch.isdigit())
            if len(sub_digits) != 10:
                raise serializers.ValidationError("Please enter a valid 10-digit phone number.")
            return f"+{dial_code} {sub_digits}"
        digits = "".join(ch for ch in raw if ch.isdigit())
        if len(digits) != 10:
            raise serializers.ValidationError("Please enter a valid 10-digit phone number.")
        return digits


class EnquiryStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=["New", "Pending", "Completed", "In Review", "Quoted", "Closed"]
    )
    admin_notes = serializers.CharField(
        max_length=2000, required=False, allow_blank=True, default=""
    )


class CategorySerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120, trim_whitespace=True)
    description = serializers.CharField(
        max_length=1000, required=False, allow_blank=True, default=""
    )
    image_url = serializers.CharField(
        max_length=500, required=False, allow_blank=True, default=""
    )
    image_public_id = serializers.CharField(
        max_length=255, required=False, allow_blank=True, default=""
    )
    display_order = serializers.IntegerField(required=False, default=10, min_value=0)
    is_active = serializers.BooleanField(required=False, default=True)


class ProductSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=200, trim_whitespace=True)
    category_id = serializers.CharField(max_length=64)
    composition = serializers.CharField(
        max_length=1000, required=False, allow_blank=True, default=""
    )
    description = serializers.CharField(max_length=4000, trim_whitespace=True)
    packaging_info = serializers.CharField(
        max_length=500, required=False, allow_blank=True, default=""
    )
    specifications = serializers.DictField(
        child=serializers.CharField(max_length=500, allow_blank=True),
        required=False,
        default=dict,
    )
    image_url = serializers.CharField(
        max_length=500, required=False, allow_blank=True, default=""
    )
    image_public_id = serializers.CharField(
        max_length=255, required=False, allow_blank=True, default=""
    )
    image_meta = serializers.DictField(required=False, default=dict)
    is_published = serializers.BooleanField(required=False, default=True)
    featured = serializers.BooleanField(required=False, default=False)


class AdminProfileSerializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=120, trim_whitespace=True)
    username = serializers.CharField(max_length=60, trim_whitespace=True)
    email = serializers.EmailField(max_length=150)

    def validate_username(self, value):
        cleaned = (value or "").strip()
        if not re.match(r"^[A-Za-z0-9_.-]{3,60}$", cleaned):
            raise serializers.ValidationError(
                "Username must be 3-60 characters (letters, numbers, ., _, or -)."
            )
        return cleaned


class AdminUserManageSerializer(AdminProfileSerializer):
    role = serializers.ChoiceField(choices=["superadmin", "admin", "editor"], default="admin")
    is_active = serializers.BooleanField(required=False, default=True)
    password = serializers.CharField(
        max_length=128, required=False, allow_blank=True, default=""
    )
