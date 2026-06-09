---
type: entity
kind: service
tags:
  - entity
official_docs: "https://cloud.google.com/storage/docs"
used_by: 36
updated: 2026-06-09
---

# Cloud Storage

> [!info] Google Cloud's object storage (GCS). Used for model inputs/outputs, datasets, generated media, and grounding corpora.  ·  [Official docs](https://cloud.google.com/storage/docs)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Embeddings & Vector Search]] · [[Vision]] · [[Audio & Speech]] · [[Multimodal Live API]] · [[Evaluation]] · [[Tuning & Customization]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 36 notebooks

### Agents & ADK (14)
- [[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]] — Builds and deploys a multimodal ADK trip planner using Vertex AI Agent Engine Memory Bank.
- [[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]] — Builds, deploys, and queries an A2A Q&A agent on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-claude-with-adk-on-agent-engine|Claude with ADK on Vertex AI Agent Engine]] — Builds and deploys a Claude-powered ADK Reddit agent on Vertex AI Agent Engine with memory and tracing.
- [[agents-agent-engine-tutorial-deploy-your-first-adk-agent-on-agent-engine|Deploy your first agent to Vertex AI Agent Engine]] — Deploys ADK agents to Vertex AI Agent Engine with Express Mode, agent object, and inline source workflows.
- [[agents-agent-engine-tutorial-get-started-with-agent-engine-terraform-deployment|Get started with Agent Engine Terraform Deployment]] — Deploy Vertex AI Agent Engine agents with Terraform, cloudpickle packaging, and ADK tools.
- [[agents-agent-engine-tutorial-get-started-with-cloud-api-registry|Get started with Cloud API Registry on Vertex AI Agent Engine]] — Builds and deploys an ADK BigQuery data analyst agent using Cloud API Registry on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-get-started-with-code-execution|Get started with Code Execution on Vertex AI Agent Engine]] — Runs LLM-generated Python securely with Vertex AI Agent Engine Sandbox and ADK agents.
- [[agents-agent-engine-tutorial-get-started-with-live-api-on-agent-engine|Getting Started with Live API on Agent Engine]] — Deploys bidirectional streaming agents on Vertex AI Agent Engine using Gemini Live API audio and ADK tools.
- [[agents-agent-engine-tutorial-mcp-on-agent-engine|MCP on Vertex AI Agent Engine with custom installation scripts]] — Deploys a Reddit MCP tool agent to Vertex AI Agent Engine with custom install scripts.
- [[agents-agent-engine-tutorial-multi-agent-systems-on-vertexai-with-claude|Building multi-agent systems with Vertex AI and Claude]] — Builds a Vertex AI Agent Engine multi-agent market analysis system with Gemini, Claude, ADK, A2A, and MCP.
- [[agents-agent-engine-tutorial-multi-agent-systems-vertexai-llama-arize|Building Multi-Agent Systems with Vertex AI and Llama model]] — Builds a traced Vertex AI multi-agent trading analyst with Gemini, Llama, ADK, A2A, and MCP tools.
- [[agents-managed-agents-intro-managed-agents-curl|Intro to Managed Agents API on Agent Platform (cURL)]] — Shows how to manage and interact with Managed Agents on Agent Platform using REST and cURL.
- [[agents-managed-agents-intro-managed-agents-python|Intro to Managed Agents API on Agent Platform (Python)]] — Shows how to create, inspect, interact with, and delete Managed Agents with google-genai.
- [[agents-managed-agents-managed-agents-world-cup-analysis|Managed Agents API - Analyzing the 2026 World Cup]] — Deploys a Managed Agents API World Cup analyst agent with GCS skills and multi-turn interactions.

### Audio (3)
- [[audio-speech-getting-started-get-started-with-chirp-3-transcription|Get started with Chirp 3 Transcription]] — Uses Chirp 3 with Speech-to-Text V2 for sync, language-auto, diarized batch, and streaming transcription.
- [[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]] — Generates a two-speaker podcast from a PDF using Gemini JSON output and Text-to-Speech MP3 synthesis.
- [[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]] — Generates a Gemini play script and narrates it with distinct Text-to-Speech voices per character.

### Embeddings & Vector Search (9)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.
- [[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]] — Builds sparse and hybrid Vector Search indexes for Google Merch Shop product search.
- [[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]] — Builds text embeddings from Stack Overflow titles and serves semantic search with Vector Search.
- [[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]] — Tunes text-embedding-005 for retrieval using synthetic Gemini queries and Document AI PDF chunks.
- [[embeddings-intro-multimodal-embeddings|Introduction to Gemini Multimodal Embeddings]] — Generates Gemini multimodal embeddings and applies them to search, similarity, PDFs, and RAG.
- [[embeddings-large-embs-generation-for-vvs|Handling large-scale embedding generation for Agent Platform Vector Search]] — Generates large-scale text and image embeddings for Agent Platform Vector Search with throttling and checkpointing.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-infra-logs|Anomaly Detection of Infrastructure Logs using Gemini and BigQuery Vector Search]] — Detects HDFS log anomalies with Gemini summaries, text embeddings, and BigQuery Vector Search.
- [[embeddings-vector-search-2-quickstart|Vector Search 2.0 Public Preview Quickstart]] — Creates a Vector Search 2.0 movie collection with CRUD, filters, semantic search, and ANN indexes.
- [[embeddings-vector-search-quickstart|Agent Platform Vector Search Quickstart]] — Builds and queries a streaming-update Vector Search index from product embeddings.

### Gemini (10)
- [[gemini-agent-engine-evaluating-crewai-agent-engine-customized-template|Evaluate a CrewAI agent on Vertex AI Agent Engine (Customized template)]] — Evaluates a CrewAI Gemini agent on Vertex AI Agent Engine with tool, trajectory, and response metrics.
- [[gemini-agent-engine-evaluating-langchain-agent-engine-prebuilt-template|Evaluating a LangChain Agent on Vertex AI Agent Engine (Prebuilt template)]] — Deploys and evaluates a LangChain Gemini agent on Vertex AI Agent Engine using Gen AI Evaluation.
- [[gemini-agent-engine-evaluating-langgraph-agent-engine-customized-template|Evaluate a LangGraph agent on Vertex AI Agent Engine (Customized template)]] — Builds a Gemini LangGraph agent on Agent Engine and evaluates tools, trajectories, and responses.
- [[gemini-agent-engine-intro-agent-engine|Intro to Building and Deploying an Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, streams, customizes, and deletes a LangChain Gemini agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-langgraph-human-in-the-loop|Building and Deploying a Human-in-the-Loop LangGraph Application with Agent Engine on Vertex AI]] — Builds, tests, deploys, and resumes a human-in-the-loop LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tracing-agents-in-agent-engine|Debugging and Optimizing Agents: A Guide to Tracing in Agent Engine]] — Builds, deploys, and traces a Gemini LangChain agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-ag2-on-agent-engine|AG2 (formerly Autogen) Multi-Agents Example on Vertex AI Agent Engine]] — Builds and deploys an AG2 multi-agent research app to Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-google-maps-agent|Building and Deploying a Google Maps API Agent with Agent Engine]] — Builds, tests, deploys, and queries a Gemini Google Maps agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph|Building and Deploying a LangGraph Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, and deletes a Gemini LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph-rag-agent|Building a Multi-Agent RAG Application with LangGraph and Agent Engine]] — Builds and deploys a LangGraph multi-agent RAG app on Vertex AI Agent Engine with Cloud SQL vector stores.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
