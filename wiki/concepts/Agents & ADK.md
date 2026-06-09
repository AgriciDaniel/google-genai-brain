---
type: concept
tags:
  - concept
  - moc
notebooks: 72
updated: 2026-06-09
---

# Agents & ADK

> [!abstract] Agents & ADK on Google Cloud is the practice of building, testing, deploying, and operating tool-using generative AI agents with Google ADK and managed Google Cloud services. The material centers on Vertex AI Agent Engine/Agent Runtime, Agent Platform, Sessions, Memory Bank, A2A interoperability, MCP tools, managed agents, and evaluation workflows.

_Synthesized across 72 notebooks. See the source pages under **Notebooks** below for line-level grounding._

Engineers typically start by defining an agent's instruction, tools, model, session behavior, and deployment target, then test tools and the full agent locally before deploying. ADK agents are commonly wrapped with AdkApp, deployed to Vertex AI Agent Engine or Agent Runtime, and queried through SDK, HTTP, streaming, WebSocket, or A2A interfaces.

Long-running and production-like agents need managed state. Vertex AI Sessions preserve conversation history, Memory Bank extracts and retrieves meaningful long-term user facts, and scopes such as user_id keep memories isolated across customers or guests.

The broader ecosystem includes MCP and Cloud API Registry for external tools, Agent Engine Sandbox for code execution, A2A Agent Cards for agent-to-agent discovery, Managed Agents API for hosted custom agents, Skill Registry for reusable skills, and Gen AI Evaluation or tracing tools for measuring behavior before and after deployment.

## Canonical workflow

1. Configure the Google Cloud project, billing, required APIs, authentication, IAM roles, region, environment variables, and any Cloud Storage staging bucket.
2. Design the agent instruction, tools, model, memory and session scopes, guardrails, A2A skills, and deployment interface.
3. Test individual tools directly, then test the agent locally with Runner, InMemorySessionService, or the relevant framework executor before deployment.
4. Add managed services as needed: VertexAISessionService for durable sessions, VertexAiMemoryBankService or PreloadMemoryTool for long-term memory, sandbox execution for generated code, and tracing or evaluation hooks.
5. Package the deployable agent with root_agent.py, AdkApp, ModuleAgent, source_packages, requirements, Dockerfile, build_options, or Terraform artifacts as appropriate.
6. Deploy to Vertex AI Agent Engine, Agent Runtime, Cloud Run, GKE, Managed Agents, or Express Mode with explicit runtime dependencies and resource settings.
7. Query the deployed agent through SDKs, direct HTTP, streaming, WebSocket, or A2A, creating sessions or context_id values when continuity is required and polling long-running tasks to terminal states.
8. Inspect session events, traces, logs, artifacts, evaluation results, and memory retrieval behavior, then tune prompts, tools, thresholds, and cleanup all demo resources.

## Best practices

See **[[Agents & ADK - Best Practices]]** for the full distilled guide.

- Test tool functions directly before wiring them into an agent, and test the full agent locally before deploying to Agent Engine or Agent Runtime.
- Keep deployment constructors lightweight and pickle-able; move heavy initialization into set_up and use root_agent.py or ModuleAgent when local objects contain non-serializable MCP or registry state.
- Wrap ADK agents in AdkApp for Agent Engine deployment and list all runtime dependencies explicitly in requirements, build options, source packages, or container configuration.
- Store production session state outside the agent runtime with VertexAISessionService, especially for Cloud Run, GKE, or scaled deployments where in-memory state is unreliable.
- When using ADK memory tools, provide both the memory tool on the Agent and the memory_service on the Runner; provide a session_service on the Runner when using managed sessions.
- Scope Memory Bank data with stable keys such as user_id, use PreloadMemoryTool or semantic retrieval for relevant context, and use TTL, managed topics, and revision labels for governance.

## Key models & APIs

- gemini-2.5-flash, gemini-2.0-flash, gemini-2.0-flash-live-preview-04-09, gemini-live-2.5-flash-native-audio, gemini-3.5-flash, gemini-3.1-flash-lite, text-embedding-005, gemini-embedding-001, text-embedding-004, claude-sonnet-4@20250514, vertex_ai/claude-sonnet-4-5@20250929, vertex_ai/meta/llama-3.3-70b-instruct-maas, antigravity-preview-05-2026, Vertex AI Agent Engine, Vertex AI Agent Runtime, Agent Platform API, Managed Agents API, Google ADK / google-adk, agent_engines.AdkApp, VertexAISessionService, VertexAiMemoryBankService, PreloadMemoryTool, Agent Engine Sandbox, AgentEngineSandboxCodeExecutor, BuiltInCodeExecutor, A2A SDK, DataA2AService, A2A Agent Cards, MCPToolset, Cloud API Registry, Skill Registry, Gemini Data Analytics, BigQuery, Cloud SQL for PostgreSQL vector stores, Vertex AI Vector Search, Cloud Run, Google Kubernetes Engine, Cloud Storage staging buckets, Gen AI Evaluation, Phoenix/OpenInference tracing

## Notebooks (72)

### Agents & ADK (25)
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]] — Builds a Vertex AI Memory Bank hotel concierge that stores and retrieves guest preferences across sessions.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-governance|Governance with Vertex AI Memory Bank]] — Builds a governed Vertex AI Memory Bank with TTL, topics, revision history, rollback, and cleanup.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]] — Build ADK agents that generate, retrieve, preload, and customize Agent Engine Memory Bank memories.
- [[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]] — Builds and deploys a multimodal ADK trip planner using Vertex AI Agent Engine Memory Bank.
- [[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]] — Builds, deploys, and queries an A2A Q&A agent on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]] — Builds and deploys Agent Runtime bidirectional streaming agents, including a Live API audio agent.
- [[agents-agent-engine-tutorial-claude-with-adk-on-agent-engine|Claude with ADK on Vertex AI Agent Engine]] — Builds and deploys a Claude-powered ADK Reddit agent on Vertex AI Agent Engine with memory and tracing.
- [[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]] — Deploys a BYOC ADK weather agent to Agent Runtime and queries it through the Vertex AI API.
- [[agents-agent-engine-tutorial-deploy-your-first-adk-agent-on-agent-engine|Deploy your first agent to Vertex AI Agent Engine]] — Deploys ADK agents to Vertex AI Agent Engine with Express Mode, agent object, and inline source workflows.
- [[agents-agent-engine-tutorial-get-started-with-agent-engine-terraform-deployment|Get started with Agent Engine Terraform Deployment]] — Deploy Vertex AI Agent Engine agents with Terraform, cloudpickle packaging, and ADK tools.
- [[agents-agent-engine-tutorial-get-started-with-cloud-api-registry|Get started with Cloud API Registry on Vertex AI Agent Engine]] — Builds and deploys an ADK BigQuery data analyst agent using Cloud API Registry on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-get-started-with-code-execution|Get started with Code Execution on Vertex AI Agent Engine]] — Runs LLM-generated Python securely with Vertex AI Agent Engine Sandbox and ADK agents.
- [[agents-agent-engine-tutorial-get-started-with-live-api-on-agent-engine|Getting Started with Live API on Agent Engine]] — Deploys bidirectional streaming agents on Vertex AI Agent Engine using Gemini Live API audio and ADK tools.
- [[agents-agent-engine-tutorial-mcp-on-agent-engine|MCP on Vertex AI Agent Engine with custom installation scripts]] — Deploys a Reddit MCP tool agent to Vertex AI Agent Engine with custom install scripts.
- [[agents-agent-engine-tutorial-multi-agent-systems-on-vertexai-with-claude|Building multi-agent systems with Vertex AI and Claude]] — Builds a Vertex AI Agent Engine multi-agent market analysis system with Gemini, Claude, ADK, A2A, and MCP.
- [[agents-agent-engine-tutorial-multi-agent-systems-vertexai-llama-arize|Building Multi-Agent Systems with Vertex AI and Llama model]] — Builds a traced Vertex AI multi-agent trading analyst with Gemini, Llama, ADK, A2A, and MCP tools.
- [[agents-cloud-run-agents-with-memory-get-started-with-memory-for-adk-in-cloud-run|Get started with Sessions and Memory Bank for ADK agents in Cloud Run]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and Cloud Run deployment.
- [[agents-gemini-data-analytics-a2a-http-sample|Gemini Data Analytics: A2A HTTP API Sample]] — Calls Gemini Data Analytics DataA2AService over HTTP for agent cards, messages, artifacts, and cancellation.
- [[agents-gemini-data-analytics-a2a-sdk-sample|Gemini Data Analytics: A2A SDK API Sample]] — Uses the A2A Python SDK to send synchronous-style requests to Gemini Data Analytics.
- [[agents-gemini-data-analytics-intro-gemini-data-analytics-sdk|Intro to Gemini Data Analytics]] — Shows how to create Gemini Data Analytics agents over BigQuery, Looker, or Looker Studio and chat with them.
- [[agents-gke-agents-with-memory-get-started-with-memory-for-adk-in-gke|Get started with Sessions and Memory Bank for ADK agents in Google Kubernetes Engine]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and GKE deployment.
- [[agents-managed-agents-intro-managed-agents-curl|Intro to Managed Agents API on Agent Platform (cURL)]] — Shows how to manage and interact with Managed Agents on Agent Platform using REST and cURL.
- [[agents-managed-agents-intro-managed-agents-python|Intro to Managed Agents API on Agent Platform (Python)]] — Shows how to create, inspect, interact with, and delete Managed Agents with google-genai.
- [[agents-managed-agents-managed-agents-world-cup-analysis|Managed Agents API - Analyzing the 2026 World Cup]] — Deploys a Managed Agents API World Cup analyst agent with GCS skills and multi-turn interactions.
- [[agents-skill-registry-intro-skill-registry|Intro to Skill Registry]] — Introduces Skill Registry for creating, ingesting, registering, and semantically retrieving agent skills.

### Embeddings & Vector Search (1)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.

### Gemini (37)
- [[gemini-agent-engine-agent-engine-express-mode|Vertex AI Agent Engine in Express Mode]] — Build, test, deploy, and query a Gemini ADK currency agent on Vertex AI Agent Engine Express Mode.
- [[gemini-agent-engine-evaluating-crewai-agent-engine-customized-template|Evaluate a CrewAI agent on Vertex AI Agent Engine (Customized template)]] — Evaluates a CrewAI Gemini agent on Vertex AI Agent Engine with tool, trajectory, and response metrics.
- [[gemini-agent-engine-evaluating-langchain-agent-engine-prebuilt-template|Evaluating a LangChain Agent on Vertex AI Agent Engine (Prebuilt template)]] — Deploys and evaluates a LangChain Gemini agent on Vertex AI Agent Engine using Gen AI Evaluation.
- [[gemini-agent-engine-evaluating-langgraph-agent-engine-customized-template|Evaluate a LangGraph agent on Vertex AI Agent Engine (Customized template)]] — Builds a Gemini LangGraph agent on Agent Engine and evaluates tools, trajectories, and responses.
- [[gemini-agent-engine-intro-agent-engine|Intro to Building and Deploying an Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, streams, customizes, and deletes a LangChain Gemini agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-langchain-vertex-ai-session-service|Persisting LangChain History with Vertex AI Session Service]] — Persists LangChain chat and tool history in Vertex AI Agent Engine Session Service.
- [[gemini-agent-engine-langgraph-human-in-the-loop|Building and Deploying a Human-in-the-Loop LangGraph Application with Agent Engine on Vertex AI]] — Builds, tests, deploys, and resumes a human-in-the-loop LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-memory-get-started-with-memory-bank-adk|Get started with Vertex AI Memory Bank - ADK]] — Builds an ADK agent with Vertex AI Memory Bank for long-term user memory across sessions.
- [[gemini-agent-engine-memory-get-started-with-memory-bank-crewai|Get started with Vertex AI Memory Bank - CrewAI]] — Integrates Vertex AI Memory Bank with CrewAI agents for persistent long-term conversational memory.
- [[gemini-agent-engine-memory-get-started-with-memory-bank-langgraph|Get started with Vertex AI Memory Bank - LangGraph]] — Builds a LangGraph chatbot with Vertex AI Memory Bank for long-term personalized memory.
- [[gemini-agent-engine-tutorial-ag2-on-agent-engine|AG2 (formerly Autogen) Multi-Agents Example on Vertex AI Agent Engine]] — Builds and deploys an AG2 multi-agent research app to Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph|Building and Deploying a LangGraph Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, and deletes a Gemini LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph-rag-agent|Building a Multi-Agent RAG Application with LangGraph and Agent Engine]] — Builds and deploys a LangGraph multi-agent RAG app on Vertex AI Agent Engine with Cloud SQL vector stores.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-guardrail-classifier|Guardrail Classifier Agent]] — Builds a LangGraph guardrail classifier agent for Cymbal retail chat using Gemini on Vertex AI.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-semantic-router|Semantic Router Agent]] — Builds a LangGraph semantic router that sends retail queries to mocked Gemini expert assistants.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-task-planner|Task Planner Agent]] — Builds a LangGraph task-planner agent that plans, searches with Gemini, reflects, and responds.
- [[gemini-agents-genai-experience-concierge-langgraph-demo-backend-notebooks-langgraph-agent|Constructing a LangGraphAgent]] — Wraps a simple LangGraph StateGraph in LangGraphAgent and tests stateful/stateless streaming.
- [[gemini-agents-genai-experience-concierge-langgraph-demo-backend-notebooks-langgraph-remote-agent|Query a Remote LangGraph Agent Server]] — Queries a local or Cloud Run LangGraph RemoteGraph agent and displays streamed agent outputs and state.
- [[gemini-computer-use-intro-computer-use|Intro to Computer Use with Gemini]] — Builds a Gemini Computer Use browser agent loop with Playwright and screenshots.
- [[gemini-deep-research-intro-deep-research|Introduction to Gemini Deep Research Agent]] — Shows how to run Gemini Deep Research Agent with streaming, multimodal input/output, and grounding tools.
- [[gemini-evaluation-create-agent-and-run-evaluation|Create & Deploy Agent and Run Gen AI Agent Evaluation]] — Creates, deploys, runs, and evaluates an ecommerce ADK agent on Vertex AI Agent Engine.
- [[gemini-evaluation-create-genai-agent-evaluation|Create a Gen AI Agent Evaluation for a Deployed Agent]] — Runs inference and creates a persisted Gen AI Agent Evaluation for a deployed Vertex AI agent.
- [[gemini-evaluation-evaltask-approach-evaluate-agent-final-answer-with-custom-parsing|Evaluate agent final answer with custom parsing]] — Evaluates agent final answers using Vertex AI EvalTask with a custom JSON parser for autorater output.
- [[gemini-evaluation-evaltask-approach-evaluating-crewai-agent|Evaluating Agents - Evaluate a CrewAI agent with Vertex AI Gen AI Evaluation Service]] — Evaluates a CrewAI product agent with Vertex AI Gen AI Evaluation metrics and BYOD evaluation data.
- [[gemini-evaluation-evaltask-approach-evaluating-langgraph-agent|Evaluating Agents - Evaluate a LangGraph agent with Vertex AI Gen AI Evaluation Service]] — Evaluates a LangGraph Gemini agent with Vertex AI Gen AI Evaluation metrics and BYOD data.
- [[gemini-evaluation-evaluating-adk-agent|Evaluate your ADK agent using Vertex AI Gen AI Evaluation service]] — Evaluates an ADK product research agent with Vertex AI Gen AI Evaluation metrics.
- [[gemini-evaluation-multi-agent-evals-with-arize-and-crewai|Overview]] — Evaluates a CrewAI research crew with Phoenix tracing and Vertex AI trajectory metrics.
- [[gemini-evaluation-multi-turn-agent-evaluation-with-user-simulation-metric-registration-auto-loss-analysis|Gen AI Eval - Multi-turn Agent Eval, User Simulation, Metric Registration, Auto-Loss Analysis]] — Evaluates ADK travel agents with Vertex Gen AI Eval multi-turn simulation, custom metrics, and loss analysis.
- [[gemini-evaluation-view-genai-agent-evaluation-run|View Gen AI Agent Evaluation Run Results]] — Retrieves a Vertex AI Gen AI evaluation run and displays its embedded report.
- [[gemini-mcp-intro-to-mcp|Intro to Model Context Protocol (MCP) integration with Vertex AI]] — Shows how to connect Gemini on Vertex AI to custom and prebuilt MCP servers.
- [[gemini-orchestration-intro-langgraph-gemini|From API to Report: Building a Currency Analysis Agent with LangGraph and Gemini]] — Builds a LangGraph currency analysis agent using Gemini on Vertex AI and an exchange-rate API.
- [[gemini-orchestration-langgraph-gemini-podcast|Build Your Own AI Podcasting Agent with LangGraph, Gemini, and Chirp 3]] — Builds a LangGraph podcast agent using Gemini research loops and Chirp 3 text-to-speech audio.
- [[gemini-orchestration-llamaindex-workflows|LlamaIndex RAG Workflows using Gemini and Firestore]] — Builds a LlamaIndex RAG workflow with Gemini, Vertex embeddings, and Firestore storage.
- [[gemini-use-cases-graphrag-agentic-graph-rag-neo4j|🛡️ Agentic GraphRAG: Cybersecurity Threat Intelligence]] — Builds and deploys an ADK GraphRAG threat-intel agent using Neo4j and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-graph-rag-spanner-sdk-adk|GraphRAG on Google Cloud With Spanner and Vertex AI Agent Engine]] — Builds a GraphRAG Q&A agent with Spanner Graph, Gemini, ADK, and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-tourism-agentic-graph-rag-neo4j|🌿 Eco-Nomad Swarm: 100% Real-Data Sustainable Travel Orchestration]] — Builds a Vertex AI ADK travel swarm using Neo4j GraphRAG and live APIs for sustainable trip briefs.

### Open Models (4)
- [[open-models-agents-qwen3-adk-vertexai|Building an ADK agent using QWEN 3 on Vertex AI]] — Builds and deploys an ADK weather agent using Qwen3 on Vertex AI and Agent Engine.
- [[open-models-serving-cloud-run-ollama-qwen3-inference|Running Qwen 3 with Ollama in Cloud Run for Agents]] — Deploys Qwen3:8b with Ollama on GPU Cloud Run and uses it as an ADK agent model.
- [[open-models-serving-vertex-ai-ollama-gemma2-rag-agent|Running a Gemma 2-based agentic RAG with Ollama on Vertex AI and LangGraph]] — Deploys a Gemma 2 Ollama container on Vertex AI and uses it in a LangGraph SQL RAG agent.
- [[open-models-use-cases-vertex-ai-deepseek-smolagents|Build and deploy a Hugging Face smolagent using DeepSeek-r1 on Vertex AI]] — Deploys DeepSeek R1 Distill Qwen 7B on Vertex AI and wraps it in a smolagents math verifier agent.

### Vertex AI Search (4)
- [[search-gemini-enterprise-gemini-enterprise-prompt-management|Gemini Enterprise custom agent with prompt management]] — Builds a Gemini Enterprise ADK SQL agent using Vertex AI Prompt Management and schema file context.
- [[search-gemini-enterprise-gemini-enterprise-session|Gemini Enterprise custom agent with Vertex AI session]] — Builds a Gemini Enterprise travel agent using ADK sub-agents and persistent Vertex AI sessions.
- [[search-gemini-enterprise-mcp-with-gemini-enterprise|MCP Server with Gemini Enterprise]] — Builds an MCP HR leave tool on Cloud Run, connects it to an ADK Gemini agent, and registers it with Gemini Enterprise.
- [[search-gemini-enterprise-oss-model-with-gemini-enterprise|Open Source Models (Gemma) as a agent with Gemini Enterprise]] — Deploys Gemma on Cloud Run, wraps it with ADK, deploys to Agent Engine, and registers it in Gemini Enterprise.

### Workshops (1)
- [[workshops-ai-agents-ai-agents-for-engineers|AI Agents for Engineers (Evolution of AI Agents)]] — Compares zero-shot, LangChain, and LangGraph essay generation with Gemini and Tavily search.

## Related concepts

- [[Agent Engine]] · [[Function Calling & Tools]] · [[Evaluation]] · [[RAG & Grounding]] · [[Applied Use Cases]] · [[MLOps & Deployment]] · [[Open & Partner Models]] · [[Embeddings & Vector Search]]

---
_Part of the [[index|Generative AI Google Brain]] · [[Agents & ADK - Best Practices]]_
