---
type: best-practices
concept: Agent Engine
tags:
  - best-practices
notebooks: 7
updated: 2026-06-09
---

# Agent Engine — Best Practices

> [!tip] Distilled from 7 notebooks tagged [[Agent Engine]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Test tools directly before wiring them into an agent, and test the full agent locally before deploying to Agent Engine.
- Keep deployable agent objects serializable: keep __init__ lightweight and pickle-able, move heavy initialization to set_up, and use lazy initialization when executors or tools have non-pickleable state.
- Wrap ADK agents with AdkApp for Agent Engine deployment and provide session_service, memory_service, and memory tools on the Runner or Agent when using managed state.
- Use stable scopes such as user_id for Memory Bank so memories are isolated per user, client, or domain entity.
- Generate memories from complete sessions or recent events, then retrieve them with scope-based lookup for small profiles or semantic search/top_k for targeted recall.
- Use custom Memory Bank topics only after establishing a default baseline; keep topics focused, provide detailed descriptions with exclusions, and use realistic few-shot examples.
- Persist complete message payloads and session events rather than plain text when frameworks need to reconstruct tool calls, intermediate steps, or conversation history.
- Declare deployment dependencies explicitly through requirements, source packages, build_options, Dockerfiles, or Terraform artifacts so remote Agent Engine containers match the local environment.
- Use Cloud Storage staging buckets and source-based or inline deployments for reproducible builds, CI/CD, and infrastructure-as-code workflows.
- Pass project settings, model settings, credentials, and external API secrets through environment variables or secret-backed deployment mechanisms instead of hardcoding them.
- For generated or untrusted code, use Agent Engine Sandbox or AgentEngineSandboxCodeExecutor instead of running code on the host system.
- Enable tracing, inspect Cloud Trace or OpenInference spans, and convert traces to structured data when debugging tool use, latency, or execution paths.
- Evaluate agents with datasets that include prompts, responses, intermediate events, predicted trajectories, and reference trajectories; start with tool selection before full trajectory and response metrics.
- For A2A agents, define complete Agent Cards and AgentSkill metadata, use context_id/session_id for continuity, update task state with TaskUpdater, and poll until completed or failed before reading artifacts.
- Clean up deployed agents, sandboxes, experiments, staging buckets, Agent Engine resources, GKE/Cloud Run/Cloud SQL resources, and Memory Bank data after tutorials or experiments.

## Avoid this

- Deploying before local validation often hides simple tool, prompt, packaging, or session bugs behind long-running Agent Engine builds.
- Forgetting to enable required APIs, configure billing, set PROJECT_ID/LOCATION, authenticate, or grant service account IAM roles blocks deployment and tool access.
- Using InMemorySessionService in production or scaled Cloud Run/GKE deployments loses state when processes restart or multiple instances serve requests.
- Changing Memory Bank scope keys or user_id values makes prior memories invisible, and not every conversation produces a memory because Memory Bank stores extracted meaningful facts rather than raw dialogue.
- Assuming wait_for_completion or add_events_to_memory behavior is always immediate is unsafe: blocking generation can slow notebooks, while non-blocking generation may not make memories available right away.
- Putting non-pickleable MCP toolsets, local state, or heavy runtime objects into deployable agents causes serialization issues; root_agent.py, ModuleAgent, set_up, and lazy initialization are common fixes.
- Omitting runtime requirements, source packages, custom installation scripts, or staging bucket permissions causes remote agents to fail even when local notebooks work.
- Ignoring region, preview, and model-availability constraints leads to mismatches: many notebooks default to us-central1, some use global or europe-west1, and preview APIs or Live API endpoints have special requirements.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]]**
- Use a stable user_id scope to retrieve memories for a specific guest.
- Store the complete conversation in a session before generating memories.
- Use scope-based retrieval for complete profiles or small memory sets.
- Use similarity search for specific questions, many memories, fast targeted responses, or conversational context.
- Delete the Agent Engine and memories after the tutorial to avoid charges.

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]]**
- Create a baseline with default managed topics before adding custom topics.
- Use the same conversation for default and custom engines to make the comparison apples-to-apples.
- Keep custom topics focused on separate domain dimensions to reduce overlap and improve precision.
- Write detailed topic descriptions with examples and exclusions for what belongs in other topics.
- Use realistic few-shot conversations that show the desired memory extraction style.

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

---
_Back to [[Agent Engine]] · [[Best Practices|Best Practices Map]]_
