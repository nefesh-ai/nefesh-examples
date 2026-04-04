/**
 * Nefesh Gateway -- JavaScript integration example
 * Adapts LLM behavior based on real-time biometric state.
 * Docs: https://github.com/nefesh-ai/nefesh-gateway
 */

const NEFESH_KEY = "YOUR_KEY_HERE";
const LLM_KEY = "YOUR_LLM_KEY_HERE";
const GATEWAY_URL = "https://gateway.nefesh.ai";
const API_URL = "https://api.nefesh.ai";
const SUBJECT = "usr_demo";

// Register a wearable device (once)
async function registerDevice() {
  const resp = await fetch(`${API_URL}/v1/devices`, {
    method: "POST",
    headers: { "X-Nefesh-Key": NEFESH_KEY, "Content-Type": "application/json" },
    body: JSON.stringify({
      device_name: "Polar H10 Office",
      device_type: "polar_h10",
      subject_id: SUBJECT,
    }),
  });
  const data = await resp.json();
  console.log("=== Register Device ===");
  console.log(JSON.stringify(data, null, 2));
  return data.device_id;
}

// Send biometric data using device_id
async function ingestWithDevice(deviceId) {
  const resp = await fetch(`${API_URL}/v1/ingest`, {
    method: "POST",
    headers: { "X-Nefesh-Key": NEFESH_KEY, "Content-Type": "application/json" },
    body: JSON.stringify({
      device_id: deviceId,
      heart_rate: 92,
      rmssd: 18,
      tone: "tense",
      timestamp: new Date().toISOString(),
    }),
  });
  console.log("=== Ingest via Device ID ===");
  console.log(JSON.stringify(await resp.json(), null, 2));
}

// Mode 1: OpenAI-compatible (/v1/chat/completions)
async function mode1OpenAI() {
  const resp = await fetch(`${GATEWAY_URL}/v1/chat/completions`, {
    method: "POST",
    headers: {
      "X-Nefesh-Key": NEFESH_KEY,
      "X-Nefesh-Subject": SUBJECT,
      "X-LLM-Backend": "https://generativelanguage.googleapis.com/v1beta/openai",
      "X-LLM-Key": LLM_KEY,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      model: "gemini-2.5-flash",
      messages: [{ role: "user", content: "Explain quantum computing in simple terms." }],
    }),
  });
  const data = await resp.json();
  console.log("=== Mode 1: OpenAI-compatible ===");
  console.log(`Content: ${data.choices[0].message.content.slice(0, 100)}...`);
  console.log(`X-Nefesh-Adapted: ${resp.headers.get("x-nefesh-adapted")}`);
  console.log(`X-Nefesh-State: ${resp.headers.get("x-nefesh-state")}`);
}

// Mode 2: Anthropic passthrough (/v1/messages)
async function mode2Anthropic() {
  const resp = await fetch(`${GATEWAY_URL}/v1/messages`, {
    method: "POST",
    headers: {
      "X-Nefesh-Key": NEFESH_KEY,
      "X-Nefesh-Subject": SUBJECT,
      "X-LLM-Key": LLM_KEY,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      model: "claude-sonnet-4-6",
      max_tokens: 256,
      messages: [{ role: "user", content: "Explain quantum computing in simple terms." }],
    }),
  });
  const data = await resp.json();
  console.log("=== Mode 2: Anthropic passthrough ===");
  console.log(`Content: ${data.content[0].text.slice(0, 100)}...`);
  console.log(`X-Nefesh-Backend: ${resp.headers.get("x-nefesh-backend")}`);
}

// Mode 3: Unified Anthropic (Anthropic format, Gemini backend)
async function mode3Unified() {
  const resp = await fetch(`${GATEWAY_URL}/v1/messages`, {
    method: "POST",
    headers: {
      "X-Nefesh-Key": NEFESH_KEY,
      "X-Nefesh-Subject": SUBJECT,
      "X-LLM-Backend": "https://generativelanguage.googleapis.com/v1beta/openai",
      "X-LLM-Key": LLM_KEY,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      model: "gemini-2.5-flash",
      max_tokens: 256,
      messages: [{ role: "user", content: "Explain quantum computing in simple terms." }],
    }),
  });
  const data = await resp.json();
  console.log("=== Mode 3: Unified Anthropic (Gemini backend) ===");
  console.log(`Content: ${data.content[0].text.slice(0, 100)}...`);
  console.log(`X-Nefesh-Backend: ${resp.headers.get("x-nefesh-backend")}`);
}

// Run all examples
const deviceId = await registerDevice();
if (deviceId) await ingestWithDevice(deviceId);
await mode1OpenAI();
await mode2Anthropic();
await mode3Unified();
