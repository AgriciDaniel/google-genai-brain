---
type: best-practices
concept: "Agents & ADK"
tags:
  - best-practices
notebooks: 7
updated: 2026-06-09
---

# Agents & ADK — Best Practices

> [!tip] Distilled from 7 notebooks tagged [[Agents & ADK]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Test tool functions directly before wiring them into an agent, and test the full agent locally before deploying to Agent Engine or Agent Runtime.
- Keep deployment constructors lightweight and pickle-able; move heavy initialization into set_up and use root_agent.py or ModuleAgent when local objects contain non-serializable MCP or registry state.
- Wrap ADK agents in AdkApp for Agent Engine deployment and list all runtime dependencies explicitly in requirements, build options, source packages, or container configuration.
- Store production session state outside the agent runtime with VertexAISessionService, especially for Cloud Run, GKE, or scaled deployments where in-memory state is unreliable.
- When using ADK memory tools, provide both the memory tool on the Agent and the memory_service on the Runner; provide a session_service on the Runner when using managed sessions.
- Scope Memory Bank data with stable keys such as user_id, use PreloadMemoryTool or semantic retrieval for relevant context, and use TTL, managed topics, and revision labels for governance.
- Generate memories from complete sessions or incremental recent events, and decide deliberately between blocking wait_for_completion and background memory generation.
- Use environment variables, Application Default Credentials, refreshed OAuth credentials, and IAM roles instead of hardcoded secrets; mask tokens and avoid committing API keys.
- Define A2A Agent Cards with clear skills, descriptions, tags, examples, input modes, and output modes, and use context_id or session_id to preserve continuity across interactions.
- For A2A and data-agent calls, handle both task and direct-message responses, use UUID message IDs, poll terminal task states with bounded backoff, and inspect artifacts as well as message content.
- Discover and enable MCP or Cloud API Registry tools before use, verify tool availability, inspect datasets and schemas before querying, and prefer real tool results over model assumptions.
- Run generated or untrusted code in Agent Engine Sandbox, parse outputs by mime_type and metadata, and return function_response or tool_result messages before asking the model for a final answer.
- Evaluate agents with online and offline signals, reference trajectories, tool-selection metrics, trajectory metrics, response quality metrics, latency, failure rate, and tracing where available.
- Use structured JSON outputs, response schemas, Pydantic validation, low temperature, and seeds for guardrail classifiers or deterministic tool-review examples.
- Delete Agent Engine deployments, sandboxes, Cloud Run services, GKE resources, Cloud SQL instances, staging buckets, experiments, and test agents after tutorials to avoid ongoing charges.

## Avoid this

- Starting before the project has billing, required APIs, authentication, IAM roles, region, staging bucket, and environment variables correctly configured.
- Assuming Colab behaves like local development; many notebooks require explicit Colab authentication, package-install runtime restarts, nest_asyncio, or asyncio.run for ADK async APIs.
- Using InMemorySessionService for production or scaled deployments, which loses state on shutdown and does not work reliably across multiple Cloud Run or GKE instances.
- Changing Memory Bank scope keys, expecting every conversation to create memories, or expecting non-blocking memory writes to be immediately retrievable.
- Serializing agents with non-pickleable state in __init__, local registry clients, MCPToolset objects, or missing deployment dependencies instead of using set_up, root_agent.py, ModuleAgent, or explicit requirements.
- Hardcoding Reddit credentials, API keys, access tokens, service account paths, or using unauthenticated Cloud Run settings as if they were production defaults.
- Ignoring preview, pre-GA, region, model-availability, Express Mode, streaming, cancellation, or SDK-update limitations called out in the notebooks.
- Forgetting cleanup, which can leave deployed agents, sandboxes, sessions, memories, buckets, clusters, repositories, experiments, or databases billing after the tutorial.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]]**
- Use a stable user_id scope to retrieve memories for a specific guest.
- Store the complete conversation in a session before generating memories.
- Use scope-based retrieval for complete profiles or small memory sets.
- Use similarity search for specific questions, many memories, fast targeted responses, or conversational context.
- Delete the Agent Engine and memories after the tutorial to avoid charges.

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]]**
- Use add_events_to_memory for production agents to stream recent events incrementally.
- Use add_session_to_memory at the end of a session when processing the whole session is acceptable.
- Provide both a memory tool on the Agent and a memory service on the Runner when using built-in ADK memory tools.
- Use callbacks to automate memory generation after turns.
- Use Agent Engine SDK generate with wait_for_completion when blocking memory generation is required.

**[[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]]**
- Use managed topics for common memory categories and custom topics for domain-specific memory extraction.
- Provide text context alongside file_data so multimodal memories are grounded in user intent.
- Scope generated memories with user_id.
- Use PreloadMemoryTool so relevant memories are fetched at the start of a conversation turn.
- Instruct the agent not to make up facts when memories are unavailable.

**[[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]]**
- Test the A2A agent locally with set_up before deploying to Agent Engine.
- Define an AgentSkill with id, name, description, tags, examples, input modes, and output modes.
- Use context_id as the Vertex session_id to preserve continuity across A2A interactions.
- Use VertexAiSessionService when GOOGLE_CLOUD_AGENT_ENGINE_ID is present and InMemorySessionService for local execution.
- Return final answers as A2A artifacts and update task state through TaskUpdater.

**[[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]]**
- Use bring-your-own-Dockerfile deployment with source_packages for custom Agent Runtime servers.
- Set GOOGLE_GENAI_USE_VERTEXAI to 1 for the deployed ADK agent environment.
- Use resource_limits and max_instances in Agent Runtime deployment config.
- Refresh google.auth credentials before making HTTP or WebSocket calls.
- Separate receive and send loops for bidirectional WebSocket handling.

**[[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]]**
- Stores project, model, model region, and location settings in config.json for the containerized agent.
- Uses a Dockerfile and requirements.txt to make the agent runtime reproducible.
- Wraps the ADK root_agent with agent_engines.AdkApp before exposing runtime endpoints.
- Defines both regular and streaming FastAPI endpoints for agent invocation.
- Uses agent_framework="google-adk" so the deployed agent can be used through the Google Cloud console playground.

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

---
_Back to [[Agents & ADK]] · [[Best Practices|Best Practices Map]]_
