#!/bin/bash

BASE_DIR=/var/backups/docgen

# Delete daily backups older than 7 days
find $BASE_DIR -name "daily-*.tar.gz" -mtime +7 -delete

# Delete weekly backups older than 28 days
find $BASE_DIR -name "weekly-*.tar.gz" -mtime +28 -delete

# Delete monthly backups older than 180 days
find $BASE_DIR -name "monthly-*.tar.gz" -mtime +180 -delete

echo "🧹 Old backups cleaned"
