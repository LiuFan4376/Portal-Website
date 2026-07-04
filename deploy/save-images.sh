#!/usr/bin/env sh
set -eu

cd "$(dirname "$0")"

if [ -f .env ]; then
  set -a
  . ./.env
  set +a
fi

DOCKER_PLATFORM="${DOCKER_PLATFORM:-linux/amd64}"

mkdir -p ../release
docker compose pull mysql
docker compose build
docker save \
  --platform "$DOCKER_PLATFORM" \
  ai-portal-backend:latest \
  ai-portal-frontend:latest \
  mysql:8.4 \
  -o ../release/ai-portal-docker-images.tar

echo "Saved $DOCKER_PLATFORM Docker image bundle to release/ai-portal-docker-images.tar"
