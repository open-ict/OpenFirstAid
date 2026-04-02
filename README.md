# OpenFirstAid Platform

OpenFirstAid is an open hardware and open software emergency readiness platform with optional SaaS deployment.

## Modules
- Open hardware emergency nodes (ESP32)
- FastAPI backend
- PostgreSQL database
- React dashboard
- Node-RED integrations
- Optional multi-tenant cloud model

## Run locally
```bash
cp .env.example .env
docker compose up --build
```

## Services
- Backend API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Frontend: http://localhost:5173
- Node-RED: http://localhost:1880
