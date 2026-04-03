#!/bin/bash
# Nefesh API — Send biometric signals and get unified state back
# Get your free API key at https://nefesh.ai/signup

API_KEY="${NEFESH_API_KEY:-YOUR_KEY_HERE}"
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

echo "=== Single signal (heart rate only) ==="
curl -s -X POST "https://api.nefesh.ai/v1/ingest" \
  -H "X-Nefesh-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"session_id\": \"example-001\",
    \"heart_rate\": 72,
    \"timestamp\": \"$TIMESTAMP\"
  }" | python3 -m json.tool

echo ""
echo "=== Multi-signal (cardiovascular + vocal + textual) ==="
curl -s -X POST "https://api.nefesh.ai/v1/ingest" \
  -H "X-Nefesh-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"session_id\": \"example-001\",
    \"heart_rate\": 92,
    \"rmssd\": 22.0,
    \"tone\": \"tense\",
    \"sentiment\": -0.5,
    \"timestamp\": \"$TIMESTAMP\"
  }" | python3 -m json.tool

echo ""
echo "=== Get current state ==="
curl -s "https://api.nefesh.ai/v1/state?session_id=example-001" \
  -H "X-Nefesh-Key: $API_KEY" | python3 -m json.tool

echo ""
echo "=== Get session history ==="
curl -s "https://api.nefesh.ai/v1/history?session_id=example-001&minutes=5" \
  -H "X-Nefesh-Key: $API_KEY" | python3 -m json.tool
