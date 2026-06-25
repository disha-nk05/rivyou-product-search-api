# Rivyou Product Search API

A Django REST Framework backend application developed as part of the Rivyou Backend Developer Intern assignment.

The application provides secure JWT authentication and a relevance-ranked product search system using PostgreSQL.

---

## Features

* JWT Authentication (Register, Login, Logout)
* Secure password hashing using Django Authentication
* Product Search API with three-tier relevance ranking
* Category filter support
* Result limiting
* Product details API
* Products by category API
* CSV import using Django Management Command
* Swagger API Documentation
* PostgreSQL Database
* Unit Tests

---

## Tech Stack

* Python
* Django
* Django REST Framework
* PostgreSQL
* SimpleJWT
* drf-spectacular (Swagger/OpenAPI)
* Pandas

---

## Project Structure

```
rivyou-backend/
│
├── authentication/
├── products/
│   ├── management/
│   ├── ranking.py
│   ├── services.py
│   ├── serializers.py
│   ├── views.py
│   ├── tests.py
│
├── config/
├── manage.py
├── requirements.txt
└── README.md
```

---

## Authentication APIs

### Register

POST `/api/auth/register/`

### Login

POST `/api/auth/login/`

### Logout

POST `/api/auth/logout/`

---

## Product APIs

### Search Products

GET `/api/products/search/?q=smartphone&limit=20`

Supports:

* query
* limit
* category_filter

### Get Product

GET `/api/products/<id>/`

### Get Products by Category

GET `/api/products/category/<category>/`

---

## Search Ranking Logic

The search endpoint uses a three-tier ranking system.

### Tier 1

Products whose category matches the search query.

Highest relevance score.

### Tier 2

Products whose tags contain the search query.

Medium relevance score.

### Tier 3

Products whose name or description contains the search query.

Lowest relevance score.

---

## Database

PostgreSQL is used as the primary database.

The product dataset is imported using a custom Django Management Command.

---

## Running the Project

Clone the repository

```
git clone <repository-url>
```

Create virtual environment

```
python -m venv venv
```

Activate virtual environment

Windows

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Apply migrations

```
python manage.py migrate
```

Import product data

```
python manage.py import_products
```

Run the server

```
python manage.py runserver
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/swagger/
```

---

## Testing

Run all tests

```
python manage.py test
```

---

## Future Improvements

* Full-text search using PostgreSQL
* Elasticsearch integration
* Search history
* Redis caching
* Cursor-based pagination

---

## Author

Disha Naik
