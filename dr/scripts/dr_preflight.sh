#!/bin/bash
set -e

echo "🔍 DR Preflight Checks"
command -v docker >/dev/null || exit 1
command -v docker-compose >/dev/null || exit 1
[ -d /var/backups/docgen ] || exit 1

echo "✅ Preflight OK"
