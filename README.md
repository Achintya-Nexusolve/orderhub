# Store API Service

A Django REST Framework application providing customer, order, and reporting API endpoints.

## Local Setup

1. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply database migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Seed the database**:
   ```bash
   python manage.py seed_data
   ```

5. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

## Environment Variables

- `DEBUG`: Set debug mode (`True` or `False`). Default: `True`
- `SECRET_KEY`: Django secret key.
- `ALLOWED_HOSTS`: Comma-separated list of allowed hostnames. Default: `*`
- `POSTGRES_HOST`: PostgreSQL database host. If unset, the application defaults to SQLite.
- `POSTGRES_DB`: PostgreSQL database name. Default: `postgres`
- `POSTGRES_USER`: PostgreSQL user. Default: `postgres`
- `POSTGRES_PASSWORD`: PostgreSQL password. Default: `""`
- `POSTGRES_PORT`: PostgreSQL port. Default: `5432`

## API Endpoints

- `GET /api/health/`: Health status endpoint returning `{"status": "ok"}`
- `GET /api/orders/`: Paginated list of orders with customer details
- `GET /api/reports/summary/`: Summary report of customer metrics and product purchases
- `GET /metrics`: Standard system metrics
