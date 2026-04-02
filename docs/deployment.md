# Deployment

## Local development
1. Copy `.env.example` to `.env`
2. Run `docker compose up --build`
3. Open:
   - API: http://localhost:8000
   - Frontend: http://localhost:5173
   - Node-RED: http://localhost:1880

## Production baseline
- Use `.env.prod.example`
- Put Nginx behind HTTPS or add TLS termination at your edge
- Restrict database access to the Docker network
- Rotate secrets
- Enable backups
- Replace stub auth with DB-backed auth
- Add observability and log shipping
