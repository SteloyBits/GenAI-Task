# Customer Orders API

A simple REST API built with **FastAPI**, **SQLAlchemy** and **MySQL** for managing **products** and **customers**. It shows the core building blocks of a database-backed FastAPI service: ORM models, Pydantic schemas, dependency-injected database sessions, and CRUD-style endpoints.

---

## Features

- List, retrieve and create **products**
- List, retrieve and create **customers**
- MySQL persistence via SQLAlchemy ORM (PyMySQL driver)
- Request/response validation with Pydantic
- Environment-based database configuration (`.env`)
- Auto-generated interactive API docs (Swagger UI and ReDoc)

---

## Tech Stack

| Layer          | Technology        |
| -------------- | ----------------- |
| Web framework  | FastAPI           |
| ORM            | SQLAlchemy        |
| Database       | MySQL             |
| DB driver      | PyMySQL           |
| Validation     | Pydantic          |
| Config         | python-dotenv     |
| ASGI server    | Uvicorn           |

---

## Project Structure

```
customer-orders/
├── .env               # Database credentials (not committed)
├── .gitignore
├── database.py        # Engine, session factory and declarative Base
├── models.py          # SQLAlchemy ORM models (Product, Customer)
├── schemas.py         # Pydantic request/response schemas
├── main.py            # FastAPI app and route definitions
└── requirements.txt   # Python dependencies
```

---

## Data Models

### Product (`products` table)

| Column        | Type           | Notes                    |
| ------------- | -------------- | ------------------------ |
| `id`          | Integer        | Primary key              |
| `name`        | String(150)    | Required                 |
| `description` | Text           | Optional                 |
| `price`       | DECIMAL(10, 2) | Required                 |
| `category`    | String(100)    | Optional                 |
| `stock`       | Integer        | Defaults to `0`          |
| `created_at`  | Timestamp      | Set by the database      |

### Customer (`customers` table)

| Column  | Type        | Notes       |
| ------- | ----------- | ----------- |
| `id`    | Integer     | Primary key |
| `name`  | String(150) | Required    |
| `email` | String(50)  | Required    |
| `phone` | String(20)  | Optional    |
| `city`  | String(50)  | Optional    |

---

## Getting Started

### Prerequisites

- Python 3.9+
- A running MySQL server (default host `localhost`, port `3306`)

### 1. Clone the project and create a virtual environment

```bash
cd customer-orders
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
pip install uvicorn
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
DB_NAME=your_database_name
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
```

The connection string is built as:

```
mysql+pymysql://<DB_USER>:<DB_PASSWORD>@localhost:3306/<DB_NAME>
```

### 4. Create the database and tables

Create the database in MySQL first:

```sql
CREATE DATABASE your_database_name;
```

Then create the tables from the ORM models:

```bash
python models.py
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

The API will be available at http://127.0.0.1:8000.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## API Endpoints

### Products

| Method | Endpoint                 | Description            |
| ------ | ------------------------ | ---------------------- |
| GET    | `/products`              | List all products      |
| GET    | `/products/{product_id}` | Get a product by ID    |
| POST   | `/products`              | Create a new product   |

**Example: create a product**

```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Jollof Rice Spice", "price": 1500.00, "category": "Groceries", "stock": 40}'
```

Response:

```json
{
  "id": 1,
  "name": "Jollof Rice Spice",
  "price": 1500.0,
  "category": "Groceries",
  "stock": 40
}
```

### Customers

| Method | Endpoint                   | Description            |
| ------ | -------------------------- | ---------------------- |
| GET    | `/customers`               | List all customers     |
| GET    | `/customers/{customer_id}` | Get a customer by ID   |
| POST   | `/customers`               | Create a new customer  |

**Example: create a customer**

```bash
curl -X POST http://127.0.0.1:8000/customers \
  -H "Content-Type: application/json" \
  -d '{"name": "Ada Obi", "email": "ada@example.com", "phone": "08012345678", "city": "Lagos"}'
```

Response:

```json
{
  "id": 1,
  "name": "Ada Obi",
  "city": "Lagos"
}
```

### Error Handling

Requesting a product or customer that does not exist returns `404 Not Found`:

```json
{ "detail": "Product not found" }
```

---

## Screenshots

### Screenshot 1

![Screenshot 1](screenshots/screenshot-1.png)

_Description of Screenshot 1 goes here._

### Screenshot 2

![Screenshot 2](screenshots/screenshot-2.png)

_Description of Screenshot 2 goes here._

### Screenshot 3

![Screenshot 3](screenshots/screenshot-3.png)

_Description of Screenshot 3 goes here._

![Screenshot 4](screenshots/screenshot-4.png)
---

## Future Improvements

- Add an `orders` table linking customers to products
- Add update (`PUT`/`PATCH`) and delete (`DELETE`) endpoints
- Add unique constraint and email validation for customers
- Add pagination and filtering to list endpoints
- Add automated tests
