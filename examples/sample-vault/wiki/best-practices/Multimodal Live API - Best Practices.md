---
type: best-practices
concept: Multimodal Live API
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Multimodal Live API — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Multimodal Live API]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use the Google Gen AI SDK when you want simplified Live API session handling; use raw WebSockets when you need full control over handshake, JSON payloads, and low-level streaming behavior.
- Set PROJECT_ID and LOCATION before constructing model paths, clients, staging buckets, or WebSocket hosts, and use regional aiplatform.googleapis.com endpoints for non-global locations.
- Refresh google.auth credentials before HTTP or WebSocket calls, especially because application-default access tokens have a limited lifetime.
- Send the setup message once immediately after opening a WebSocket, wait for the setup response, and declare all tools at session start.
- Use concurrent send and receive loops, commonly with asyncio.gather or queues, for continuous bidirectional sessions.
- Use realtime_input for high-frequency audio and video chunks, and client_content for discrete text turns.
- Set end_of_turn to true when accumulated client content should trigger generation, and use turn_complete or serverContent.turnComplete to stop collecting a response.
- Send audio_stream_end or audioStreamEnd when realtime audio pauses for more than about a second.
- Use the required audio formats consistently: input as raw 16-bit PCM at 16 kHz little-endian, output as raw 16-bit PCM at 24 kHz little-endian, and inline audio MIME types such as audio/pcm or audio/pcm;rate=16000 where shown.
- Decode inline audio from serverContent modelTurn parts, concatenate int16 PCM chunks, and clear playback buffers when interruption or barge-in occurs.
- Use system instructions to define agent role, response guidance, proactive behavior, persona, and formatting expectations.
- For Agent Engine, keep __init__ lightweight and pickle-able, move heavy initialization to set_up, list runtime dependencies explicitly, and wrap ADK agents in AdkApp before deployment.
- For Agent Runtime or Agent Engine deployments, configure resource limits, max instances, staging buckets, source packages, and cleanup routines deliberately.
- For RAG scenarios, ground answers in retrieved chunks, keep document metadata such as page and chunk number, use the same embedding model for chunks and queries, and add retry with exponential backoff for quota-sensitive calls.
- Verify citations, be careful with trusted versus untrusted uploaded files, and avoid combining sensitive internal data with public browsing without review.

## Avoid this

- Starting without an enabled Vertex AI API, authenticated Google Cloud user, project ID, or required region setting.
- Using the wrong regional WebSocket host or model resource path when LOCATION changes between global and us-central1.
- Streaming before sending setup or declaring tools after the session has already started.
- Sending audio in the wrong format, sample rate, endian order, MIME type, or assuming output audio uses the same rate as input audio.
- Forgetting that Live API sessions are single WebSocket connections and that session context is erased when the connection terminates.
- Not handling interruptions, connection closures, timeouts, turn completion, or audio stream end signals in the client loop.
- Omitting required Agent Engine runtime dependencies, using heavy non-serializable initialization in __init__, or failing to create a session before run_live.
- Leaving deployed agents, staging buckets, Vector Search endpoints, or other managed resources running after a tutorial, causing avoidable charges.

## From the notebooks

**[[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]]**
- Use bring-your-own-Dockerfile deployment with source_packages for custom Agent Runtime servers.
- Set GOOGLE_GENAI_USE_VERTEXAI to 1 for the deployed ADK agent environment.
- Use resource_limits and max_instances in Agent Runtime deployment config.
- Refresh google.auth credentials before making HTTP or WebSocket calls.
- Separate receive and send loops for bidirectional WebSocket handling.

---
_Back to [[Multimodal Live API]] · [[Best Practices|Best Practices Map]]_
