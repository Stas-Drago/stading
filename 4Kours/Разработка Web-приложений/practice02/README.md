# Practices 02, 04 and 05 - Fitness Club Tasks API

FastAPI project for variant 7: Fitness Club. It uses PostgreSQL from Practice 03
and SQLAlchemy ORM for all database operations.

## Structure after Practice 05

```text
practice02/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       ├── __init__.py
│       ├── fitness.py
│       └── tasks.py
├── main.py
├── requirements.txt
└── README.md
```

`app/database.py` owns the Engine and Session dependency. `app/models.py`
contains SQLAlchemy ORM models. `app/schemas.py` contains Pydantic request and
response schemas. `app/routers/` contains HTTP endpoints. The top-level
`main.py` is a compatibility entry point for the former launch command.

## Start PostgreSQL

Start the database from Practice 03 first:

```bash
cd ../practice3
docker compose up -d
```

PostgreSQL is available at `localhost:5433`; its database is `practice` and the
default credentials are `student` / `student`.

## Run FastAPI

```bash
cd ../practice02
python3 -m pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload --port 8002
```

Open the API at <http://127.0.0.1:8002> and Swagger UI at
<http://127.0.0.1:8002/docs>.

Port `8002` keeps this work separate from DentalHelper (`8000`) and Practice 01
(`8001`).

SQLAlchemy Engine has `echo=True`, so generated SQL queries are visible in the
server terminal. Creating or deleting an object through Swagger changes the same
database used by Practice 03.

## Endpoints

| Method | URL | Description | Expected status |
| --- | --- | --- | --- |
| GET | `/info` | Project information | 200 |
| GET | `/clients` | All clients | 200 |
| GET | `/clients/{client_id}` | Client by ID | 200 or 404 |
| POST | `/clients` | Create a client | 201 or 404 |
| DELETE | `/clients/{client_id}` | Delete a client | 200 or 404 |
| GET | `/trainers` | All trainers | 200 |
| GET | `/trainers/{trainer_id}` | Trainer by ID | 200 or 404 |
| POST | `/trainers` | Create a trainer | 201 |
| DELETE | `/trainers/{trainer_id}` | Delete a trainer | 200, 404, or 409 |
| GET | `/tasks/` | All tasks | 200 |
| GET | `/tasks/{task_id}` | Task by ID | 200 or 404 |
| POST | `/tasks/` | Create a task | 201 |
| PUT | `/tasks/{task_id}` | Update a task | 200 or 404 |
| DELETE | `/tasks/{task_id}` | Delete a task | 200 or 404 |

## Example JSON for POST /clients

```json
{
  "name": "Olga Smirnova",
  "membership": "Premium",
  "trainer_id": 1
}
```

## Example JSON for POST /tasks/

```json
{
  "title": "Study SQLAlchemy ORM",
  "completed": false
}
```

## Example JSON for PUT /tasks/1

```json
{
  "completed": true
}
```

## DevTools check

Open Swagger UI, execute one `GET /clients` request and one `POST /clients`
request. In the browser press `F12`, open **Network**, select each request, and
inspect **Headers** and **Response**. Record the HTTP method, request URL,
status code, request headers, response headers, and response body.
