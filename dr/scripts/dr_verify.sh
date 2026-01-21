#!/bin/bash
set -e

echo "🔎 Verifying services..."
docker compose ps

echo "🔎 Checking API health..."
curl -f http://localhost:8000/docs >/dev/null

echo "🔎 Checking metrics..."
curl -f http://localhost:8001/metrics >/dev/null

echo "✅ Verification successful"
