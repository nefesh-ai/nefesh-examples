"""
Nefesh API — Python integration example
Get your free API key at https://nefesh.ai/signup
"""

import requests
from datetime import datetime, timezone

API_KEY = "YOUR_KEY_HERE"  # Replace with your nfsh_... key
BASE_URL = "https://api.nefesh.ai"
HEADERS = {"X-Nefesh-Key": API_KEY, "Content-Type": "application/json"}


def ingest_signals():
    """Send biometric signals, get unified state back."""
    resp = requests.post(f"{BASE_URL}/v1/ingest", headers=HEADERS, json={
        "session_id": "python-example",
        "heart_rate": 88,
        "rmssd": 25.0,
        "tone": "tense",
        "sentiment": -0.3,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })
    data = resp.json()
    print(f"State: {data['state']}, Score: {data['stress_score']}")
    print(f"Action: {data.get('suggested_action')}")
    print(f"Signals: {data.get('signals_received')}")
    return data


def get_state(session_id: str):
    """Get current state for a session."""
    resp = requests.get(
        f"{BASE_URL}/v1/state",
        headers=HEADERS,
        params={"session_id": session_id},
    )
    return resp.json()


def get_history(session_id: str, minutes: int = 5):
    """Get state history with trend analysis."""
    resp = requests.get(
        f"{BASE_URL}/v1/history",
        headers=HEADERS,
        params={"session_id": session_id, "minutes": minutes},
    )
    return resp.json()


def get_triggers(subject_id: str):
    """Get psychological trigger profile."""
    resp = requests.get(
        f"{BASE_URL}/v1/triggers",
        headers=HEADERS,
        params={"subject_id": subject_id},
    )
    return resp.json()


if __name__ == "__main__":
    print("--- Ingest ---")
    result = ingest_signals()

    print("\n--- State ---")
    state = get_state("python-example")
    print(state)

    print("\n--- History ---")
    history = get_history("python-example")
    print(f"Trend: {history.get('trend')}, Datapoints: {len(history.get('datapoints', []))}")
