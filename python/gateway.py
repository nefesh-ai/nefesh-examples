"""
Nefesh Gateway -- Python integration example
Adapts LLM behavior based on real-time biometric state.
Docs: https://github.com/nefesh-ai/nefesh-gateway
"""

import requests
import json

NEFESH_KEY = "YOUR_KEY_HERE"
LLM_KEY = "YOUR_LLM_KEY_HERE"
GATEWAY_URL = "https://gateway.nefesh.ai"
API_URL = "https://api.nefesh.ai"
SUBJECT = "usr_demo"


def register_device():
    """Register a wearable device (once)."""
    resp = requests.post(
        f"{API_URL}/v1/devices",
        headers={"X-Nefesh-Key": NEFESH_KEY, "Content-Type": "application/json"},
        json={
            "device_name": "Polar H10 Office",
            "device_type": "polar_h10",
            "subject_id": SUBJECT,
        },
    )
    print("=== Register Device ===")
    print(json.dumps(resp.json(), indent=2))
    return resp.json().get("device_id")


def ingest_with_device(device_id: str):
    """Send biometric data using device_id (no session management needed)."""
    resp = requests.post(
        f"{API_URL}/v1/ingest",
        headers={"X-Nefesh-Key": NEFESH_KEY, "Content-Type": "application/json"},
        json={
            "device_id": device_id,
            "heart_rate": 92,
            "rmssd": 18,
            "tone": "tense",
            "timestamp": "2026-04-05T12:00:00Z",
        },
    )
    print("=== Ingest via Device ID ===")
    print(json.dumps(resp.json(), indent=2))


def mode1_openai_compatible():
    """Mode 1: OpenAI-compatible format, any LLM backend."""
    resp = requests.post(
        f"{GATEWAY_URL}/v1/chat/completions",
        headers={
            "X-Nefesh-Key": NEFESH_KEY,
            "X-Nefesh-Subject": SUBJECT,
            "X-LLM-Backend": "https://generativelanguage.googleapis.com/v1beta/openai",
            "X-LLM-Key": LLM_KEY,
            "Content-Type": "application/json",
        },
        json={
            "model": "gemini-2.5-flash",
            "messages": [{"role": "user", "content": "Explain quantum computing in simple terms."}],
        },
    )
    print("=== Mode 1: OpenAI-compatible ===")
    print(f"Format: OpenAI")
    print(f"Content: {resp.json()['choices'][0]['message']['content'][:100]}...")
    print(f"X-Nefesh-Adapted: {resp.headers.get('X-Nefesh-Adapted')}")
    print(f"X-Nefesh-State: {resp.headers.get('X-Nefesh-State')}")


def mode2_anthropic_passthrough():
    """Mode 2: Anthropic passthrough, native format in and out."""
    resp = requests.post(
        f"{GATEWAY_URL}/v1/messages",
        headers={
            "X-Nefesh-Key": NEFESH_KEY,
            "X-Nefesh-Subject": SUBJECT,
            "X-LLM-Key": LLM_KEY,
            "Content-Type": "application/json",
        },
        json={
            "model": "claude-sonnet-4-6",
            "max_tokens": 256,
            "messages": [{"role": "user", "content": "Explain quantum computing in simple terms."}],
        },
    )
    print("=== Mode 2: Anthropic passthrough ===")
    print(f"Format: Anthropic")
    print(f"Content: {resp.json()['content'][0]['text'][:100]}...")
    print(f"X-Nefesh-Backend: {resp.headers.get('X-Nefesh-Backend')}")


def mode3_unified_anthropic():
    """Mode 3: Anthropic format in/out, non-Anthropic backend."""
    resp = requests.post(
        f"{GATEWAY_URL}/v1/messages",
        headers={
            "X-Nefesh-Key": NEFESH_KEY,
            "X-Nefesh-Subject": SUBJECT,
            "X-LLM-Backend": "https://generativelanguage.googleapis.com/v1beta/openai",
            "X-LLM-Key": LLM_KEY,
            "Content-Type": "application/json",
        },
        json={
            "model": "gemini-2.5-flash",
            "max_tokens": 256,
            "messages": [{"role": "user", "content": "Explain quantum computing in simple terms."}],
        },
    )
    print("=== Mode 3: Unified Anthropic (Gemini backend) ===")
    print(f"Format: Anthropic (from Gemini)")
    print(f"Content: {resp.json()['content'][0]['text'][:100]}...")
    print(f"X-Nefesh-Backend: {resp.headers.get('X-Nefesh-Backend')}")


if __name__ == "__main__":
    device_id = register_device()
    if device_id:
        ingest_with_device(device_id)
    mode1_openai_compatible()
    mode2_anthropic_passthrough()
    mode3_unified_anthropic()
