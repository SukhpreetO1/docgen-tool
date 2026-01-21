#!/bin/bash
set -e

DATE=$(date +%Y-%m-%d)
BASE_DIR=/var/backups/docgen
MONGO_CONTAINER=mongo
DOCS_DIR=/var/www/html
LOGS_DIR=/app/logs

BACKUP_DIR=$BASE_DIR/daily/$DATE

mkdir -p $BACKUP_DIR/mongo
mkdir -p $BACKUP_DIR/docs
mkdir -p $BACKUP_DIR/logs

echo "🔹 Backing up MongoDB..."
docker exec $MONGO_CONTAINER mongodump --out /backup
docker cp $MONGO_CONTAINER:/backup $BACKUP_DIR/mongo

echo "🔹 Backing up docs..."
rsync -a $DOCS_DIR $BACKUP_DIR/docs

echo "🔹 Backing up logs..."
rsync -a $LOGS_DIR $BACKUP_DIR/logs

echo "🔹 Compressing backup..."
tar -czf $BASE_DIR/daily-$DATE.tar.gz -C $BASE_DIR/daily $DATE

rm -rf $BACKUP_DIR

echo "✅ Backup completed for $DATE"
