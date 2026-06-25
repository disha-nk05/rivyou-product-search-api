from rest_framework.test import APITestCase


class AuthenticationTests(APITestCase):

    def test_register(self):

        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "john",
                "email": "john@test.com",
                "password": "Password123@"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 201)

    def test_login(self):

        self.client.post(
            "/api/auth/register/",
            {
                "username": "john",
                "email": "john@test.com",
                "password": "Password123@"
            },
            format="json"
        )

        response = self.client.post(
            "/api/auth/login/",
            {
                "username": "john",
                "password": "Password123@"
            },
            format="json"
        )

        self.assertEqual(response.status_code, 200)