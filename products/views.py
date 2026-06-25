import time

from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer
from .services import ProductService


@api_view(["GET"])
def search_products(request):

    query = request.GET.get("q")
    category_filter = request.GET.get("category_filter")
    limit = int(request.GET.get("limit", 20))

    if not query:
        return Response(
            {
                "success": False,
                "message": "Query parameter 'q' is required.",
                "data": None,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    start_time = time.time()

    results = ProductService.search(query, category_filter)

    execution_time = round(time.time() - start_time, 4)

    serialized_results = []

    for item in results[:limit]:

        serializer = ProductSerializer(item["product"])

        data = serializer.data

        data["relevance_score"] = item["score"]
        data["rank_reason"] = item["reason"]

        serialized_results.append(data)

    return Response(
        {
            "success": True,
            "message": "Products retrieved successfully.",
            "query": query,
            "total_results": len(results),
            "execution_time": f"{execution_time} sec",
            "results": serialized_results,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def get_product(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    serializer = ProductSerializer(product)

    return Response(
        {
            "success": True,
            "message": "Product retrieved successfully.",
            "data": serializer.data,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def products_by_category(request, category):

    products = Product.objects.filter(category__iexact=category)

    serializer = ProductSerializer(products, many=True)

    return Response(
        {
            "success": True,
            "message": "Products retrieved successfully.",
            "category": category,
            "total_products": products.count(),
            "results": serializer.data,
        },
        status=status.HTTP_200_OK,
    )