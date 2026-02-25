#!/bin/bash
# pagination.sh — Demonstrate cursor-based pagination with the thredly API
#
# Fetches all posts for a user page by page until exhausted.
#
# Usage:
#   THREDLY_API_KEY=your-key ./pagination.sh [username]

set -euo pipefail

API_KEY="${THREDLY_API_KEY:-your-api-key}"
BASE_URL="https://thredly.dev/api"
USERNAME="${1:-zuck}"

if [ "$API_KEY" = "your-api-key" ]; then
  echo "Error: THREDLY_API_KEY is not set."
  echo "  export THREDLY_API_KEY=your-api-key"
  exit 1
fi

# Check dependencies
for cmd in curl python3 jq; do
  if ! command -v "$cmd" &>/dev/null; then
    echo "Error: '$cmd' is required but not installed."
    exit 1
  fi
done

echo "========================================="
echo " Fetching posts for @$USERNAME"
echo "========================================="
echo ""

# Step 1: Resolve username to userId
echo "Resolving userId for @$USERNAME..."
USER_ID=$(curl -s \
  -H "x-api-key: $API_KEY" \
  "$BASE_URL/user/info?username=$USERNAME" \
  | jq -r '.data.userId')

if [ -z "$USER_ID" ] || [ "$USER_ID" = "null" ]; then
  echo "Error: Could not resolve userId for @$USERNAME"
  exit 1
fi

echo "userId: $USER_ID"
echo ""

# Step 2: Paginate through posts
PAGE=1
TOTAL=0
CURSOR=""

while true; do
  echo "Fetching page $PAGE..."

  if [ -n "$CURSOR" ]; then
    RESPONSE=$(curl -s \
      -H "x-api-key: $API_KEY" \
      "$BASE_URL/user/$USER_ID/posts?cursor=$CURSOR")
  else
    RESPONSE=$(curl -s \
      -H "x-api-key: $API_KEY" \
      "$BASE_URL/user/$USER_ID/posts")
  fi

  # Count posts on this page
  COUNT=$(echo "$RESPONSE" | jq '.data | length')
  TOTAL=$((TOTAL + COUNT))
  echo "  -> $COUNT posts (running total: $TOTAL)"

  # Get next cursor
  NEXT_CURSOR=$(echo "$RESPONSE" | jq -r '.nextCursor // empty')

  if [ -z "$NEXT_CURSOR" ]; then
    echo ""
    echo "No more pages. Pagination complete."
    break
  fi

  CURSOR="$NEXT_CURSOR"
  PAGE=$((PAGE + 1))

  # Respect rate limits
  sleep 0.3
done

echo ""
echo "========================================="
echo " Total posts collected: $TOTAL"
echo "========================================="
