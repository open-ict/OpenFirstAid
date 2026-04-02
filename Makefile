up:
	docker compose up --build

down:
	docker compose down

logs:
	docker compose logs -f

seed:
	bash scripts/seed-demo.sh

backup:
	bash scripts/backup-db.sh
