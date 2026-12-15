"""
Email (SMTP) and WhatsApp notification utilities for business enquiries.
"""
import logging
from urllib.parse import quote

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def build_whatsapp_url(message: str = "", phone_number: str = "") -> str:
    """Build an official wa.me click-to-chat URL with prefilled message."""
    raw = phone_number or str(settings.WHATSAPP_NUMBER)
    digits = "".join(ch for ch in raw if ch.isdigit())
    base = f"https://wa.me/{digits}"
    if message:
        return f"{base}?text={quote(message)}"
    return base


def build_enquiry_whatsapp_message(enquiry: dict) -> str:
    """Format a structured WhatsApp enquiry message from a submitted enquiry."""
    lines = [
        "Hello Glovus Nutrasoft LLP Team,",
        "I would like to discuss a manufacturing / product enquiry:",
        f"Name: {enquiry.get('full_name', '')}",
    ]
    if enquiry.get("company_name"):
        lines.append(f"Company: {enquiry['company_name']}")
    if enquiry.get("country"):
        lines.append(f"Country: {enquiry['country']}")
    if enquiry.get("product_interested"):
        lines.append(f"Product: {enquiry['product_interested']}")
    if enquiry.get("service_required"):
        lines.append(f"Service: {enquiry['service_required']}")
    if enquiry.get("message"):
        lines.append(f"Message: {enquiry['message']}")
    return "\n".join(lines)


def send_enquiry_notifications(enquiry: dict) -> bool:
    """
    Send SMTP notification to the company and confirmation to the enquirer.

    Returns True if company notification succeeded, False otherwise (without raising).
    """
    company_subject = (
        f"[New Manufacturing Enquiry] {enquiry.get('full_name', 'Client')} - "
        f"{enquiry.get('service_required') or enquiry.get('product_interested') or 'General'}"
    )
    company_body = (
        "New Business Enquiry Received via Glovus Nutrasoft LLP Website\n"
        "---------------------------------------------------------------\n"
        f"Full Name: {enquiry.get('full_name', '')}\n"
        f"Company Name: {enquiry.get('company_name', '')}\n"
        f"Email: {enquiry.get('email', '')}\n"
        f"Phone: {enquiry.get('phone', '')}\n"
        f"Country: {enquiry.get('country', '')}\n"
        f"Product Interested In: {enquiry.get('product_interested', 'N/A')}\n"
        f"Manufacturing Service: {enquiry.get('service_required', 'N/A')}\n\n"
        f"Message:\n{enquiry.get('message', '')}\n"
    )

    sent_ok = False
    try:
        send_mail(
            subject=company_subject,
            message=company_body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.COMPANY_ENQUIRY_EMAIL],
            fail_silently=False,
        )
        sent_ok = True
    except Exception as exc:
        logger.warning("Failed sending company enquiry email: %s", exc)

    # Send polite acknowledgement to client
    client_email = enquiry.get("email")
    if client_email:
        try:
            send_mail(
                subject="Thank you for contacting Glovus Nutrasoft LLP",
                message=(
                    f"Dear {enquiry.get('full_name', 'Partner')},\n\n"
                    "Thank you for reaching out to Glovus Nutrasoft LLP.\n"
                    "We have received your manufacturing enquiry and our international business "
                    "team will review your requirements and respond shortly.\n\n"
                    "Best regards,\n"
                    "Glovus Nutrasoft LLP\n"
                    "11, Paradise I Park, Chacharvadi Vasna, Ahmedabad (Guj.) 382213, India\n"
                    "Email: info.glovusnutrasoft@gmail.com | Phone: +91 9016209471\n"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[client_email],
                fail_silently=True,
            )
        except Exception as exc:
            logger.warning("Failed sending client acknowledgement email: %s", exc)

    return sent_ok
