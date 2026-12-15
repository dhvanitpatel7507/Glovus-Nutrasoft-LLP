"""Management command to seed MongoDB collections idempotently."""
from django.core.management.base import BaseCommand

from core.seed_data import seed_all


class Command(BaseCommand):
    help = "Seed Glovus Nutrasoft LLP MongoDB collections with verified company data."

    def handle(self, *args, **options):
        summary = seed_all()
        self.stdout.write(self.style.SUCCESS(f"MongoDB seeded successfully: {summary}"))
