---
type: entity
kind: platform
tags:
  - entity
official_docs: "https://cloud.google.com/vertex-ai/generative-ai/docs"
used_by: 283
updated: 2026-06-09
---

# Vertex AI

> [!info] Google Cloud's unified machine learning and generative AI platform. Hosts Gemini, Imagen, Veo, embeddings, tuning, evaluation, and deployment under one API surface.  ·  [Official docs](https://cloud.google.com/vertex-ai/generative-ai/docs)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Vertex AI Search]] · [[Embeddings & Vector Search]] · [[Vision]] · [[Audio & Speech]] · [[Multimodal Live API]] · [[Image & Video Generation]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[Responsible AI]] · [[Translation]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 283 notebooks

### Agents & ADK (23)
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]] — Builds a Vertex AI Memory Bank hotel concierge that stores and retrieves guest preferences across sessions.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]] — Customizes Vertex AI Memory Bank topics for a financial advisor assistant and compares default vs custom extraction.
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
- [[agents-gke-agents-with-memory-get-started-with-memory-for-adk-in-gke|Get started with Sessions and Memory Bank for ADK agents in Google Kubernetes Engine]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and GKE deployment.
- [[agents-managed-agents-intro-managed-agents-curl|Intro to Managed Agents API on Agent Platform (cURL)]] — Shows how to manage and interact with Managed Agents on Agent Platform using REST and cURL.
- [[agents-managed-agents-intro-managed-agents-python|Intro to Managed Agents API on Agent Platform (Python)]] — Shows how to create, inspect, interact with, and delete Managed Agents with google-genai.
- [[agents-managed-agents-managed-agents-world-cup-analysis|Managed Agents API - Analyzing the 2026 World Cup]] — Deploys a Managed Agents API World Cup analyst agent with GCS skills and multi-turn interactions.
- [[agents-skill-registry-intro-skill-registry|Intro to Skill Registry]] — Introduces Skill Registry for creating, ingesting, registering, and semantically retrieving agent skills.

### Audio (4)
- [[audio-music-getting-started-lyria2-music-generation|Lyria 2 Music Generation]] — Generates 30-second 48 kHz WAV music clips from text prompts with Lyria 2 on Vertex AI.
- [[audio-speech-getting-started-get-started-with-chirp-3-hd-voices|Get started with Chirp 3 HD voices using Text-to-Speech]] — Synthesizes Chirp 3 HD Text-to-Speech audio with online and streaming requests.
- [[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]] — Generates a two-speaker podcast from a PDF using Gemini JSON output and Text-to-Speech MP3 synthesis.
- [[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]] — Generates a Gemini play script and narrates it with distinct Text-to-Speech voices per character.

### Embeddings & Vector Search (14)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.
- [[embeddings-bigquery-import|Import from BigQuery into Vector Search]] — Imports BigQuery embedding rows into a Vertex AI Vector Search index using the import REST API.
- [[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]] — Generate BigQuery embeddings with Gemini and a deployed OSS E5 model.
- [[embeddings-embedding-similarity-visualization|Visualizing embedding similarity from text documents using t-SNE plots]] — Embeds 20 Newsgroups text with gemini-embedding-001 and visualizes similarity clusters using t-SNE.
- [[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]] — Builds text embeddings from Stack Overflow titles and serves semantic search with Vector Search.
- [[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]] — Tunes text-embedding-005 for retrieval using synthetic Gemini queries and Document AI PDF chunks.
- [[embeddings-intro-multimodal-embeddings|Introduction to Gemini Multimodal Embeddings]] — Generates Gemini multimodal embeddings and applies them to search, similarity, PDFs, and RAG.
- [[embeddings-large-embs-generation-for-vvs|Handling large-scale embedding generation for Agent Platform Vector Search]] — Generates large-scale text and image embeddings for Agent Platform Vector Search with throttling and checkpointing.
- [[embeddings-task-type-embedding|Using "task type" embeddings for improving RAG search quality]] — Shows how task-type embeddings improve RAG Q&A retrieval quality and MRR.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-audit-logs|Log Anomaly Detection & Investigation with Text Embeddings + BigQuery Vector Search]] — Detects audit log anomalies using text-embedding-005 embeddings and BigQuery VECTOR_SEARCH.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-infra-logs|Anomaly Detection of Infrastructure Logs using Gemini and BigQuery Vector Search]] — Detects HDFS log anomalies with Gemini summaries, text embeddings, and BigQuery Vector Search.
- [[embeddings-vector-search-2-intro|Introduction to Agent Platform Vector Search 2.0]] — Builds an e-commerce product search demo with Agent Platform Vector Search 2.0 and auto-embeddings.
- [[embeddings-vector-search-2-quickstart|Vector Search 2.0 Public Preview Quickstart]] — Creates a Vector Search 2.0 movie collection with CRUD, filters, semantic search, and ANN indexes.
- [[embeddings-vector-search-quickstart|Agent Platform Vector Search Quickstart]] — Builds and queries a streaming-update Vector Search index from product embeddings.

### Gemini (199)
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
- [[gemini-agent-engine-tutorial-mcp-toolbox-for-databases|Deploying an Agent with Agent Engine and MCP Toolbox for Databases]] — Deploys a Gemini hotel-booking agent on Agent Engine using Cloud SQL, Cloud Run Toolbox, and LangGraph.
- [[gemini-agent-engine-tutorial-vertex-ai-search-rag-agent|Building a Conversational Search Agent with Agent Engine and RAG on Vertex AI Search]] — Builds and deploys a Gemini movie-search RAG agent with LangChain, Agent Engine, and Vertex AI Search.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-guardrail-classifier|Guardrail Classifier Agent]] — Builds a LangGraph guardrail classifier agent for Cymbal retail chat using Gemini on Vertex AI.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-semantic-router|Semantic Router Agent]] — Builds a LangGraph semantic router that sends retail queries to mocked Gemini expert assistants.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-task-planner|Task Planner Agent]] — Builds a LangGraph task-planner agent that plans, searches with Gemini, reflects, and responds.
- [[gemini-batch-prediction-monitor-batch-prediction-gemini-api|Monitor batch prediction with Gemini API]] — Orchestrates and monitors Gemini batch predictions with Vertex AI Pipelines and BigQuery output.
- [[gemini-chat-completions-intro-chat-completions-api|Using OpenAI libraries with Gemini on Vertex AI]] — Calls Gemini on Vertex AI through OpenAI Chat Completions with streaming, tools, schemas, caching, and safety.
- [[gemini-code-execution-intro-agentic-vision|Intro to Gemini Agentic Vision]] — Uses Gemini code execution for agentic vision tasks: zooming, plotting, and image annotation.
- [[gemini-code-execution-intro-code-execution|Intro to Generating and Executing Python Code with Gemini 3]] — Uses Gemini 3.5 Flash code execution to generate, run, inspect, and stream Python results via Vertex AI.
- [[gemini-computer-use-intro-computer-use|Intro to Computer Use with Gemini]] — Builds a Gemini Computer Use browser agent loop with Playwright and screenshots.
- [[gemini-context-caching-intro-context-caching|Intro to Context Caching with the Gemini API]] — Shows implicit and explicit context caching for Gemini in Vertex AI with the Google Gen AI SDK.
- [[gemini-controlled-generation-intro-controlled-generation|Intro to Structured Output with the Gemini API]] — Shows how to make Gemini 2.5 Flash return JSON, enums, and schema-constrained multimodal outputs.
- [[gemini-deep-research-intro-deep-research|Introduction to Gemini Deep Research Agent]] — Shows how to run Gemini Deep Research Agent with streaming, multimodal input/output, and grounding tools.
- [[gemini-evaluation-create-agent-and-run-evaluation|Create & Deploy Agent and Run Gen AI Agent Evaluation]] — Creates, deploys, runs, and evaluates an ecommerce ADK agent on Vertex AI Agent Engine.
- [[gemini-evaluation-create-genai-agent-evaluation|Create a Gen AI Agent Evaluation for a Deployed Agent]] — Runs inference and creates a persisted Gen AI Agent Evaluation for a deployed Vertex AI agent.
- [[gemini-evaluation-evaltask-approach-bring-your-own-autorater-with-custom-metric|Bring-Your-Own-Autorater using CustomMetric]] — Evaluates Gemini prompts with a client-side CustomMetric and a BYO Gemini autorater.
- [[gemini-evaluation-evaltask-approach-bring-your-own-computation-based-metric|Bring your own computation-based CustomMetric]] — Evaluates Gemini outputs with locally defined computation-based Vertex AI CustomMetric functions.
- [[gemini-evaluation-evaltask-approach-compare-and-migrate-from-palm-to-gemini|Migrate from PaLM to Gemini model]] — Compares PaLM text-bison and gemini-2.5-flash with Vertex AI EvalTask for summarization migration.
- [[gemini-evaluation-evaltask-approach-compare-generative-ai-models|Compare Generative AI Models]] — Evaluates Gemini models on summarization with Vertex AI Gen AI Evaluation Service.
- [[gemini-evaluation-evaltask-approach-customize-model-based-metrics|Customize Model-based Metrics to Evaluate a Gen AI model]] — Shows how to customize Vertex AI Gen AI Evaluation model-based metrics for Gemini summarization outputs.
- [[gemini-evaluation-evaltask-approach-enhancing-quality-and-explainability-with-eval|Enhancing quality and explainability with Vertex AI Evaluation]] — Ranks Gemini answers with Vertex AI pairwise and pointwise evaluation explanations.
- [[gemini-evaluation-evaltask-approach-evaluate-agent-final-answer-with-custom-parsing|Evaluate agent final answer with custom parsing]] — Evaluates agent final answers using Vertex AI EvalTask with a custom JSON parser for autorater output.
- [[gemini-evaluation-evaltask-approach-evaluate-autorater|Evaluate your autorater with meta-evaluation]] — Meta-evaluates Gemini autoraters on RewardBench with agreement and correlation metrics.
- [[gemini-evaluation-evaltask-approach-evaluate-gemini-tool-use|Evaluate Generative Model Tool Use]] — Evaluates Gemini function calling and saved tool-call predictions with Vertex AI EvalTask metrics.
- [[gemini-evaluation-evaltask-approach-evaluate-groundedness-with-custom-parsing|Evaluate groundedness with custom parsing]] — Evaluates Gemini response groundedness with Vertex AI EvalTask and custom JSON parsing.
- [[gemini-evaluation-evaltask-approach-evaluate-images-with-gecko|Evaluate images with Gecko]] — Evaluates prompt-image alignment with Gecko-style rubric generation and VQA validation in Vertex AI.
- [[gemini-evaluation-evaltask-approach-evaluate-langchain-chains|Evaluate LangChain]] — Evaluates a LangChain recipe chatbot with Vertex AI Rapid Evaluation and custom Gemini-based metrics.
- [[gemini-evaluation-evaltask-approach-evaluate-multimodal-task-image|Evaluating multimodal task]] — Evaluates image-grounded car damage labels with Vertex AI EvalTask and a Gemini custom autorater.
- [[gemini-evaluation-evaltask-approach-evaluate-rag-batch-pipeline|Evaluate generated answers from Retrieval-Augmented Generation (RAG) using Rapid Evaluation and Dataflow ML with Vertex AI pipelines]] — Builds a Vertex AI Pipeline to batch-evaluate RAG Q&A outputs with Rapid Eval API and Dataflow ML.
- [[gemini-evaluation-evaltask-approach-evaluate-rag-gen-ai-evaluation-service-sdk|Evaluate Generated Answers from Retrieval-Augmented Generation (RAG) for Question Answering with Gen AI Evaluation Service SDK]] — Evaluates BYO RAG QA answers with Vertex AI Gen AI Evaluation, custom metrics, and result visualizations.
- [[gemini-evaluation-evaltask-approach-evaluate-translation|Evaluate a Translation Model]] — Evaluates stored translation responses with Vertex AI EvalTask using BLEU, COMET, and MetricX.
- [[gemini-evaluation-evaltask-approach-evaluate-videos-with-gecko|Evaluate videos with Gecko]] — Uses Vertex AI evaluation to run Gecko-style rubric generation and video validation.
- [[gemini-evaluation-evaltask-approach-evaluating-crewai-agent|Evaluating Agents - Evaluate a CrewAI agent with Vertex AI Gen AI Evaluation Service]] — Evaluates a CrewAI product agent with Vertex AI Gen AI Evaluation metrics and BYOD evaluation data.
- [[gemini-evaluation-evaltask-approach-evaluating-langgraph-agent|Evaluating Agents - Evaluate a LangGraph agent with Vertex AI Gen AI Evaluation Service]] — Evaluates a LangGraph Gemini agent with Vertex AI Gen AI Evaluation metrics and BYOD data.
- [[gemini-evaluation-evaltask-approach-evaluating-prompts-at-scale-with-gemini-batch-prediction-api|Evaluating prompts at scale with Gemini Batch Prediction API]] — Evaluates Gemini image-classification prompts at scale with Batch Prediction and BigQuery.
- [[gemini-evaluation-evaltask-approach-intro-batch-evaluation|Intro to Batch Evaluations with the Gemini API]] — Runs asynchronous batch evaluation of Gemini responses with Vertex AI and Cloud Storage.
- [[gemini-evaluation-evaltask-approach-intro-to-gen-ai-evaluation-service-sdk|Getting Started with Vertex AI Python SDK for Gen AI Evaluation Service]] — Defines a custom pointwise metric and evaluates stored LLM responses with Vertex AI Gen AI Evaluation Service.
- [[gemini-evaluation-evaltask-approach-migration-guide-preview-to-ga-sdk|Gen AI Evaluation Service SDK Preview-to-GA Migration Guide]] — Migrates Vertex AI Gen AI Evaluation SDK preview patterns to GA EvalTask, pointwise, and pairwise metrics.
- [[gemini-evaluation-evaltask-approach-multimodal-text-quality-rubric-evaluation|Rubric evaluation - Multimodal and Custom metric for text quality]] — Evaluates multimodal car-damage responses and text summaries with Vertex AI rubric-based metrics
- [[gemini-evaluation-evaltask-approach-prompt-engineering-gen-ai-evaluation-service-sdk|Evaluate and Optimize Prompt Template Design for Better Results]] — Compares Gemini prompt templates using Vertex AI EvalTask metrics to choose the best summarization prompt.
- [[gemini-evaluation-evaltask-approach-rubric-based-eval|Rubric-based instruction following evaluation using Gen AI Evaluation Service]] — Evaluates Gemini instruction following with rubric-based metrics in Vertex AI.
- [[gemini-evaluation-evaluate-gemini-structured-output|Evaluate Gemini Structured Output]] — Evaluates Gemini structured JSON extraction from scanned order forms with Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-evaluate-images-with-predefined-gecko|Evaluate images with predefined Gecko]] — Evaluates text-to-image outputs with Vertex AI predefined Gecko image rubrics.
- [[gemini-evaluation-evaluate-models-in-vertex-ai-studio-and-model-garden|Use Gen AI Evaluation SDK to Evaluate Models in Vertex AI Studio, Model Garden, and Model Registry]] — Evaluates Gemini, Llama MaaS, Claude, and prompt templates with Vertex AI Gen AI Evaluation SDK.
- [[gemini-evaluation-evaluate-videos-with-predefined-gecko|Evaluate videos with predefined Gecko]] — Evaluates generated videos with Vertex AI Gecko text-to-video rubrics.
- [[gemini-evaluation-evaluate-with-your-python-code|Evaluate Generative Model Tool Use with Custom Code Execution]] — Evaluates Gemini tool-use outputs with Vertex AI remote custom metrics.
- [[gemini-evaluation-evaluating-adk-agent|Evaluate your ADK agent using Vertex AI Gen AI Evaluation service]] — Evaluates an ADK product research agent with Vertex AI Gen AI Evaluation metrics.
- [[gemini-evaluation-evaluating-observability-datasets|Using Gen AI Evaluation SDK for Google Observability Gen AI multi-modal datasets]] — Evaluates Google Observability multimodal Gen AI data from GCS using Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-evaluating-third-party-llms-vertex-ai-gen-ai-eval-sdk|Evaluating Third-Party LLMs with the Vertex AI Gen AI Evaluation SDK]] — Evaluates third-party, MaaS, BYOM, and Gemini models with Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-model-migration-with-gen-ai-eval|Migrating Foundation Models: A Practical Guide with Gen AI Evaluation Serivce]] — Compares model migration candidates with Vertex AI Gen AI Evaluation and prompt optimization workflows.
- [[gemini-evaluation-multi-agent-evals-with-arize-and-crewai|Overview]] — Evaluates a CrewAI research crew with Phoenix tracing and Vertex AI trajectory metrics.
- [[gemini-evaluation-multi-turn-agent-evaluation-with-user-simulation-metric-registration-auto-loss-analysis|Gen AI Eval - Multi-turn Agent Eval, User Simulation, Metric Registration, Auto-Loss Analysis]] — Evaluates ADK travel agents with Vertex Gen AI Eval multi-turn simulation, custom metrics, and loss analysis.
- [[gemini-evaluation-quick-start-gen-ai-eval|Getting Started: Quick Gen AI Evaluation]] — Evaluates gemini-2.5-flash responses with Vertex AI Gen AI Eval Service using a default quality rubric.
- [[gemini-evaluation-view-genai-agent-evaluation-run|View Gen AI Agent Evaluation Run Results]] — Retrieves a Vertex AI Gen AI evaluation run and displays its embedded report.
- [[gemini-function-calling-forced-function-calling|Forced Function Calling with Tool Configurations in Gemini]] — Shows how to force, allow, or disable Gemini function calls with tool configurations.
- [[gemini-function-calling-function-calling-data-structures|Working with Data Structures and Schemas in Gemini Function Calling]] — Shows how to extract structured function-call arguments from Gemini using simple, array, and nested schemas.
- [[gemini-function-calling-intro-function-calling|Intro to Function Calling with the Gemini API & Python SDK]] — Introduces Gemini function calling in Vertex AI with chat tools, mock API responses, and live geocoding.
- [[gemini-function-calling-multimodal-function-calling|Multimodal Function Calling with the Gemini API & Python SDK]] — Shows Gemini multimodal function calling with images, video, audio, PDFs, and chat using Google Gen AI SDK.
- [[gemini-function-calling-parallel-function-calling|Working with Parallel Function Calls and Multiple Function Responses in Gemini]] — Shows how Gemini returns and handles parallel function calls with Wikipedia lookup tools.
- [[gemini-getting-started-intro-gemini-2-5-flash|Intro to Gemini 2.5 Flash]] — Introduces Gemini 2.5 Flash on Vertex AI with text, thinking, multimodal, tools, and structured output.
- [[gemini-getting-started-intro-gemini-2-5-flash-lite|Intro to Gemini 2.5 Flash-Lite]] — Introduces Gemini 2.5 Flash-Lite on Vertex AI with prompting, thinking, structured output, search, and code tools.
- [[gemini-getting-started-intro-gemini-2-5-image-gen|Gemini 2.5 Flash Image (Nano Banana 🍌) Generation]] — Generates and edits images with Gemini 2.5 Flash Image using the Google Gen AI SDK on Agent Platform.
- [[gemini-getting-started-intro-gemini-2-5-pro|Intro to Gemini 2.5 Pro]] — Introduces Gemini 2.5 Pro on Vertex AI using the Google Gen AI SDK for text, multimodal, tools, and reasoning.
- [[gemini-getting-started-intro-gemini-3-1-flash-image-gen|Gemini 3.1 Flash Image (Nano Banana 2 🍌) Generation]] — Shows Gemini 3.1 Flash Image generation, grounding, video input, and image editing with Google Gen AI SDK.
- [[gemini-getting-started-intro-gemini-3-1-flash-lite|Intro to Gemini 3.1 Flash-Lite]] — Quickstart for Gemini 3.1 Flash-Lite with Google Gen AI SDK on Google Cloud.
- [[gemini-getting-started-intro-gemini-3-1-pro|Intro to Gemini 3.1 Pro]] — Quickstart for Gemini 3.1 Pro on Vertex AI with Google Gen AI SDK API features.
- [[gemini-getting-started-intro-gemini-3-flash|Intro to Gemini 3 Flash (Preview)]] — Quickstart for Gemini 3 Flash Preview on Vertex AI with Gen AI SDK features and multimodal/tool examples.
- [[gemini-getting-started-intro-gemini-chat|Getting Started with Chat with Gemini]] — Shows stateful Gemini chat with Google GenAI SDK and LangChain on Vertex AI.
- [[gemini-getting-started-intro-gemini-curl|Getting Started with the Gemini API in Vertex AI with cURL / REST API]] — Uses cURL to call Gemini 3.5 Flash on Vertex AI for text, chat, tools, multimodal, and JSON output.
- [[gemini-getting-started-intro-gemini-express|Getting started with Gemini using Vertex AI in Express Mode]] — Introduces Gemini on Vertex AI Express Mode using the Google Gen AI SDK.
- [[gemini-grounding-grounding-with-vais|Grounding with Vertex AI Search]] — Creates a Vertex AI Search engine and uses it to ground a Gemini response with retrieved context.
- [[gemini-grounding-intro-grounding-gemini|Intro to Grounding with Gemini in Vertex AI]] — Shows how to ground Gemini 3.5 Flash responses with Search, Enterprise Web Search, Maps, and Vertex AI Search.
- [[gemini-logging-intro-request-response-logging|Intro to Request and Response Logging with Gemini]] — Shows how to enable Gemini request-response logging to BigQuery, query logs, and disable logging.
- [[gemini-logprobs-intro-logprobs|Intro to Logprobs]] — Introduces Gemini logprobs on Vertex AI for confidence, autocomplete, and RAG grounding analysis.
- [[gemini-long-context-intro-long-context|Introduction to Long Context Window with Gemini on Vertex AI]] — Demonstrates Gemini long-context text, video, and audio prompts on Vertex AI with token counting.
- [[gemini-mcp-intro-to-mcp|Intro to Model Context Protocol (MCP) integration with Vertex AI]] — Shows how to connect Gemini on Vertex AI to custom and prebuilt MCP servers.
- [[gemini-model-optimizer-intro-model-optimizer|Getting Started with Model Optimizer]] — Introduces Vertex AI Model Optimizer routing with Google Gen AI SDK prompts and function calls.
- [[gemini-multimodal-dataset-intro-vertex-ai-multimodal-dataset|Intro to Agent Platform Multimodal Datasets]] — Builds Agent Platform multimodal datasets for Gemini tuning validation, resource estimates, tuning, and batch prediction.
- [[gemini-multimodal-live-api-intro-live-api-native-audio|Getting Started with the Live API Native Audio]] — Connects to Gemini Live API native audio with proactive chime-in and affective dialog examples.
- [[gemini-multimodal-live-api-intro-multimodal-live-api|Getting Started with Gemini Live API using WebSocket]] — Uses Gemini Live API over WebSocket for text, audio, video, tools, and native audio features.
- [[gemini-multimodal-live-api-intro-multimodal-live-api-genai-sdk|Getting Started with Gemini Live API using Gen AI SDK]] — Introduces Gemini Live API audio sessions, tools, transcription, and VAD with the Google Gen AI SDK.
- [[gemini-multimodal-live-api-live-api-quickstart|Gemini Live API Quickstart]] — Connects to Gemini Live API for bidirectional audio streaming with Gen AI SDK and raw WebSockets.
- [[gemini-multimodal-live-api-real-time-rag-bank-loans-gemini-2-0|Interactive Loan Application Assistant (Financial Services)]] — Builds a Gemini 2.0 loan document assistant with RAG, large context, audio, Vertex AI Search, and Vector Search.
- [[gemini-multimodal-live-api-real-time-rag-retail-gemini-2-0|Real-time Retrieval Augmented Generation (RAG) using the Multimodal Live API with Gemini 2.0]] — Builds a retail RAG pipeline with Gemini Multimodal Live API for grounded text and audio answers.
- [[gemini-nano-banana-nano-banana-recipes|Nano Banana 🍌: Gemini 2.5 Flash Image Recipes]] — Demonstrates Gemini 2.5 Flash image generation and editing recipes on Vertex AI with google-genai.
- [[gemini-orchestration-intro-langchain-gemini|Getting Started with LangChain 🦜️🔗 + Gemini API in Vertex AI]] — Introduces LangChain with Gemini on Vertex AI for prompts, embeddings, retrieval, memory, and chains.
- [[gemini-orchestration-intro-langgraph-gemini|From API to Report: Building a Currency Analysis Agent with LangGraph and Gemini]] — Builds a LangGraph currency analysis agent using Gemini on Vertex AI and an exchange-rate API.
- [[gemini-orchestration-langgraph-gemini-podcast|Build Your Own AI Podcasting Agent with LangGraph, Gemini, and Chirp 3]] — Builds a LangGraph podcast agent using Gemini research loops and Chirp 3 text-to-speech audio.
- [[gemini-orchestration-llamaindex-workflows|LlamaIndex RAG Workflows using Gemini and Firestore]] — Builds a LlamaIndex RAG workflow with Gemini, Vertex embeddings, and Firestore storage.
- [[gemini-prompts-examples-chain-of-thought-react|Chain of Thought & ReAct]] — Demonstrates CoT prompting and ReAct agents with Vertex AI, LangChain, Wikipedia, and BigQuery.
- [[gemini-prompts-examples-question-answering|Question Answering with Generative Models on Vertex AI]] — Shows prompt patterns for Gemini question answering on Vertex AI, including simple fuzzy evaluation.
- [[gemini-prompts-examples-text-classification|Text Classification with Generative Models on Vertex AI]] — Classifies text with Gemini on Vertex AI using zero-shot, few-shot, and evaluation workflows.
- [[gemini-prompts-examples-text-extraction|Text Extraction with Generative Models on Vertex AI]] — Uses Gemini on Vertex AI to extract structured facts from text with constrained and few-shot prompts.
- [[gemini-prompts-examples-text-summarization|Text Summarization with Generative Models on Vertex AI]] — Demonstrates Gemini text summarization prompts on Vertex AI and evaluates summaries with ROUGE.
- [[gemini-prompts-intro-prompt-design|Prompt Design - Best Practices]] — Demonstrates prompt design best practices for Gemini on Vertex AI with google-genai.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer|Get Started with Vertex AI Prompt Optimizer]] — Shows zero-shot and data-driven prompt optimization with Vertex AI Prompt Optimizer.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-custom-metric|Get started with Vertex Prompt Optimizer - Custom metric]] — Optimizes a Gemini prompt with Vertex AI Prompt Optimizer using a custom Cloud Function metric.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-long-prompt|Get Started with Vertex AI Prompt Optimizer - Long prompt]] — Runs Vertex AI Prompt Optimizer to improve a long Gemini prompt using data-driven evaluation.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-multimodality|Get Started with Vertex AI Prompt Optimizer - Multimodality]] — Optimizes a multimodal Gemini prompt with Vertex AI Prompt Optimizer on MathVista image QA.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-tool-usage|Get Started with Vertex AI Prompt Optimizer - Tool usage]] — Optimizes a Gemini tool-calling system instruction with Vertex AI Prompt Optimizer data-driven mode.
- [[gemini-prompts-prompt-optimizer-vertex-ai-prompt-optimizer-ui|Vertex Prompt Optimizer Notebook UI (Preview)]] — Shows how to configure, run, and inspect Vertex AI Prompt Optimizer jobs from a notebook UI.
- [[gemini-rag-engine-intro-rag-engine|Intro to Building a Scalable and Modular RAG System with RAG Engine in Vertex AI]] — Builds a Vertex AI RAG Engine corpus, imports files, retrieves context, and grounds Gemini or Llama responses.
- [[gemini-rag-engine-rag-engine-cross-corpus-retrieval|Vertex AI Rag: Cross-Corpus Retrieval with AskContexts and AsyncRetrieveContexts Demo]] — Demonstrates cross-corpus Vertex AI RAG retrieval with ask_contexts and async_retrieve_contexts.
- [[gemini-rag-engine-rag-engine-eval-service-sdk|Evaluating Vertex RAG Engine Generation with Vertex AI Python SDK for Gen AI Evaluation Service]] — Evaluates Vertex AI RAG Engine responses with a custom Gen AI Evaluation Service metric.
- [[gemini-rag-engine-rag-engine-evaluation|Advanced RAG Techniques - Vertex RAG Engine Retrieval Quality Evaluation and Hyperparameters Tuning]] — Evaluates Vertex AI RAG Engine retrieval quality and tunes chunking, top-k, threshold, and embedding settings.
- [[gemini-rag-engine-rag-engine-feature-store|Vertex AI RAG Engine with Vertex AI Feature Store]] — Builds a Vertex AI RAG Engine corpus backed by Vertex AI Feature Store and queries it with Gemini.
- [[gemini-rag-engine-rag-engine-pinecone|Vertex AI RAG Engine with Pinecone]] — Shows how to use Vertex AI RAG Engine with Pinecone as the vector database for Gemini retrieval.
- [[gemini-rag-engine-rag-engine-vector-search|Vertex AI RAG Engine with Vertex AI Vector Search]] — Builds a Vertex AI RAG Engine corpus backed by Vertex AI Vector Search and queries it with Gemini.
- [[gemini-rag-engine-rag-engine-vertex-ai-search|Vertex AI RAG Engine with Vertex AI Search]] — Build a Vertex AI RAG Engine corpus backed by Vertex AI Search and query it with Gemini.
- [[gemini-rag-engine-rag-engine-weaviate|Vertex AI RAG Engine with Weaviate]] — Creates a Vertex AI RAG Engine corpus backed by Weaviate and queries it with Gemini.
- [[gemini-responsible-ai-gemini-prompt-attacks-mitigation-examples|Gen AI & LLM Security for developers]] — Shows prompt injection attacks against Gemini and layered mitigations with DLP, NL API, safety filters, and embeddings.
- [[gemini-responsible-ai-gemini-safety-ratings|Responsible AI with Gemini API in Vertex AI: Safety ratings and thresholds]] — Shows how to inspect Gemini safety ratings and set stricter safety thresholds in Vertex AI.
- [[gemini-responsible-ai-react-rag-attacks-mitigations-examples|Gen AI and LLM Security - ReAct and RAG attacks & mitigations]] — Demonstrates ReAct and RAG prompt-injection attacks with Gemini and simple mitigations.
- [[gemini-sample-apps-photo-discovery-ag-web-ag-setup-re|Building a photo recognition agent: Agent Engine setup]] — Sets up and deploys a Gemini LangChain agent on Agent Engine with Wikipedia and Vertex AI Search tools.
- [[gemini-thinking-intro-thought-signatures|Intro to thought signatures]] — Shows how Gemini thought signatures preserve reasoning context across multi-turn function calling.
- [[gemini-thinking-intro-thought-signatures-rest|Intro to thought signatures with REST API]] — Shows how to pass Gemini thought signatures through REST function-calling turns.
- [[gemini-tuning-dpo-gemini-data-prep-tuning|Prepare High-Quality Preference Data for Gemini 2.5]] — Prepares and filters Gemini preference data with Vertex AI Gen AI Evaluation SDK for DPO and SFT.
- [[gemini-tuning-dpo-gemini-get-started|Get Started with Gemini Preference Optimization]] — Tunes Gemini 2.5 Flash with human preference data using Vertex AI preference optimization.
- [[gemini-tuning-sft-gemini-automatic-evaluation|Supervised Fine-Tuning with integrated Gen AI Evaluation]] — Fine-tunes gemini-2.5-flash with automatic Gen AI Evaluation metrics at each checkpoint.
- [[gemini-tuning-sft-gemini-custom-metric-evaluation|Integrate Custom Metrics into Gemini Supervised Fine-Tuning]] — Adds a Python custom metric to Gemini SFT using Vertex AI REST tuning jobs and GCS outputs.
- [[gemini-tuning-sft-gemini-migration-recipe|Vertex AI SFT Gemini Migration Recipe]] — Migrates explicit SFT hyperparameters from gemini-1.5-flash-002 tuning jobs to gemini-2.5-flash.
- [[gemini-tuning-sft-gemini-on-image-captioning|Supervised Fine Tuning with Gemini 2.5 Flash for Image Captioning]] — Fine-tunes Gemini 2.5 Flash on GCS image-caption pairs and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-on-multiple-images|Supervised Fine Tuning with Gemini 2.0 Flash for change detection using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on paired images for spot-the-difference change detection.
- [[gemini-tuning-sft-gemini-predictive-maintenance|Supervised Fine-tuning Gemini 2.5 Flash for Predictive Maintenance]] — Fine-tunes Gemini 2.5 Flash on simulated sensor data to classify equipment maintenance status.
- [[gemini-tuning-sft-gemini-qa|Supervised fine-tuning with Gemini 2.0 Flash for Q&A using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on SQuAD Q&A with Vertex AI supervised tuning and evaluates EM/F1 gains.
- [[gemini-tuning-sft-gemini-summarization|Supervised Fine Tuning with Gemini 2.5 Flash for Article Summarization]] — Fine-tunes Gemini 2.5 Flash on WikiLingua article summaries and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-visual-defect-detection|Supervised Fine-tuning Gemini 2.5 Flash for Visual Defect Detection]] — Fine-tunes Gemini 2.5 Flash on image-based manufacturing defect classification.
- [[gemini-url-context-intro-url-context|Intro to Url Context]] — Shows how to use Gemini URL context to summarize, compare, and analyze web pages with optional Google Search grounding.
- [[gemini-use-cases-applying-llms-to-data-ai-assisted-data-science-ai-assisted-data-science|AI-Assisted Data Science Workflows in BigQuery]] — Builds a BigQuery multimodal housing workflow with Gemini enrichment, BQML clustering, and vector search.
- [[gemini-use-cases-applying-llms-to-data-analyze-poster-images-in-bigquery-poster-image-analysis|Analyzing movie posters in BigQuery with Gemini]] — Analyzes movie poster images in BigQuery with Gemini, embeddings, and vector search.
- [[gemini-use-cases-applying-llms-to-data-bigquery-ai-operators|Semantic Analysis in BigQuery with AI Functions]] — Uses BigQuery AI functions with Gemini to rank, classify, filter, join, and enrich pet product data.
- [[gemini-use-cases-applying-llms-to-data-bigquery-dataframes-ml-drug-name-generation|BigQuery DataFrames ML: Prescription Drug Name Generation]] — Generates pharmaceutical brand name ideas with BigQuery DataFrames ML and Gemini.
- [[gemini-use-cases-applying-llms-to-data-bigquery-embeddings-vector-search|Text + multimodal embedding generation and vector search in BigQuery]] — Builds text and image embeddings in BigQuery for semantic product search.
- [[gemini-use-cases-applying-llms-to-data-bigquery-generative-ai-intro|Introduction to Generative AI functions in BigQuery]] — Introduces BigQuery generative AI functions for SQL-based text analysis and forecasting.
- [[gemini-use-cases-applying-llms-to-data-gemini-and-documentai-for-entity-extraction-test-document-ai-gemini|Test Document AI Gemini]] — Compares Document AI entity extraction with Gemini-based extraction on a PDF.
- [[gemini-use-cases-applying-llms-to-data-multimodal-analysis-bigquery-analyze-multimodal-data-bigquery|Analyze Multimodal Data in BigQuery]] — Shows BigQuery multimodal analysis over structured tables and GCS media using ObjectRefs and Gemini.
- [[gemini-use-cases-applying-llms-to-data-semantic-search-in-bigquery-stackoverflow-questions-semantic-search|Performing Semantic Search in BigQuery]] — Builds semantic search over Stack Overflow questions in BigQuery with Vertex AI text embeddings.
- [[gemini-use-cases-code-analyze-codebase|Analyze a codebase with Gemini in Vertex AI]] — Uses Gemini 3.5 Flash on Vertex AI to analyze, document, debug, and extend a GitHub codebase.
- [[gemini-use-cases-code-code-retrieval-augmented-generation|Use Retrieval Augmented Generation (RAG) with Gemini API]] — Builds a LangChain RAG pipeline over GitHub code notebooks using Gemini and Vertex AI embeddings.
- [[gemini-use-cases-code-code-scanning-and-vulnerability-detection|Code Vulnerability Scanning & Automated Remediation using Gemini API in Vertex AI (Gemini 2.0)]] — Scans Python files from GCS with Gemini 2.0 Flash and exports vulnerability reports to CSV and JSON.
- [[gemini-use-cases-code-refactor-legacy-code|Reduce Tech Debt with Gemini 3 Pro]] — Uses Gemini 3.1 Pro on Vertex AI to refactor legacy Python code through tests, specs, design docs, and verification.
- [[gemini-use-cases-customer-support-customer-support-gemini-genai-sdk|Get hands-on with a customer support use case using Gemini and Gen AI SDK]] — Builds a Gemini customer-support flow for retail product matching, room-fit reasoning, tools, search, and Live API audio.
- [[gemini-use-cases-document-processing-doc-parsing-with-llamaindex-and-llamaparse|Comparing LlamaIndex and LlamaParse for Dense Document Questioning Answering on Vertex AI]] — Compares LlamaIndex and LlamaParse RAG parsing methods for dense 10-Q document QA on Vertex AI.
- [[gemini-use-cases-document-processing-document-processing|Document Processing with Gemini]] — Processes PDFs with Gemini on Vertex AI for extraction, classification, QA, summarization, translation, and page selection.
- [[gemini-use-cases-document-processing-patents-understanding|Patents Document Understanding with Gemini]] — Uses Gemini batch prediction on Vertex AI to extract structured fields and figure boxes from patent PDFs.
- [[gemini-use-cases-document-processing-sheet-music|Sheet Music Analysis with Gemini]] — Uses Gemini on Vertex AI to extract and edit sheet music PDF metadata and identify a song from audio.
- [[gemini-use-cases-document-processing-summarization-large-documents-langchain|Text Summarization of Large Documents using LangChain 🦜🔗]] — Summarizes large PDFs with LangChain and Gemini using stuff, map-reduce, and refine chains.
- [[gemini-use-cases-document-processing-tax-automation|Automating Income Taxes with Gemini]] — Classifies tax PDFs and extracts structured tax fields with Gemini on Vertex AI.
- [[gemini-use-cases-education-use-cases-for-education|Using Gemini in Education]] — Demonstrates Gemini education prompts across text, math, images, multiple images, and video.
- [[gemini-use-cases-graphrag-agentic-graph-rag-neo4j|🛡️ Agentic GraphRAG: Cybersecurity Threat Intelligence]] — Builds and deploys an ADK GraphRAG threat-intel agent using Neo4j and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-graph-rag-spanner-sdk-adk|GraphRAG on Google Cloud With Spanner and Vertex AI Agent Engine]] — Builds a GraphRAG Q&A agent with Spanner Graph, Gemini, ADK, and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-tourism-agentic-graph-rag-neo4j|🌿 Eco-Nomad Swarm: 100% Real-Data Sustainable Travel Orchestration]] — Builds a Vertex AI ADK travel swarm using Neo4j GraphRAG and live APIs for sustainable trip briefs.
- [[gemini-use-cases-healthcare-react-gemini-healthcare-api|ReAct (Reasoning + Acting) + Custom tool for Healthcare NL API + Gemini 2.0 + LangChain]] — Builds a LangChain ReAct agent using Gemini 2.0 and Healthcare NLP to suggest medical billing codes.
- [[gemini-use-cases-intro-multimodal-use-cases|Gemini: An Overview of Multimodal Use Cases]] — Shows Gemini multimodal prompts for text, PDFs, images, video, audio, code, retail, diagrams, and comparisons.
- [[gemini-use-cases-knowledge-graph-knowledge-graph-generation|Building Knowledge Graphs with Gemini]] — Extracts knowledge graphs from text and PDF documents with Gemini using deterministic prompts and TSV outputs.
- [[gemini-use-cases-kyc-kyc-with-grounding|Know Your Customer Use Case - Gemini Grounding with Google Search]] — Builds grounded Gemini KYC negative-news reports and evaluates response quality with custom Vertex AI metrics.
- [[gemini-use-cases-marketing-creative-content-generation|Creative Content Generation with Gemini in Vertex AI and Imagen]] — Generates and personalizes GShoe marketing copy with Gemini, then outpaints product images with Imagen.
- [[gemini-use-cases-media-generation-consistent-imagery-generation|Generating Consistent Imagery with Gemini 🍌]] — Generates a consistent robot image story from one archive image using Gemini 2.5 Flash Image.
- [[gemini-use-cases-multimodal-data-curation-captioning|Video Captioning with Gemini]] — Uses Gemini on Vertex AI to generate rich multimodal captions from a video in Cloud Storage.
- [[gemini-use-cases-multimodal-data-curation-quality-filtering|Video Data Curation - Video Quality Filtering]] — Filters video datasets by metadata, OCR/watermarks, aesthetics, and motion scores for curation.
- [[gemini-use-cases-multimodal-data-curation-semantic-deduplication|Data Curation Pipeline: Splitting and Transcoding]] — Deduplicates video clips using video embeddings and BigQuery vector search.
- [[gemini-use-cases-multimodal-data-curation-splitting-and-transcoding|Data Curation Pipeline: Splitting and Transcoding]] — Builds a video curation pipeline for metadata filtering, splitting, scene detection, and transcoding.
- [[gemini-use-cases-multimodal-sentiment-analysis-intro-to-multimodal-sentiment-analysis|Multimodal Sentiment Analysis with Gemini]] — Compares Gemini sentiment analysis on audio versus a transcript of the same conversation.
- [[gemini-use-cases-productivity-productivity-coaching-with-google-calendar|Productivity Coaching with Gemini and Google Calendar]] — Uses Gemini 2.5 Flash with Google Calendar data to provide productivity coaching and schedule recommendations.
- [[gemini-use-cases-productivity-slide-generation-with-marp|Slide Generation with Gemini and Marp]] — Uses Gemini and Marp to turn a blog post into a Markdown slide deck and PDF.
- [[gemini-use-cases-retail-multimodal-retail-recommendations|Multimodal retail recommendation: using Gemini to recommend items based on images and image reasoning]] — Builds a Gemini multimodal retail recommender that explains chair fit for a room image.
- [[gemini-use-cases-retail-product-attributes-extraction|Product attributes extraction and detailed descriptions from images using Gemini 2.0]] — Extract product attributes and detailed retail descriptions from images with Gemini 2.0 on Vertex AI.
- [[gemini-use-cases-retail-retail-ai-location-strategy-gemini-3|Retail AI Location Strategy: Autonomous Site Selection & Market Analysis]] — Builds a Gemini 3 retail site-selection pipeline using search, Maps, code execution, reasoning, and JSON output.
- [[gemini-use-cases-retrieval-augmented-generation-rag-based-on-sensitive-data-protection-using-faker|RAG Based on Sensitive Data Protection using Faker]] — Builds a RAG flow that anonymizes PII with Cloud DLP, Faker, Firestore, Chroma, and Gemini.
- [[gemini-use-cases-retrieval-augmented-generation-intra-knowledge-qna|Intra Knowledge QnA]] — Builds a Vertex AI and LangChain RAG Q&A app over an IRS PDF using Chroma embeddings.
- [[gemini-use-cases-retrieval-augmented-generation-llamaindex-rag|Leverage LlamaIndex with Vertex AI Vector Search to perform question answering RAG]] — Builds LlamaIndex RAG on Vertex AI Vector Search, compares prompts, and adds multi-document agents.
- [[gemini-use-cases-retrieval-augmented-generation-rag-embeddings-and-index-with-alloydb|Retrieval Augmented Generation(RAG) with AlloyDB]] — Builds a RAG workflow over patent abstracts using AlloyDB vector search and Gemini on Vertex AI.
- [[gemini-use-cases-retrieval-augmented-generation-rag-qna-with-bq-and-featurestore|Building a Gen AI RAG application with Vertex AI Feature Store and BigQuery]] — Builds a LangChain RAG Q&A app using BigQuery Vector Search and Vertex AI Feature Store.
- [[gemini-use-cases-retrieval-augmented-generation-rag-vector-embedding-in-bigquery|Augment Gemini Output with Vector Embeddings from BigQuery]] — Builds BigQuery vector-search RAG over patent abstracts and uses Gemini to generate project ideas.
- [[gemini-use-cases-retrieval-augmented-generation-rag-with-bigquery|Run RAG Pipelines in BigQuery with BQML and Vector Search]] — Builds a BigQuery RAG pipeline over a PDF using Document AI, embeddings, vector search, and Gemini.
- [[gemini-use-cases-retrieval-augmented-generation-retail-warranty-claim-chatbot|Building a Multimodal Chatbot for Warranty Claims using Gemini and Vector Search in Vertex AI]] — Builds a multimodal warranty-claims chatbot with Gemini, RAG, Vector Search, and function calling.
- [[gemini-use-cases-retrieval-augmented-generation-scalable-rag-with-bigframes|Production & Scalable RAG Pipeline Using BigFrames]] — Builds a scalable BigFrames RAG pipeline over Stack Overflow data with BigQuery, Vertex AI, and LangChain.
- [[gemini-use-cases-spatial-understanding-object-detection-and-editing|Detecting and Editing Visual Objects with Gemini]] — Detects visual objects with Gemini, crops them, and edits them with Gemini image models.
- [[gemini-use-cases-spatial-understanding-spatial-understanding|Spatial understanding with Gemini 3]] — Uses Gemini 2.5 Flash on Vertex AI to detect objects and draw normalized bounding boxes on images.
- [[gemini-use-cases-video-analysis-multimodal-video-transcription|Unlocking Multimodal Video Transcription with Gemini]] — Uses Gemini to build multimodal video transcripts with voice IDs, speaker names, and structured JSON output.
- [[gemini-use-cases-video-analysis-scene-transition|Identifcation of Scene Transitions in Movies Using Gemini]] — Uses Gemini to detect movie scene transitions from a video and matching VTT subtitles.
- [[gemini-use-cases-video-analysis-youtube-video-analysis|YouTube Video Analysis with Gemini]] — Analyzes public YouTube videos with Gemini for summaries, structured JSON extraction, and cross-video insights.
- [[gemini-use-cases-vision-assistant-enhanced-vision-assistant|Enhanced Vision Assistant with Gemini]] — Builds a Gemini vision assistant that detects objects, assesses hazards, and speaks navigation guidance.

### Open Models (23)
- [[open-models-agents-qwen3-adk-vertexai|Building an ADK agent using QWEN 3 on Vertex AI]] — Builds and deploys an ADK weather agent using Qwen3 on Vertex AI and Agent Engine.
- [[open-models-benchmarking-eagle-on-vertex-ai|Accelerate LLM Inference with EAGLE Speculative Decoding on Vertex AI]] — Benchmarks EAGLE speculative decoding for Llama 4 Scout on Vertex AI against a baseline endpoint.
- [[open-models-evaluation-evaluate-open-models-byod|Qwen 3 evaluation - Bring your own data eval]] — Compares fine-tuned and base Qwen 3 medical summaries using Vertex AI pairwise evaluation.
- [[open-models-evaluation-vertex-ai-tgi-evaluate-llm-with-open-judge|Using open autorater for running evaluations with Vertex AI Gen AI Evaluation]] — Deploys Selene as an open judge on Vertex AI and uses Gen AI Evaluation to score LLM responses.
- [[open-models-evaluation-vertex-ai-tgi-gemma-with-genai-evaluation|Hugging Face DLCs: Using Gemma for running evaluations with Vertex AI Gen AI Evaluation]] — Deploys Gemma 2 on Vertex AI TGI and evaluates summarization with Gen AI Evaluation.
- [[open-models-fine-tuning-get-started-with-oss-tuning-on-vertexai|MetaMath with Vertex AI Open Source Model Tuning]] — Fine-tunes a Llama 3.1 8B model on MetaMathQA using Vertex AI managed tuning.
- [[open-models-fine-tuning-gpt-oss-20b-finetuning-with-unsloth|Fine-tuning GPT-OSS 20B with Unsloth on Vertex AI Colab Enterprise and Nvidia A100 40GB GPU]] — Fine-tunes GPT-OSS 20B with Unsloth LoRA on Vertex AI Colab Enterprise using an A100 GPU.
- [[open-models-fine-tuning-vertex-ai-trl-fine-tuning-gemma|Hugging Face DLCs: Fine-tuning Gemma with Transformer Reinforcement Learning (TRL) on Vertex AI]] — Fine-tunes google/gemma-2b with TRL SFT and LoRA in a Vertex AI custom container job.
- [[open-models-get-started-with-model-garden-sdk|Get started with Vertex AI Model Garden SDK]] — Deploy and test open models on Vertex AI with the Model Garden SDK.
- [[open-models-get-started-with-model-garden-sdk-custom-import|Import, Deploy, and Serve custom open models on Vertex AI using Vertex AI Model Garden SDK.]] — Imports Hugging Face open-model weights to GCS, deploys them on Vertex AI, and serves predictions.
- [[open-models-get-started-with-model-garden-terraform-deployment|Get started with Model Garden Terraform Deployment]] — Deploys Model Garden and Hugging Face open models to Vertex AI endpoints with Terraform.
- [[open-models-get-started-with-oss-maas-reasoning-open-ai-sdk|Handling Reasoning with MaaS Models on Vertex AI using vLLM]] — Shows how to call reasoning MaaS models on Vertex AI through the OpenAI SDK.
- [[open-models-serving-get-started-with-vllm-lora-serving-on-vertex-ai|Deploying Multiple LoRA Adapters on Vertex AI with vLLM]] — Deploys Gemma 2 with multiple LoRA adapters on Vertex AI using a custom vLLM container.
- [[open-models-serving-vertex-ai-ollama-gemma2-rag-agent|Running a Gemma 2-based agentic RAG with Ollama on Vertex AI and LangGraph]] — Deploys a Gemma 2 Ollama container on Vertex AI and uses it in a LangGraph SQL RAG agent.
- [[open-models-serving-vertex-ai-pytorch-inference-paligemma-with-custom-handler|Hugging Face DLCs: Serving PaliGemma using Pytorch Inference on Vertex AI with Custom Handler]] — Deploys gated PaliGemma from Hugging Face to Vertex AI using a PyTorch DLC and custom handler.
- [[open-models-serving-vertex-ai-pytorch-inference-pllum-with-custom-handler|Hugging Face DLCs: Serving PLLuM using Pytorch Inference on Vertex AI with Custom Handler]] — Deploys CYFRAGOVPL/PLLuM-12B-chat to Vertex AI with a Hugging Face PyTorch custom handler.
- [[open-models-serving-vertex-ai-text-generation-inference-gemma|Hugging Face DLCs: Serving Gemma with Text Generation Inference (TGI) on Vertex AI]] — Deploys gated Gemma 7B IT from Hugging Face to Vertex AI using a TGI deep learning container.
- [[open-models-serving-vertex-ai-tgi-gemma-multi-lora-adapters-deployment|Hugging Face DLCs: Serving Gemma 2 with multiple LoRA adapters with Text Generation Inference (TGI) on Vertex AI]] — Deploys Gemma 2 with SQL and code LoRA adapters on Vertex AI using a Hugging Face TGI custom handler.
- [[open-models-use-cases-bigquery-ml-llama-inference|Use Any OSS Gen AI Model Against Your BigQuery Data]] — Deploys Llama 3.3 70B on Vertex AI and calls it from BigQuery ML for medical transcript analytics.
- [[open-models-use-cases-cloud-run-ollama-gemma2-rag-qa|Cloud Run GPU Inference: Gemma 2 RAG Q&A with Ollama and LangChain]] — Deploys Gemma 2 on Cloud Run GPU with Ollama and builds a LangChain RAG Q&A chain.
- [[open-models-use-cases-guess-app|Guess who or what app using Hugging Face Deep Learning container model on Vertex AI]] — Builds a Gradio riddle game using Gemini and a Hugging Face FLUX model deployed on Vertex AI.
- [[open-models-use-cases-model-garden-litellm-inference|Serving Open-Source LLMs on Vertex AI with LiteLLM and OpenAI-Compatible APIs]] — Deploys a Llama 3.1 Model Garden model on Vertex AI and calls it through LiteLLM OpenAI-style APIs.
- [[open-models-use-cases-vertex-ai-deepseek-smolagents|Build and deploy a Hugging Face smolagent using DeepSeek-r1 on Vertex AI]] — Deploys DeepSeek R1 Distill Qwen 7B on Vertex AI and wraps it in a smolagents math verifier agent.

### Partner Models (1)
- [[partner-models-claude-claude-multimodal-function-calling|Multimodal Function Calling with Claude Models]] — Uses Claude on Vertex AI for multimodal prompting and tool use with a Wikipedia lookup.

### SDK (2)
- [[sdk-intro-genai-sdk|Getting started with Google Generative AI using the Gen AI SDK]] — Introduces Google Gen AI SDK on Vertex AI for Gemini prompts, tools, caching, batches, and embeddings.
- [[sdk-retries-configure-retries|Configuring Retries in the Gen AI SDK]] — Configures Google Gen AI SDK HTTP retries for Gemini calls at client and request level.

### Vertex AI Search (13)
- [[search-create-datastore-and-search|Create a Vertex AI Datastore and Search Engine]] — Creates a Vertex AI Search datastore, imports GCS PDFs, creates an enterprise search engine, and queries it.
- [[search-custom-embeddings-custom-embeddings|Custom Embeddings with Vertex AI Search]] — Builds a Vertex AI Search app using custom text-embedding-005 embeddings from Stack Overflow data.
- [[search-gemini-enterprise-gemini-enterprise-eval|Gemini Enterprise answer eval using BLEU, ROUGE, BERT, Similarity Score]] — Evaluates Gemini Enterprise answers against a golden dataset with NLP metrics and saves results.
- [[search-gemini-enterprise-gemini-enterprise-prompt-management|Gemini Enterprise custom agent with prompt management]] — Builds a Gemini Enterprise ADK SQL agent using Vertex AI Prompt Management and schema file context.
- [[search-gemini-enterprise-gemini-enterprise-session|Gemini Enterprise custom agent with Vertex AI session]] — Builds a Gemini Enterprise travel agent using ADK sub-agents and persistent Vertex AI sessions.
- [[search-gemini-enterprise-mcp-with-gemini-enterprise|MCP Server with Gemini Enterprise]] — Builds an MCP HR leave tool on Cloud Run, connects it to an ADK Gemini agent, and registers it with Gemini Enterprise.
- [[search-gemini-enterprise-oss-model-with-gemini-enterprise|Open Source Models (Gemma) as a agent with Gemini Enterprise]] — Deploys Gemma on Cloud Run, wraps it with ADK, deploys to Agent Engine, and registers it in Gemini Enterprise.
- [[search-tuning-vertexai-search-tuning|Search tuning in Vertex AI Search]] — Tunes Vertex AI Search with JSONL/TSV Q&A data and tests a search app over Cloud Storage PDFs.
- [[search-vais-building-blocks-custom-attributes-by-url-pattern|Defining custom attributes based on URL patterns in Vertex AI Search Website Datastores]] — Shows how to add URL-pattern custom attributes to a Vertex AI Search website datastore.
- [[search-vais-building-blocks-query-level-boosting-filtering-and-facets|Query-Level Boosting, Filtering, and Facets for Vertex AI Search Website Datastores]] — Configures Vertex AI Search website datastore schema, filters, facets, and boosting via REST.
- [[search-vais-building-blocks-record-user-events|Recording Real-Time User Events in Vertex AI Search Datastores]] — Records real-time search and view-item user events for a Vertex AI Search website datastore.
- [[search-vertexai-search-options-vertex-ai-search-website-summary|Q&A Chatbot with Vertex AI Search for summarized website results without advanced indexing]] — Builds a Q&A flow that searches a Vertex AI Search website data store, fetches the top page, and summarizes it with Gemini.
- [[search-vertexai-search-options-vertexai-search-options|Building Search Applications with Vertex AI Search]] — Builds Vertex AI Search workflows using Search API, Gemini grounding, and LangChain retrieval.

### Tools (1)
- [[tools-llmevalkit-prompt-management-tutorial|Tutorial for Running Prompt Management and Evaluation]] — Runs prompt management, MathVista evaluation, and Vertex AI prompt optimization in a Streamlit app.

### Vision (2)
- [[vision-getting-started-virtual-try-on|Virtual Try-On: Image Generation]] — Uses Google Gen AI SDK to generate virtual try-on images from local and Cloud Storage clothing images.
- [[vision-use-cases-batch-virtual-try-on|Virtual Try-On: Batch Generation Pipeline]] — Batch-generates virtual try-on images from person and apparel inputs using Google GenAI SDK.

### Workshops (1)
- [[workshops-ai-agents-ai-agents-for-engineers|AI Agents for Engineers (Evolution of AI Agents)]] — Compares zero-shot, LangChain, and LangGraph essay generation with Gemini and Tavily search.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
