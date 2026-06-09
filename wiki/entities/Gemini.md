---
type: entity
kind: model
tags:
  - entity
official_docs: "https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models"
used_by: 53
updated: 2026-06-09
---

# Gemini

> [!info] Google's flagship multimodal model family (text, image, audio, video, code) available via the Gemini API and Vertex AI.  ·  [Official docs](https://cloud.google.com/vertex-ai/generative-ai/docs/learn/models)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Embeddings & Vector Search]] · [[Audio & Speech]] · [[Multimodal Live API]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 53 notebooks

### Agents & ADK (24)
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]] — Builds a Vertex AI Memory Bank hotel concierge that stores and retrieves guest preferences across sessions.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]] — Customizes Vertex AI Memory Bank topics for a financial advisor assistant and compares default vs custom extraction.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-governance|Governance with Vertex AI Memory Bank]] — Builds a governed Vertex AI Memory Bank with TTL, topics, revision history, rollback, and cleanup.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]] — Build ADK agents that generate, retrieve, preload, and customize Agent Engine Memory Bank memories.
- [[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]] — Builds and deploys a multimodal ADK trip planner using Vertex AI Agent Engine Memory Bank.
- [[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]] — Builds, deploys, and queries an A2A Q&A agent on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]] — Builds and deploys Agent Runtime bidirectional streaming agents, including a Live API audio agent.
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
- [[agents-gemini-data-analytics-intro-gemini-data-analytics-http|Intro to Gemini Data Analytics]] — Shows REST-based Gemini Data Analytics agents over BigQuery, Looker, or Looker Studio data.
- [[agents-gemini-data-analytics-intro-gemini-data-analytics-sdk|Intro to Gemini Data Analytics]] — Shows how to create Gemini Data Analytics agents over BigQuery, Looker, or Looker Studio and chat with them.
- [[agents-gke-agents-with-memory-get-started-with-memory-for-adk-in-gke|Get started with Sessions and Memory Bank for ADK agents in Google Kubernetes Engine]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and GKE deployment.
- [[agents-managed-agents-managed-agents-world-cup-analysis|Managed Agents API - Analyzing the 2026 World Cup]] — Deploys a Managed Agents API World Cup analyst agent with GCS skills and multi-turn interactions.
- [[agents-skill-registry-intro-skill-registry|Intro to Skill Registry]] — Introduces Skill Registry for creating, ingesting, registering, and semantically retrieving agent skills.

### Audio (4)
- [[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]] — Shows Gemini 3.1 Flash TTS generation with voices, languages, speakers, and audio tags.
- [[audio-speech-getting-started-get-started-with-gemini-tts-voices|Get started with Gemini-TTS voices using Text-to-Speech]] — Synthesizes Gemini-TTS speech with Cloud Text-to-Speech and Agent Platform APIs.
- [[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]] — Generates a two-speaker podcast from a PDF using Gemini JSON output and Text-to-Speech MP3 synthesis.
- [[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]] — Generates a Gemini play script and narrates it with distinct Text-to-Speech voices per character.

### Embeddings & Vector Search (9)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.
- [[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]] — Generate BigQuery embeddings with Gemini and a deployed OSS E5 model.
- [[embeddings-embedding-similarity-visualization|Visualizing embedding similarity from text documents using t-SNE plots]] — Embeds 20 Newsgroups text with gemini-embedding-001 and visualizes similarity clusters using t-SNE.
- [[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]] — Builds sparse and hybrid Vector Search indexes for Google Merch Shop product search.
- [[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]] — Tunes text-embedding-005 for retrieval using synthetic Gemini queries and Document AI PDF chunks.
- [[embeddings-intro-multimodal-embeddings|Introduction to Gemini Multimodal Embeddings]] — Generates Gemini multimodal embeddings and applies them to search, similarity, PDFs, and RAG.
- [[embeddings-task-type-embedding|Using "task type" embeddings for improving RAG search quality]] — Shows how task-type embeddings improve RAG Q&A retrieval quality and MRR.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-infra-logs|Anomaly Detection of Infrastructure Logs using Gemini and BigQuery Vector Search]] — Detects HDFS log anomalies with Gemini summaries, text embeddings, and BigQuery Vector Search.
- [[embeddings-vector-search-2-intro|Introduction to Agent Platform Vector Search 2.0]] — Builds an e-commerce product search demo with Agent Platform Vector Search 2.0 and auto-embeddings.

### Gemini (16)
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
- [[gemini-agent-engine-tracing-agents-in-agent-engine|Debugging and Optimizing Agents: A Guide to Tracing in Agent Engine]] — Builds, deploys, and traces a Gemini LangChain agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-ag2-on-agent-engine|AG2 (formerly Autogen) Multi-Agents Example on Vertex AI Agent Engine]] — Builds and deploys an AG2 multi-agent research app to Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-google-maps-agent|Building and Deploying a Google Maps API Agent with Agent Engine]] — Builds, tests, deploys, and queries a Gemini Google Maps agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph|Building and Deploying a LangGraph Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, and deletes a Gemini LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph-rag-agent|Building a Multi-Agent RAG Application with LangGraph and Agent Engine]] — Builds and deploys a LangGraph multi-agent RAG app on Vertex AI Agent Engine with Cloud SQL vector stores.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
