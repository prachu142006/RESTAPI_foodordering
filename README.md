# REST API Food Ordering

A Django REST Framework CRUD API for managing food items. The project uses Django and MySQL and exposes endpoints for listing, creating, retrieving, updating, and deleting food records.

## Features

- CRUD operations for food items
- REST API built with Django REST Framework
- Django admin panel
- MySQL database support
- Model fields for name, category, price, and quantity

## Project Structure

```text
RESTAPI_foodordering/
├── README.md
└── foodorder_crud/
    ├── manage.py
    ├── foodApi/
    │   ├── migrations/
    │   ├── models.py
    │   ├── serializers.py
    │   ├── views.py
    │   ├── urls.py
    │   └── tests.py
    └── foodorder_crud/
        ├── settings.py
        ├── urls.py
        └── wsgi.py
```

## Prerequisites

- Python 3.10 or newer
- MySQL Server
- Django
- Django REST Framework
- MySQL database driver such as `mysqlclient`

## Installation

1. Open a terminal in the project folder.

2. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the required Python packages:

   ```powershell
   pip install django djangorestframework mysqlclient
   ```

4. Create a MySQL database:

   ```sql
   CREATE DATABASE studentsdb;
   ```

5. Update the `DATABASES` configuration in `foodorder_crud/foodorder_crud/settings.py` with your MySQL host, port, username, and password.

   > Do not commit real database passwords or Django secret keys to source control.

6. Apply database migrations:

   ```powershell
   cd foodorder_crud
   python manage.py migrate
   ```

7. Start the development server:

   ```powershell
   python manage.py runserver
   ```

The API will be available at `http://127.0.0.1:8000/api/`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/foodApi/` | List all food items |
| `POST` | `/api/foodApi/` | Create a food item |
| `GET` | `/api/foodApi/{id}/` | Retrieve a food item |
| `PUT` | `/api/foodApi/{id}/` | Replace a food item |
| `PATCH` | `/api/foodApi/{id}/` | Partially update a food item |
| `DELETE` | `/api/foodApi/{id}/` | Delete a food item |

## Food Item Fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Food item name, maximum 100 characters |
| `category` | string | Food category, maximum 100 characters |
| `price` | decimal | Price with up to 10 digits and 2 decimal places |
| `quantity` | integer | Available quantity |

## Example Request

Create a food item:

```powershell
curl -X POST "http://127.0.0.1:8000/api/foodApi/" `
  -H "Content-Type: application/json" `
  -d '{\"name\":\"Veg Pizza\",\"category\":\"Pizza\",\"price\":\"299.99\",\"quantity\":10}'
```

Example JSON response:

```json
{
  "id": 1,
  "name": "Veg Pizza",
  "category": "Pizza",
  "price": "299.99",
  "quantity": 10
}
```

## Django Admin

Create an administrator account:

```powershell
python manage.py createsuperuser
```

Then open `http://127.0.0.1:8000/admin/`.
