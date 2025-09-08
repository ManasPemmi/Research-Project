# Utensil Rental Demand Forecasting Platform (Monorepo)

Production-like setup with Docker for:
- Next.js frontend
- FastAPI backend (auth, bookings, utensils)
- FastAPI ML microservice (forecasting stub)
- Postgres + Redis

## Quick start

Prerequisites: Docker and Docker Compose.

```bash
docker compose build
docker compose up -d
```

Services:
- Frontend: http://localhost:3000
- Backend API docs: http://localhost:8000/docs
- ML service docs: http://localhost:8001/docs
- Postgres: localhost:5432 (utensil/utensil)
- Redis: localhost:6379

### First run DB migrations
When containers are up, run Alembic migrations in backend container:

```bash
docker compose exec backend alembic upgrade head
```

### Environment
Docker images include sensible defaults. For local dev without Docker, see each service `README` later.
