#!/usr/bin/env bash
# Nefesh Gateway Examples
# Adapts LLM behavior based on real-time biometric state.
# Docs: https://github.com/nefesh-ai/nefesh-gateway

NEFESH_KEY="${NEFESH_KEY:-YOUR_KEY_HERE}"
LLM_KEY="${LLM_KEY:-YOUR_LLM_KEY_HERE}"
SUBJECT="usr_demo"

# ── Device Registry ─────────────────────────────────────────────

# Register a device (once)
echo "=== Register Device ==="
curl -s -X POST https://api.nefesh.ai/v1/devices \
  -H "X-Nefesh-Key: $NEFESH_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"device_name\":\"Polar H10 Demo\",\"device_type\":\"polar_h10\",\"subject_id\":\"$SUBJECT\"}"
echo -e "\n"

# List registered devices
echo "=== List Devices ==="
curl -s https://api.nefesh.ai/v1/devices \
  -H "X-Nefesh-Key: $NEFESH_KEY"
echo -e "\n"

# ── Ingest with Device ID ───────────────────────────────────────

echo "=== Ingest via Device ID ==="
curl -s -X POST https://api.nefesh.ai/v1/ingest \
  -H "X-Nefesh-Key: $NEFESH_KEY" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"REPLACE_WITH_DEVICE_ID","heart_rate":92,"rmssd":18,"tone":"tense","timestamp":"2026-04-05T12:00:00Z"}'
echo -e "\n"

# ── Mode 1: OpenAI-compatible (/v1/chat/completions) ───────────

echo "=== Mode 1: OpenAI-compatible (Gemini backend) ==="
curl -s -X POST https://gateway.nefesh.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-Nefesh-Key: $NEFESH_KEY" \
  -H "X-Nefesh-Subject: $SUBJECT" \
  -H "X-LLM-Backend: https://generativelanguage.googleapis.com/v1beta/openai" \
  -H "X-LLM-Key: $LLM_KEY" \
  -d '{"model":"gemini-2.5-flash","messages":[{"role":"user","content":"Explain quantum computing in simple terms."}]}'
echo -e "\n"

# ── Mode 2: Anthropic passthrough (/v1/messages) ───────────────

echo "=== Mode 2: Anthropic passthrough ==="
curl -s -X POST https://gateway.nefesh.ai/v1/messages \
  -H "Content-Type: application/json" \
  -H "X-Nefesh-Key: $NEFESH_KEY" \
  -H "X-Nefesh-Subject: $SUBJECT" \
  -H "X-LLM-Key: $LLM_KEY" \
  -d '{"model":"claude-sonnet-4-6","max_tokens":256,"messages":[{"role":"user","content":"Explain quantum computing in simple terms."}]}'
echo -e "\n"

# ── Mode 3: Unified Anthropic (Anthropic format, Gemini backend)

echo "=== Mode 3: Unified Anthropic (Gemini backend) ==="
curl -s -X POST https://gateway.nefesh.ai/v1/messages \
  -H "Content-Type: application/json" \
  -H "X-Nefesh-Key: $NEFESH_KEY" \
  -H "X-Nefesh-Subject: $SUBJECT" \
  -H "X-LLM-Backend: https://generativelanguage.googleapis.com/v1beta/openai" \
  -H "X-LLM-Key: $LLM_KEY" \
  -d '{"model":"gemini-2.5-flash","max_tokens":256,"messages":[{"role":"user","content":"Explain quantum computing in simple terms."}]}'
echo -e "\n"
