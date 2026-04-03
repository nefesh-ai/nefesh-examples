/**
 * Nefesh API — JavaScript integration example
 * Get your free API key at https://nefesh.ai/signup
 */

const API_KEY = "YOUR_KEY_HERE"; // Replace with your nfsh_... key
const BASE_URL = "https://api.nefesh.ai";

const headers = {
  "X-Nefesh-Key": API_KEY,
  "Content-Type": "application/json",
};

// Send biometric signals, get unified state back
async function ingest() {
  const resp = await fetch(`${BASE_URL}/v1/ingest`, {
    method: "POST",
    headers,
    body: JSON.stringify({
      session_id: "js-example",
      heart_rate: 85,
      rmssd: 28.0,
      tone: "focused",
      timestamp: new Date().toISOString(),
    }),
  });

  const data = await resp.json();
  console.log(`State: ${data.state}, Score: ${data.stress_score}`);
  console.log(`Action: ${data.suggested_action}`);
  console.log(`Signals: ${data.signals_received?.join(", ")}`);
  return data;
}

// Get current state
async function getState(sessionId) {
  const resp = await fetch(
    `${BASE_URL}/v1/state?session_id=${sessionId}`,
    { headers }
  );
  return resp.json();
}

// Get history with trend
async function getHistory(sessionId, minutes = 5) {
  const resp = await fetch(
    `${BASE_URL}/v1/history?session_id=${sessionId}&minutes=${minutes}`,
    { headers }
  );
  return resp.json();
}

// Run
console.log("--- Ingest ---");
const result = await ingest();

console.log("\n--- State ---");
const state = await getState("js-example");
console.log(state);

console.log("\n--- History ---");
const history = await getHistory("js-example");
console.log(`Trend: ${history.trend}`);
