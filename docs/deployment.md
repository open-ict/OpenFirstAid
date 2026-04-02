# Deployment

## Local development
1. Copy `.env.example` to `.env`
2. Run `docker compose up --build`
3. Open:
   - API: http://localhost:8000
   - Frontend: http://localhost:5173
   - Node-RED: http://localhost:1880

## Production notes
- Place behind reverse proxy
- Add HTTPS
- Restrict DB exposure
- Add auth and backups
