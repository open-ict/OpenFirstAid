#!/bin/bash
set -e
mkdir -p backups
docker compose exec -T db pg_dump -U "${POSTGRES_USER:-openfirstaid}" "${POSTGRES_DB:-openfirstaid}" > "backups/openfirstaid_$(date +%Y%m%d_%H%M%S).sql"
echo "Backup completed."
