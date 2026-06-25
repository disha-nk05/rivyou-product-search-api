from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Product


class ProductAPITest(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            password="Password123@"
        )

        refresh = RefreshToken.for_user(self.user)

        self.token = str(refresh.access_token)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {self.token}"
        )

        Product.objects.create(
            product_name="Samsung Galaxy S24",
            product_description="Latest flagship smartphone",
            category="Smartphones",
            tags="5g,camera,performance"
        )

    def test_search_product(self):

        response = self.client.get(
            "/api/products/search/?q=smartphone"
        )

        self.assertEqual(response.status_code, 200)

    def test_get_product(self):

        product = Product.objects.first()

        response = self.client.get(
            f"/api/products/{product.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_category_products(self):

        response = self.client.get(
            "/api/products/category/Smartphones/"
        )

        self.assertEqual(response.status_code, 200)