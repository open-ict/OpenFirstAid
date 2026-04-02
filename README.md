# OpenFirstAid Platform v2

OpenFirstAid is an open hardware and open software emergency readiness platform with an optional hosted SaaS layer.

## v2 additions
- JWT authentication scaffold
- Tenant-aware data model
- Nginx reverse proxy
- Healthchecks
- Production env template
- Role-based access scaffolding
- Backup script and deploy notes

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

## Production notes
Use `.env.prod.example` as a starting point and place the stack behind HTTPS with a reverse proxy.
