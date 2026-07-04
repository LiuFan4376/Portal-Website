#!/usr/bin/env sh
set -eu

cd "$(dirname "$0")"

docker compose build

echo "Built images:"
docker images "ai-portal-*" --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}"
