# Inventory Manager

A simple Inventory Management System built using Django, HTML, CSS and JavaScript.

## Features

- Add inventory items using a responsive form.
- Validate item names by removing unnecessary spaces.
- Accept only positive whole-number quantities.
- Display success and error messages.
- Store valid inventory items in an SQLite database.
- Validate data on both frontend and backend.
- Provide a JSON API endpoint for creating inventory items.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- JavaScript
- SQLite
- Google Fonts
- Google Material Symbols

## Project Setup

### 1. Create and activate virtual environment

```bash
py -m venv inventoryenv
inventoryenv\Scripts\activate
```

### 2. Install Django

```bash
pip install django
```

### 3. Apply database migrations

```bash
py manage.py migrate
```

### 4. Start the development server

```bash
py manage.py runserver
```

### 5. Open the application

Visit:

http://127.0.0.1:8000/

## API Endpoint

**Endpoint:** `/api/items/`

**Method:** POST

**Content-Type:** application/json

### Valid Request

```json
{
    "name": "Notebook",
    "quantity": 20
}
```

**Expected Response:**

Status Code: `201 Created`

```json
{
    "success": true,
    "message": "Inventory item added successfully!",
    "item": {
        "id": 1,
        "name": "Notebook",
        "quantity": 20
    }
}
```

### Invalid Request

```json
{
    "name": "   ",
    "quantity": 10
}
```

**Expected Response:**

Status Code: `400 Bad Request`

```json
{
    "success": false,
    "message": "Item name cannot be empty."
}
```

The invalid item is not saved in the database.

## Validation Rules

1. Item name is required.
2. Leading and trailing spaces are removed.
3. Item name cannot exceed 100 characters.
4. Quantity must be a positive whole number.
5. Invalid data is rejected by the backend.

## Database and SQL

The application uses SQLite through Django ORM.

The inventory table is named:

`inventory_inventoryitem`

The SQL table definition and parameterized INSERT example are provided in `documentation/inventory.sql`.

The Django ORM performs safe database insertion using:

```python
InventoryItem.objects.create(
    name=name,
    quantity=quantity
)
```

## Testing

Automated tests are implemented in `inventory/tests.py`.

Run the tests using:

```bash
py manage.py test inventory
```

The following cases were tested:

- Valid item creation.
- Empty item name rejection.
- Zero quantity rejection.
- Negative quantity rejection.

**Test Result:** All 4 automated tests passed.

An additional Django test-client check confirmed that an invalid item name does not increase the database record count.

## Project Structure

InventorySystem/
│
├── inventory/
│   ├── migrations/
│   ├── static/
│   │   └── inventory/
│   │       ├── script.js
│   │       └── style.css
│   ├── templates/
│   │   └── inventory/
│   │       └── index.html
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── inventoryproject/
│   ├── settings.py
│   └── urls.py
│
├── documentation/
│   └── inventory.sql
│
├── manage.py
└── README.md


This project uses fictional inventory data and is intended as a simple demonstration of form validation, API handling and safe database operations.