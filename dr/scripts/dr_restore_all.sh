#!/bin/bash
set -e

BACKUP_FILE=$1
[ -z "$BACKUP_FILE" ] && { echo "Provide backup file"; exit 1; }

echo "🛑 Stopping services"
docker compose down

echo "📦 Restoring from backup"
./scripts/restore.sh "$BACKUP_FILE"

echo "🚀 Starting services"
docker compose up -d

echo "✅ Restore initiated"
