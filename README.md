
# LibraryHub – Library Book Catalog

LibraryHub is a REST API-based library book catalog application developed using Django and Django REST Framework. It allows users to browse books while authorized administrators can manage the book catalog through CRUD operations.

## Features

- User registration and login
- JWT authentication with access and refresh tokens
- Role-based access control
- Create, retrieve, update and delete books
- Public access to book listings
- Admin-only book management
- Book availability tracking
- Django admin panel
- SQLite database integration
- Password hashing and data validation

## Technologies Used

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- Postman
- Git and GitHub

## Project Structure

```text
LibraryBookCatalog/
├── books/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── permissions.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── library_book/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Yamuna052005/LibraryBookCatalog.git
cd LibraryBookCatalog
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

For Windows:

```bash
env\Scripts\activate
```

For Linux or macOS:

```bash
source env/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Base URL:

http://127.0.0.1:8000/

Admin panel:

http://127.0.0.1:8000/admin/

## API Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | /api/register/ | Register a user | Public |
| POST | /api/login/ | Obtain JWT tokens | Public |
| POST | /api/token/refresh/ | Refresh access token | Valid refresh token |
| GET | /api/books/ | Retrieve all books | Public |
| GET | /api/books/{id}/ | Retrieve a specific book | Public |
| POST | /api/books/ | Create a book | Admin |
| PUT | /api/books/{id}/ | Update a book | Admin |
| PATCH | /api/books/{id}/ | Partially update a book | Admin |
| DELETE | /api/books/{id}/ | Delete a book | Admin |

## Authentication

The application uses JSON Web Token (JWT) authentication.

### Register a User

POST `/api/register/`

```json
{
    "username": "reader",
    "email": "reader@example.com",
    "password": "ExamplePassword@123"
}
```

### Login

POST `/api/login/`

```json
{
    "username": "admin",
    "password": "your_password"
}
```

Expected response:

```json
{
    "refresh": "your_refresh_token",
    "access": "your_access_token"
}
```

Include the access token in the Authorization header for protected requests.

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

## CRUD Operations

### Create a Book

POST `/api/books/`

```json
{
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Fiction",
    "copies": 4
}
```

Expected response: `201 Created`

```json
{
    "id": 1,
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Fiction",
    "copies": 4,
    "created_at": "2026-12-29T16:52:27.095052Z"
}
```

### Retrieve Books

GET `/api/books/`

Expected response: `200 OK`

### Update a Book

PUT `/api/books/1/`

```json
{
    "title": "The Alchemist",
    "author": "Paulo Coelho",
    "genre": "Fiction",
    "copies": 10
}
```

Expected response: `200 OK`

### Partially Update a Book

PATCH `/api/books/1/`

```json
{
    "copies": 15
}
```

Expected response: `200 OK`

### Delete a Book

DELETE `/api/books/1/`

Expected response: `204 No Content`

## Database Model

| Field | Type | Description |
|-------|------|-------------|
| id | Primary Key | Unique book identifier |
| title | CharField | Title of the book |
| author | CharField | Author name |
| genre | CharField | Book category |
| copies | PositiveIntegerField | Number of available copies |
| created_at | DateTimeField | Record creation timestamp |

## Role-Based Permissions

| Operation | Guest | Registered User | Admin |
|-----------|-------|-----------------|-------|
| View Books | Yes | Yes | Yes |
| Create Books | No | No | Yes |
| Update Books | No | No | Yes |
| Delete Books | No | No | Yes |

Custom permissions are implemented using Django REST Framework's BasePermission class.

## API Testing

The REST API can be tested using Postman.

For protected POST, PUT, PATCH and DELETE requests, provide a valid admin access token. For JSON request bodies, set Content-Type to application/json.

## Learning Outcomes

Through this project, I gained hands-on experience in:

- Django project and application architecture
- Django ORM and database migrations
- REST API development
- Class-based generic views
- Model serializers and validation
- JWT authentication
- Role-based authorization
- API testing using Postman
- Version control using Git and GitHub

## Future Enhancements

- Search books by title and author
- Genre-based filtering
- Library dashboard
- Responsive frontend interface
- Book borrowing and return functionality
- Automated API test cases
- Cloud deployment

## Author

**Palepogu Yamuna**

- [GitHub](https://github.com/Yamuna052005)
- [LinkedIn](https://www.linkedin.com/in/palepogu-yamuna-61945430b/)
- [Portfolio](https://palepogu-yamuna-portfolio.vercel.app/)
