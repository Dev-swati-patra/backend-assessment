# Backend Assessment Project

This project implements a data pipeline with three services:
1.  **Flask Mock Server:** A REST API serving mock customer data from a JSON file.
2.  **FastAPI Pipeline:** An ingestion service that fetches data from the Flask API and stores it in PostgreSQL using the `dlt` library.
3.  **PostgreSQL:** Relational database for persistent storage.

## Components

### 1. Flask Mock Server (Port 5000)
- `GET /api/customers`: Paginated customer list.
- `GET /api/customers/<id>`: Single customer details.
- `GET /api/health`: Health check.

### 2. FastAPI Pipeline Service (Port 8000)
- `POST /api/ingest`: Triggers the ingestion process from Flask to Postgres.
- `GET /api/customers`: Paginated customers from the database.
- `GET /api/customers/<id>`: Customer details from the database.

### 3. PostgreSQL (Port 5432)
- Stores customer records in the `customers` table.

## Prerequisites
- Docker & Docker Compose

## Getting Started

1.  **Build and Start Services:**
    ```bash
    docker-compose up --build
    ```

2.  **Verify Services are Running:**
    - Flask API: `http://localhost:5000/api/health`
    - FastAPI API: `http://localhost:8000/docs` (Swagger UI)

3.  **Run Ingestion:**
    Send a POST request to trigger the data pipeline:
    ```bash
    curl -X POST http://localhost:8000/api/ingest
    ```

4.  **Fetch Data from DB:**
    ```bash
    curl http://localhost:8000/api/customers
    ```

## Development
- The Flask data is located in `mock-server/data/customers.json`.
- The FastAPI logic uses `SQLAlchemy` for models and `dlt` for ingestion.
