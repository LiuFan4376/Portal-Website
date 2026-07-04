#!/usr/bin/env sh
set -eu

if [ $# -gt 0 ]; then
  bundle="$1"
else
  bundle="../release/ai-portal-docker-images.tar"
fi

docker load -i "$bundle"
echo "Loaded Docker images from $bundle"
