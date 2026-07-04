#!/usr/bin/env sh
set -eu

cd "$(dirname "$0")"

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created deploy/.env from deploy/.env.example. Edit secrets before production use."
fi

docker compose up -d mysql
docker compose up -d backend frontend
docker compose exec backend alembic upgrade head
docker compose exec backend python -m app.scripts.create_admin

echo "AI Portal is starting at http://localhost:8080"
