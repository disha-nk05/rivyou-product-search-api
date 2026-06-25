from django.db.models import Q

from products.models import Product


class ProductSearchService:

    def __init__(self, query, category_filter=None):
        self.query = query.lower().strip()
        self.category_filter = category_filter

    def calculate_score(self, tier, tag_matches=0, exact=False):

        if tier == 1:
            return min(1.0, 0.90 + (tag_matches * 0.02))

        elif tier == 2:
            if exact:
                return 0.75 + (tag_matches * 0.01)
            return 0.65 + (tag_matches * 0.01)

        return 0.45

    def search(self):

        category_matches = []
        tag_matches = []
        text_matches = []

        products = Product.objects.filter(
            Q(category__icontains=self.query)
            | Q(tags__icontains=self.query)
            | Q(product_name__icontains=self.query)
            | Q(product_description__icontains=self.query)
        ).distinct()

        if self.category_filter:
            products = products.filter(
                category__iexact=self.category_filter
            )

        for product in products:

            category = product.category.lower()

            tags = [
                tag.strip().lower()
                for tag in product.tags.split(",")
            ]

            name = product.product_name.lower()
            description = product.product_description.lower()

            matching_tags = sum(
                self.query in tag
                for tag in tags
            )

            exact_tag = self.query in tags

            # Tier 1
            if self.query in category:

                category_matches.append({
                    "product": product,
                    "score": self.calculate_score(
                        1,
                        matching_tags
                    ),
                    "reason": "Category match"
                })

            # Tier 2
            elif matching_tags:

                tag_matches.append({
                    "product": product,
                    "score": self.calculate_score(
                        2,
                        matching_tags,
                        exact_tag
                    ),
                    "reason": "Tag match"
                })

            # Tier 3
            elif (
                self.query in name
                or self.query in description
            ):

                text_matches.append({
                    "product": product,
                    "score": self.calculate_score(3),
                    "reason": "Name/Description match"
                })

        category_matches.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        tag_matches.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        text_matches.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return (
            category_matches
            + tag_matches
            + text_matches
        )