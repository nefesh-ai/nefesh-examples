# Nefesh API Examples

Integration examples for the [Nefesh API](https://nefesh.ai). From first call to production.

## Prerequisites

Get a free API key at [nefesh.ai/signup](https://nefesh.ai/signup) (1,000 calls/month, no credit card).

## Examples

| Example | Language | Description |
|---|---|---|
| [curl/ingest.sh](curl/ingest.sh) | Shell | API calls: ingest, state, history, triggers |
| [curl/gateway.sh](curl/gateway.sh) | Shell | Gateway: Device Registry, 3 integration modes |
| [python/](python/) | Python | Ingest, state, history, triggers |
| [javascript/](javascript/) | JavaScript | Fetch-based integration |

## Quick start

```bash
# Send a signal
curl -X POST https://api.nefesh.ai/v1/ingest \
  -H "X-Nefesh-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"session_id":"test","heart_rate":72,"timestamp":"2026-01-01T00:00:00Z"}'

# Get the state
curl https://api.nefesh.ai/v1/state?session_id=test \
  -H "X-Nefesh-Key: YOUR_KEY"
```

## Documentation

- [API Reference](https://nefesh.ai/docs/api)
- [Quick Start](https://nefesh.ai/docs/quickstart)
- [State Mapping](https://nefesh.ai/docs/states)
- [MCP + A2A](https://github.com/nefesh-ai/nefesh-mcp-server)
- [Gateway](https://github.com/nefesh-ai/nefesh-gateway)
- [CLI](https://github.com/nefesh-ai/nefesh-cli)

## License

MIT
