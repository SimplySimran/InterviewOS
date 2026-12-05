# InterviewOS

An AI-powered mock interview and performance evaluation platform designed to help candidates prepare for technical interviews through structured practice and intelligent feedback.

## Overview

InterviewOS aims to provide an interactive interview preparation experience with personalized interview sessions, AI-driven answer evaluation, and performance analytics.

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Caching | Redis |
| Testing | Pytest |
| Containerization | Docker |

## Current Features

- FastAPI backend with versioned API routes.
- PostgreSQL database integration.
- SQLAlchemy database models.
- Alembic database migrations.
- Redis connectivity.
- Integrated service health checks.
- Automated API tests.

## Project Structure

```text
InterviewOS/
├── backend/
│   ├── alembic/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── utils/
│   ├── tests/
│   └── main.py
├── docker-compose.yml
├── README.md
└── .gitignore
```

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd InterviewOS/backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Install dependencies

```bash
venv/Scripts/python.exe -m pip install fastapi uvicorn sqlalchemy psycopg[binary] pydantic-settings alembic redis python-dotenv pytest httpx
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and configure the required values.

### 5. Start PostgreSQL and Redis

From the project root:

```bash
docker compose up -d
```

### 6. Apply database migrations

From the backend directory:

```bash
venv/Scripts/alembic.exe upgrade head
```

### 7. Start the backend

```bash
venv/Scripts/python.exe -m uvicorn main:app --reload
```

## API Documentation

Once the backend is running:

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health Check: `http://127.0.0.1:8000/api/v1/health`

## Run Tests

From the backend directory:

```bash
venv/Scripts/python.exe -m pytest -v
```

## Development Status

InterviewOS is under active development. Authentication, interview generation, AI evaluation, and performance analytics are planned for subsequent development phases.