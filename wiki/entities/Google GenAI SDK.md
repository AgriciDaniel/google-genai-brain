---
type: entity
kind: sdk
tags:
  - entity
official_docs: "https://googleapis.github.io/python-genai/"
used_by: 137
updated: 2026-06-09
---

# Google GenAI SDK

> [!info] The unified `google-genai` Python/JS SDK for calling Gemini and other GenAI models across both the Gemini Developer API and Vertex AI with a single client.  ·  [Official docs](https://googleapis.github.io/python-genai/)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Vertex AI Search]] · [[Embeddings & Vector Search]] · [[Vision]] · [[Audio & Speech]] · [[Multimodal Live API]] · [[Image & Video Generation]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[Responsible AI]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 137 notebooks

### Agents & ADK (11)
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]] — Build ADK agents that generate, retrieve, preload, and customize Agent Engine Memory Bank memories.
- [[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]] — Builds and deploys a multimodal ADK trip planner using Vertex AI Agent Engine Memory Bank.
- [[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]] — Builds, deploys, and queries an A2A Q&A agent on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]] — Deploys a BYOC ADK weather agent to Agent Runtime and queries it through the Vertex AI API.
- [[agents-agent-engine-tutorial-get-started-with-code-execution|Get started with Code Execution on Vertex AI Agent Engine]] — Runs LLM-generated Python securely with Vertex AI Agent Engine Sandbox and ADK agents.
- [[agents-agent-engine-tutorial-get-started-with-live-api-on-agent-engine|Getting Started with Live API on Agent Engine]] — Deploys bidirectional streaming agents on Vertex AI Agent Engine using Gemini Live API audio and ADK tools.
- [[agents-agent-engine-tutorial-mcp-on-agent-engine|MCP on Vertex AI Agent Engine with custom installation scripts]] — Deploys a Reddit MCP tool agent to Vertex AI Agent Engine with custom install scripts.
- [[agents-agent-engine-tutorial-multi-agent-systems-on-vertexai-with-claude|Building multi-agent systems with Vertex AI and Claude]] — Builds a Vertex AI Agent Engine multi-agent market analysis system with Gemini, Claude, ADK, A2A, and MCP.
- [[agents-agent-engine-tutorial-multi-agent-systems-vertexai-llama-arize|Building Multi-Agent Systems with Vertex AI and Llama model]] — Builds a traced Vertex AI multi-agent trading analyst with Gemini, Llama, ADK, A2A, and MCP tools.
- [[agents-cloud-run-agents-with-memory-get-started-with-memory-for-adk-in-cloud-run|Get started with Sessions and Memory Bank for ADK agents in Cloud Run]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and Cloud Run deployment.
- [[agents-managed-agents-intro-managed-agents-python|Intro to Managed Agents API on Agent Platform (Python)]] — Shows how to create, inspect, interact with, and delete Managed Agents with google-genai.

### Audio (5)
- [[audio-music-getting-started-lyria3-music-generation|Lyria 3 Music Generation]] — Generates Lyria 3 music tracks, clips, lyrics, and streams with the Google Gen AI SDK.
- [[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]] — Shows Gemini 3.1 Flash TTS generation with voices, languages, speakers, and audio tags.
- [[audio-speech-getting-started-get-started-with-gemini-tts-voices|Get started with Gemini-TTS voices using Text-to-Speech]] — Synthesizes Gemini-TTS speech with Cloud Text-to-Speech and Agent Platform APIs.
- [[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]] — Generates a two-speaker podcast from a PDF using Gemini JSON output and Text-to-Speech MP3 synthesis.
- [[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]] — Generates a Gemini play script and narrates it with distinct Text-to-Speech voices per character.

### Embeddings & Vector Search (7)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.
- [[embeddings-embedding-similarity-visualization|Visualizing embedding similarity from text documents using t-SNE plots]] — Embeds 20 Newsgroups text with gemini-embedding-001 and visualizes similarity clusters using t-SNE.
- [[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]] — Builds sparse and hybrid Vector Search indexes for Google Merch Shop product search.
- [[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]] — Builds text embeddings from Stack Overflow titles and serves semantic search with Vector Search.
- [[embeddings-intro-multimodal-embeddings|Introduction to Gemini Multimodal Embeddings]] — Generates Gemini multimodal embeddings and applies them to search, similarity, PDFs, and RAG.
- [[embeddings-large-embs-generation-for-vvs|Handling large-scale embedding generation for Agent Platform Vector Search]] — Generates large-scale text and image embeddings for Agent Platform Vector Search with throttling and checkpointing.
- [[embeddings-task-type-embedding|Using "task type" embeddings for improving RAG search quality]] — Shows how task-type embeddings improve RAG Q&A retrieval quality and MRR.

### Gemini (100)
- [[gemini-agent-engine-memory-get-started-with-memory-bank-adk|Get started with Vertex AI Memory Bank - ADK]] — Builds an ADK agent with Vertex AI Memory Bank for long-term user memory across sessions.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-guardrail-classifier|Guardrail Classifier Agent]] — Builds a LangGraph guardrail classifier agent for Cymbal retail chat using Gemini on Vertex AI.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-semantic-router|Semantic Router Agent]] — Builds a LangGraph semantic router that sends retail queries to mocked Gemini expert assistants.
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-task-planner|Task Planner Agent]] — Builds a LangGraph task-planner agent that plans, searches with Gemini, reflects, and responds.
- [[gemini-batch-prediction-intro-batch-prediction|Intro to Batch Inference with the Gemini API]] — Runs Gemini batch inference jobs using Cloud Storage and BigQuery inputs and outputs.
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
- [[gemini-evaluation-evaltask-approach-enhancing-quality-and-explainability-with-eval|Enhancing quality and explainability with Vertex AI Evaluation]] — Ranks Gemini answers with Vertex AI pairwise and pointwise evaluation explanations.
- [[gemini-evaluation-evaltask-approach-evaluate-autorater|Evaluate your autorater with meta-evaluation]] — Meta-evaluates Gemini autoraters on RewardBench with agreement and correlation metrics.
- [[gemini-evaluation-evaltask-approach-evaluate-gemini-tool-use|Evaluate Generative Model Tool Use]] — Evaluates Gemini function calling and saved tool-call predictions with Vertex AI EvalTask metrics.
- [[gemini-evaluation-evaltask-approach-evaluate-multimodal-task-image|Evaluating multimodal task]] — Evaluates image-grounded car damage labels with Vertex AI EvalTask and a Gemini custom autorater.
- [[gemini-evaluation-evaltask-approach-evaluating-prompts-at-scale-with-gemini-batch-prediction-api|Evaluating prompts at scale with Gemini Batch Prediction API]] — Evaluates Gemini image-classification prompts at scale with Batch Prediction and BigQuery.
- [[gemini-evaluation-evaltask-approach-prompt-engineering-gen-ai-evaluation-service-sdk|Evaluate and Optimize Prompt Template Design for Better Results]] — Compares Gemini prompt templates using Vertex AI EvalTask metrics to choose the best summarization prompt.
- [[gemini-evaluation-evaluate-gemini-structured-output|Evaluate Gemini Structured Output]] — Evaluates Gemini structured JSON extraction from scanned order forms with Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-evaluating-adk-agent|Evaluate your ADK agent using Vertex AI Gen AI Evaluation service]] — Evaluates an ADK product research agent with Vertex AI Gen AI Evaluation metrics.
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
- [[gemini-getting-started-intro-gemini-3-5-flash|Intro to Gemini 3.5 Flash]] — Quickstart for Gemini 3.5 Flash generation, multimodal inputs, tools, grounding, and safety with Google GenAI SDK.
- [[gemini-getting-started-intro-gemini-3-flash|Intro to Gemini 3 Flash (Preview)]] — Quickstart for Gemini 3 Flash Preview on Vertex AI with Gen AI SDK features and multimodal/tool examples.
- [[gemini-getting-started-intro-gemini-3-image-gen|Gemini 3 Pro Image (Nano Banana Pro 🍌) Generation]] — Shows how to generate and edit images with Gemini 3 Pro Image using the Google GenAI SDK.
- [[gemini-getting-started-intro-gemini-chat|Getting Started with Chat with Gemini]] — Shows stateful Gemini chat with Google GenAI SDK and LangChain on Vertex AI.
- [[gemini-getting-started-intro-gemini-express|Getting started with Gemini using Vertex AI in Express Mode]] — Introduces Gemini on Vertex AI Express Mode using the Google Gen AI SDK.
- [[gemini-grounding-grounding-with-vais|Grounding with Vertex AI Search]] — Creates a Vertex AI Search engine and uses it to ground a Gemini response with retrieved context.
- [[gemini-grounding-intro-grounding-gemini|Intro to Grounding with Gemini in Vertex AI]] — Shows how to ground Gemini 3.5 Flash responses with Search, Enterprise Web Search, Maps, and Vertex AI Search.
- [[gemini-logprobs-intro-logprobs|Intro to Logprobs]] — Introduces Gemini logprobs on Vertex AI for confidence, autocomplete, and RAG grounding analysis.
- [[gemini-long-context-intro-long-context|Introduction to Long Context Window with Gemini on Vertex AI]] — Demonstrates Gemini long-context text, video, and audio prompts on Vertex AI with token counting.
- [[gemini-mcp-intro-to-mcp|Intro to Model Context Protocol (MCP) integration with Vertex AI]] — Shows how to connect Gemini on Vertex AI to custom and prebuilt MCP servers.
- [[gemini-model-optimizer-intro-model-optimizer|Getting Started with Model Optimizer]] — Introduces Vertex AI Model Optimizer routing with Google Gen AI SDK prompts and function calls.
- [[gemini-multimodal-dataset-intro-vertex-ai-multimodal-dataset|Intro to Agent Platform Multimodal Datasets]] — Builds Agent Platform multimodal datasets for Gemini tuning validation, resource estimates, tuning, and batch prediction.
- [[gemini-multimodal-live-api-intro-live-api-native-audio|Getting Started with the Live API Native Audio]] — Connects to Gemini Live API native audio with proactive chime-in and affective dialog examples.
- [[gemini-multimodal-live-api-intro-multimodal-live-api-genai-sdk|Getting Started with Gemini Live API using Gen AI SDK]] — Introduces Gemini Live API audio sessions, tools, transcription, and VAD with the Google Gen AI SDK.
- [[gemini-multimodal-live-api-live-api-quickstart|Gemini Live API Quickstart]] — Connects to Gemini Live API for bidirectional audio streaming with Gen AI SDK and raw WebSockets.
- [[gemini-multimodal-live-api-real-time-rag-bank-loans-gemini-2-0|Interactive Loan Application Assistant (Financial Services)]] — Builds a Gemini 2.0 loan document assistant with RAG, large context, audio, Vertex AI Search, and Vector Search.
- [[gemini-multimodal-live-api-real-time-rag-retail-gemini-2-0|Real-time Retrieval Augmented Generation (RAG) using the Multimodal Live API with Gemini 2.0]] — Builds a retail RAG pipeline with Gemini Multimodal Live API for grounded text and audio answers.
- [[gemini-nano-banana-nano-banana-recipes|Nano Banana 🍌: Gemini 2.5 Flash Image Recipes]] — Demonstrates Gemini 2.5 Flash image generation and editing recipes on Vertex AI with google-genai.
- [[gemini-prompts-intro-prompt-design|Prompt Design - Best Practices]] — Demonstrates prompt design best practices for Gemini on Vertex AI with google-genai.
- [[gemini-rag-engine-intro-rag-engine|Intro to Building a Scalable and Modular RAG System with RAG Engine in Vertex AI]] — Builds a Vertex AI RAG Engine corpus, imports files, retrieves context, and grounds Gemini or Llama responses.
- [[gemini-rag-engine-rag-engine-eval-service-sdk|Evaluating Vertex RAG Engine Generation with Vertex AI Python SDK for Gen AI Evaluation Service]] — Evaluates Vertex AI RAG Engine responses with a custom Gen AI Evaluation Service metric.
- [[gemini-rag-engine-rag-engine-feature-store|Vertex AI RAG Engine with Vertex AI Feature Store]] — Builds a Vertex AI RAG Engine corpus backed by Vertex AI Feature Store and queries it with Gemini.
- [[gemini-rag-engine-rag-engine-pinecone|Vertex AI RAG Engine with Pinecone]] — Shows how to use Vertex AI RAG Engine with Pinecone as the vector database for Gemini retrieval.
- [[gemini-rag-engine-rag-engine-vector-search|Vertex AI RAG Engine with Vertex AI Vector Search]] — Builds a Vertex AI RAG Engine corpus backed by Vertex AI Vector Search and queries it with Gemini.
- [[gemini-responsible-ai-gemini-safety-ratings|Responsible AI with Gemini API in Vertex AI: Safety ratings and thresholds]] — Shows how to inspect Gemini safety ratings and set stricter safety thresholds in Vertex AI.
- [[gemini-thinking-intro-thought-signatures|Intro to thought signatures]] — Shows how Gemini thought signatures preserve reasoning context across multi-turn function calling.
- [[gemini-tuning-dpo-gemini-get-started|Get Started with Gemini Preference Optimization]] — Tunes Gemini 2.5 Flash with human preference data using Vertex AI preference optimization.
- [[gemini-tuning-sft-gemini-automatic-evaluation|Supervised Fine-Tuning with integrated Gen AI Evaluation]] — Fine-tunes gemini-2.5-flash with automatic Gen AI Evaluation metrics at each checkpoint.
- [[gemini-tuning-sft-gemini-migration-recipe|Vertex AI SFT Gemini Migration Recipe]] — Migrates explicit SFT hyperparameters from gemini-1.5-flash-002 tuning jobs to gemini-2.5-flash.
- [[gemini-tuning-sft-gemini-on-image-captioning|Supervised Fine Tuning with Gemini 2.5 Flash for Image Captioning]] — Fine-tunes Gemini 2.5 Flash on GCS image-caption pairs and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-on-multiple-images|Supervised Fine Tuning with Gemini 2.0 Flash for change detection using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on paired images for spot-the-difference change detection.
- [[gemini-tuning-sft-gemini-predictive-maintenance|Supervised Fine-tuning Gemini 2.5 Flash for Predictive Maintenance]] — Fine-tunes Gemini 2.5 Flash on simulated sensor data to classify equipment maintenance status.
- [[gemini-tuning-sft-gemini-qa|Supervised fine-tuning with Gemini 2.0 Flash for Q&A using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on SQuAD Q&A with Vertex AI supervised tuning and evaluates EM/F1 gains.
- [[gemini-tuning-sft-gemini-summarization|Supervised Fine Tuning with Gemini 2.5 Flash for Article Summarization]] — Fine-tunes Gemini 2.5 Flash on WikiLingua article summaries and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-visual-defect-detection|Supervised Fine-tuning Gemini 2.5 Flash for Visual Defect Detection]] — Fine-tunes Gemini 2.5 Flash on image-based manufacturing defect classification.
- [[gemini-url-context-intro-url-context|Intro to Url Context]] — Shows how to use Gemini URL context to summarize, compare, and analyze web pages with optional Google Search grounding.
- [[gemini-use-cases-applying-llms-to-data-ai-assisted-data-science-ai-assisted-data-science|AI-Assisted Data Science Workflows in BigQuery]] — Builds a BigQuery multimodal housing workflow with Gemini enrichment, BQML clustering, and vector search.
- [[gemini-use-cases-code-analyze-codebase|Analyze a codebase with Gemini in Vertex AI]] — Uses Gemini 3.5 Flash on Vertex AI to analyze, document, debug, and extend a GitHub codebase.
- [[gemini-use-cases-code-refactor-legacy-code|Reduce Tech Debt with Gemini 3 Pro]] — Uses Gemini 3.1 Pro on Vertex AI to refactor legacy Python code through tests, specs, design docs, and verification.
- [[gemini-use-cases-customer-support-customer-support-gemini-genai-sdk|Get hands-on with a customer support use case using Gemini and Gen AI SDK]] — Builds a Gemini customer-support flow for retail product matching, room-fit reasoning, tools, search, and Live API audio.
- [[gemini-use-cases-document-processing-document-processing|Document Processing with Gemini]] — Processes PDFs with Gemini on Vertex AI for extraction, classification, QA, summarization, translation, and page selection.
- [[gemini-use-cases-document-processing-patents-understanding|Patents Document Understanding with Gemini]] — Uses Gemini batch prediction on Vertex AI to extract structured fields and figure boxes from patent PDFs.
- [[gemini-use-cases-document-processing-sheet-music|Sheet Music Analysis with Gemini]] — Uses Gemini on Vertex AI to extract and edit sheet music PDF metadata and identify a song from audio.
- [[gemini-use-cases-document-processing-tax-automation|Automating Income Taxes with Gemini]] — Classifies tax PDFs and extracts structured tax fields with Gemini on Vertex AI.
- [[gemini-use-cases-education-use-cases-for-education|Using Gemini in Education]] — Demonstrates Gemini education prompts across text, math, images, multiple images, and video.
- [[gemini-use-cases-intro-multimodal-use-cases|Gemini: An Overview of Multimodal Use Cases]] — Shows Gemini multimodal prompts for text, PDFs, images, video, audio, code, retail, diagrams, and comparisons.
- [[gemini-use-cases-knowledge-graph-knowledge-graph-generation|Building Knowledge Graphs with Gemini]] — Extracts knowledge graphs from text and PDF documents with Gemini using deterministic prompts and TSV outputs.
- [[gemini-use-cases-kyc-kyc-with-grounding|Know Your Customer Use Case - Gemini Grounding with Google Search]] — Builds grounded Gemini KYC negative-news reports and evaluates response quality with custom Vertex AI metrics.
- [[gemini-use-cases-media-generation-consistent-imagery-generation|Generating Consistent Imagery with Gemini 🍌]] — Generates a consistent robot image story from one archive image using Gemini 2.5 Flash Image.
- [[gemini-use-cases-multimodal-data-curation-captioning|Video Captioning with Gemini]] — Uses Gemini on Vertex AI to generate rich multimodal captions from a video in Cloud Storage.
- [[gemini-use-cases-multimodal-data-curation-quality-filtering|Video Data Curation - Video Quality Filtering]] — Filters video datasets by metadata, OCR/watermarks, aesthetics, and motion scores for curation.
- [[gemini-use-cases-multimodal-data-curation-splitting-and-transcoding|Data Curation Pipeline: Splitting and Transcoding]] — Builds a video curation pipeline for metadata filtering, splitting, scene detection, and transcoding.
- [[gemini-use-cases-multimodal-sentiment-analysis-intro-to-multimodal-sentiment-analysis|Multimodal Sentiment Analysis with Gemini]] — Compares Gemini sentiment analysis on audio versus a transcript of the same conversation.
- [[gemini-use-cases-productivity-productivity-coaching-with-google-calendar|Productivity Coaching with Gemini and Google Calendar]] — Uses Gemini 2.5 Flash with Google Calendar data to provide productivity coaching and schedule recommendations.
- [[gemini-use-cases-productivity-slide-generation-with-marp|Slide Generation with Gemini and Marp]] — Uses Gemini and Marp to turn a blog post into a Markdown slide deck and PDF.
- [[gemini-use-cases-retail-multimodal-retail-recommendations|Multimodal retail recommendation: using Gemini to recommend items based on images and image reasoning]] — Builds a Gemini multimodal retail recommender that explains chair fit for a room image.
- [[gemini-use-cases-retail-retail-ai-location-strategy-gemini-3|Retail AI Location Strategy: Autonomous Site Selection & Market Analysis]] — Builds a Gemini 3 retail site-selection pipeline using search, Maps, code execution, reasoning, and JSON output.
- [[gemini-use-cases-spatial-understanding-object-detection-and-editing|Detecting and Editing Visual Objects with Gemini]] — Detects visual objects with Gemini, crops them, and edits them with Gemini image models.
- [[gemini-use-cases-spatial-understanding-spatial-understanding|Spatial understanding with Gemini 3]] — Uses Gemini 2.5 Flash on Vertex AI to detect objects and draw normalized bounding boxes on images.
- [[gemini-use-cases-video-analysis-multimodal-video-transcription|Unlocking Multimodal Video Transcription with Gemini]] — Uses Gemini to build multimodal video transcripts with voice IDs, speaker names, and structured JSON output.
- [[gemini-use-cases-video-analysis-scene-transition|Identifcation of Scene Transitions in Movies Using Gemini]] — Uses Gemini to detect movie scene transitions from a video and matching VTT subtitles.
- [[gemini-use-cases-video-analysis-youtube-video-analysis|YouTube Video Analysis with Gemini]] — Analyzes public YouTube videos with Gemini for summaries, structured JSON extraction, and cross-video insights.
- [[gemini-use-cases-vision-assistant-enhanced-vision-assistant|Enhanced Vision Assistant with Gemini]] — Builds a Gemini vision assistant that detects objects, assesses hazards, and speaks navigation guidance.

### Open Models (1)
- [[open-models-fine-tuning-gpt-oss-20b-finetuning-with-unsloth|Fine-tuning GPT-OSS 20B with Unsloth on Vertex AI Colab Enterprise and Nvidia A100 40GB GPU]] — Fine-tunes GPT-OSS 20B with Unsloth LoRA on Vertex AI Colab Enterprise using an A100 GPU.

### SDK (2)
- [[sdk-intro-genai-sdk|Getting started with Google Generative AI using the Gen AI SDK]] — Introduces Google Gen AI SDK on Vertex AI for Gemini prompts, tools, caching, batches, and embeddings.
- [[sdk-retries-configure-retries|Configuring Retries in the Gen AI SDK]] — Configures Google Gen AI SDK HTTP retries for Gemini calls at client and request level.

### Vertex AI Search (3)
- [[search-gemini-enterprise-gemini-enterprise-prompt-management|Gemini Enterprise custom agent with prompt management]] — Builds a Gemini Enterprise ADK SQL agent using Vertex AI Prompt Management and schema file context.
- [[search-gemini-enterprise-gemini-enterprise-session|Gemini Enterprise custom agent with Vertex AI session]] — Builds a Gemini Enterprise travel agent using ADK sub-agents and persistent Vertex AI sessions.
- [[search-gemini-enterprise-oss-model-with-gemini-enterprise|Open Source Models (Gemma) as a agent with Gemini Enterprise]] — Deploys Gemma on Cloud Run, wraps it with ADK, deploys to Agent Engine, and registers it in Gemini Enterprise.

### Vision (7)
- [[vision-getting-started-imagen3-editing|Imagen 3 Image Editing]] — Edits images with Imagen 3 using inpainting, background swap, outpainting, and mask-free prompts.
- [[vision-getting-started-imagen4-upscale|Imagen 4 Image Upscale]] — Shows how to upscale generated, local, and Cloud Storage images with Imagen 4 using google-genai.
- [[vision-getting-started-veo3-advanced-controls|Veo 3.1 Advanced Controls]] — Shows Veo 3.1 frame interpolation and video extension with Google Gen AI SDK on Agent Platform.
- [[vision-getting-started-veo3-reference-to-video|Veo 3.1 Reference to Video]] — Generates Veo 3.1 videos from reference images using the Google Gen AI SDK.
- [[vision-getting-started-veo3-video-generation|Veo 3.1 Video Generation]] — Generates Veo 3.1 videos from text and images with optional Gemini prompt optimization.
- [[vision-getting-started-virtual-try-on|Virtual Try-On: Image Generation]] — Uses Google Gen AI SDK to generate virtual try-on images from local and Cloud Storage clothing images.
- [[vision-use-cases-batch-virtual-try-on|Virtual Try-On: Batch Generation Pipeline]] — Batch-generates virtual try-on images from person and apparel inputs using Google GenAI SDK.

### Workshops (1)
- [[workshops-ai-agents-ai-agents-for-engineers|AI Agents for Engineers (Evolution of AI Agents)]] — Compares zero-shot, LangChain, and LangGraph essay generation with Gemini and Tavily search.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
