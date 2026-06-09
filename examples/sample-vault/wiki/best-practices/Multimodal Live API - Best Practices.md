---
type: best-practices
concept: Multimodal Live API
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Multimodal Live API — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Multimodal Live API]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]]**
- Use bring-your-own-Dockerfile deployment with source_packages for custom Agent Runtime servers.
- Set GOOGLE_GENAI_USE_VERTEXAI to 1 for the deployed ADK agent environment.
- Use resource_limits and max_instances in Agent Runtime deployment config.
- Refresh google.auth credentials before making HTTP or WebSocket calls.
- Separate receive and send loops for bidirectional WebSocket handling.

---
_Back to [[Multimodal Live API]] · [[Best Practices|Best Practices Map]]_
