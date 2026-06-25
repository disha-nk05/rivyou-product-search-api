from django.urls import path
from . import views

urlpatterns = [
    path("search/", views.search_products, name="search_products"),
    path("category/<str:category>/", views.products_by_category, name="products_by_category"),
    path("<int:product_id>/", views.get_product, name="get_product"),
]