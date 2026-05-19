# Mastering Factor VIII: Concurrency (Twelve-Factor App)

This project provides eight modular count endpoints and one aggregated dashboard endpoint that uses concurrency to fetch counts in parallel.

## Endpoints

Individual count endpoints:

- GET /customers/count
- GET /orders/count
- GET /products/count
- GET /employees/count
- GET /offices/count
- GET /payments/count
- GET /orderdetails/count
- GET /productlines/count

Aggregated endpoint:

- GET /overall_counts

Expected response from /overall_counts:

```
{
  "customers": 122,
  "orders": 326,
  "products": 110,
  "employees": 23,
  "offices": 7,
  "payments": 273,
  "orderdetails": 2996,
  "productlines": 7
}
```

## Concurrency

The aggregated endpoint uses asyncio.gather() to start all count queries at the same time. Each query runs in a worker thread via asyncio.to_thread() so the event loop stays responsive.

## Logging

Logging is implemented at two levels:

- Router layer: logs each /count request and /overall_counts execution.
- CRUD layer: logs count query start, completion, and any SQL errors.

## Run

Start with Docker Compose:

```
docker-compose up -d --build
```

The API is available at:

- http://localhost:8001

The database runs on:

- localhost:5434

## Seed Data

The database is seeded from seed.sql on first start. The file is mounted into the Postgres init directory by docker-compose.
