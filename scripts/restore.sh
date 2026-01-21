#!/bin/bash
set -e

BACKUP_FILE=$1
RESTORE_DIR=/tmp/docgen_restore

if [ -z "$BACKUP_FILE" ]; then
  echo "❌ Provide backup file"
  exit 1
fi

mkdir -p $RESTORE_DIR
tar -xzf $BACKUP_FILE -C $RESTORE_DIR

echo "🔄 Restoring MongoDB..."
docker exec mongo mongorestore --drop $RESTORE_DIR/*/mongo/backup

echo "🔄 Restoring docs..."
rsync -a $RESTORE_DIR/*/docs/ /var/www/html/

echo "🔄 Restoring logs..."
rsync -a $RESTORE_DIR/*/logs/ /app/logs/

echo "✅ Restore completed"
