#!/bin/bash
# quickstart.sh — Quick start examples for the thredly API
#
# Usage:
#   THREDLY_API_KEY=your-key ./quickstart.sh

set -euo pipefail

API_KEY="${THREDLY_API_KEY:-your-api-key}"
BASE_URL="https://thredly.dev/api"

if [ "$API_KEY" = "your-api-key" ]; then
  echo "Warning: THREDLY_API_KEY is not set. Set it before running this script."
  echo "  export THREDLY_API_KEY=your-api-key"
  exit 1
fi

echo "========================================="
echo " thredly API — Quick Start"
echo "========================================="
echo ""

echo "=== 1. Get User Info ==="
curl -s \
  -H "x-api-key: $API_KEY" \
  "$BASE_URL/user/info?username=zuck" \
  | python3 -m json.tool

echo ""
echo "=== 2. Search Top Posts ==="
curl -s \
  -H "x-api-key: $API_KEY" \
  "$BASE_URL/search/top?q=threads" \
  | python3 -m json.tool

echo ""
echo "=== 3. Search Recent Posts ==="
curl -s \
  -H "x-api-key: $API_KEY" \
  "$BASE_URL/search/recent?q=instagram" \
  | python3 -m json.tool

echo ""
echo "=== 4. Search Profiles ==="
curl -s \
  -H "x-api-key: $API_KEY" \
  "$BASE_URL/search/profiles?q=developer" \
  | python3 -m json.tool

echo ""
echo "Done. Visit https://thredly.dev for full API documentation."
