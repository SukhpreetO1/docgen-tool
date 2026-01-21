#!/bin/bash
set -e

PREV_TAG=$1
[ -z "$PREV_TAG" ] && { echo "Provide image tag"; exit 1; }

echo "↩️ Rolling back to $PREV_TAG"
export BACKEND_IMAGE_TAG=$PREV_TAG
docker compose up -d

echo "✅ Rollback complete"
