# Ecommerce Management API

FastAPI project with SQLAlchemy, MySQL, products, orders, and categories.

## Run

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create MySQL database:

```sql
CREATE DATABASE ecommerce_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Run:

```bash
uvicorn main:app --reload
```

Open: http://127.0.0.1:8000/docs
