from .ranking import ProductSearchService


class ProductService:

    @staticmethod
    def search(query, category_filter=None):
        service = ProductSearchService(
            query=query,
            category_filter=category_filter
        )

        return service.search()