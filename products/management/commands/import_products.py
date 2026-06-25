import csv
import os

from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = "Import products from CSV"

    def handle(self, *args, **kwargs):

        csv_path = os.path.join(
            "data",
            "products_data.csv"
        )

        if not os.path.exists(csv_path):
            self.stdout.write(
                self.style.ERROR("CSV file not found!")
            )
            return

        Product.objects.all().delete()

        with open(csv_path, newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            products = []

            for row in reader:

                products.append(
                    Product(
                        id=int(row["id"]),
                        product_name=row["product_name"],
                        product_description=row["product_description"],
                        category=row["category"],
                        tags=row["tags"],
                    )
                )

            Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully imported {len(products)} products."
            )
        )