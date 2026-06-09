---
type: entity
kind: sdk
tags:
  - entity
official_docs: "https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk"
used_by: 145
updated: 2026-06-09
---

# Vertex AI SDK

> [!info] The `vertexai` / `google-cloud-aiplatform` SDK for the broader Vertex AI platform: training, tuning, evaluation, endpoints, and model registry.  ·  [Official docs](https://cloud.google.com/vertex-ai/docs/python-sdk/use-vertex-ai-python-sdk)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Vertex AI Search]] · [[Embeddings & Vector Search]] · [[Vision]] · [[Multimodal Live API]] · [[Image & Video Generation]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[Responsible AI]] · [[Translation]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 145 notebooks

### Agents & ADK (14)
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]] — Builds a Vertex AI Memory Bank hotel concierge that stores and retrieves guest preferences across sessions.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]] — Customizes Vertex AI Memory Bank topics for a financial advisor assistant and compares default vs custom extraction.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-governance|Governance with Vertex AI Memory Bank]] — Builds a governed Vertex AI Memory Bank with TTL, topics, revision history, rollback, and cleanup.
- [[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]] — Build ADK agents that generate, retrieve, preload, and customize Agent Engine Memory Bank memories.
- [[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]] — Builds and deploys a multimodal ADK trip planner using Vertex AI Agent Engine Memory Bank.
- [[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]] — Builds, deploys, and queries an A2A Q&A agent on Vertex AI Agent Engine.
- [[agents-agent-engine-tutorial-bidi-stream-v2|Getting Started with Bidirectional Streaming v2 on Agent Runtime]] — Builds and deploys Agent Runtime bidirectional streaming agents, including a Live API audio agent.
- [[agents-agent-engine-tutorial-get-started-with-agent-engine-terraform-deployment|Get started with Agent Engine Terraform Deployment]] — Deploy Vertex AI Agent Engine agents with Terraform, cloudpickle packaging, and ADK tools.
- [[agents-agent-engine-tutorial-get-started-with-code-execution|Get started with Code Execution on Vertex AI Agent Engine]] — Runs LLM-generated Python securely with Vertex AI Agent Engine Sandbox and ADK agents.
- [[agents-agent-engine-tutorial-get-started-with-live-api-on-agent-engine|Getting Started with Live API on Agent Engine]] — Deploys bidirectional streaming agents on Vertex AI Agent Engine using Gemini Live API audio and ADK tools.
- [[agents-agent-engine-tutorial-mcp-on-agent-engine|MCP on Vertex AI Agent Engine with custom installation scripts]] — Deploys a Reddit MCP tool agent to Vertex AI Agent Engine with custom install scripts.
- [[agents-agent-engine-tutorial-multi-agent-systems-on-vertexai-with-claude|Building multi-agent systems with Vertex AI and Claude]] — Builds a Vertex AI Agent Engine multi-agent market analysis system with Gemini, Claude, ADK, A2A, and MCP.
- [[agents-agent-engine-tutorial-multi-agent-systems-vertexai-llama-arize|Building Multi-Agent Systems with Vertex AI and Llama model]] — Builds a traced Vertex AI multi-agent trading analyst with Gemini, Llama, ADK, A2A, and MCP tools.
- [[agents-cloud-run-agents-with-memory-get-started-with-memory-for-adk-in-cloud-run|Get started with Sessions and Memory Bank for ADK agents in Cloud Run]] — Builds an ADK weather agent with Vertex AI Sessions, Memory Bank, and Cloud Run deployment.

### Embeddings & Vector Search (5)
- [[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]] — Generate BigQuery embeddings with Gemini and a deployed OSS E5 model.
- [[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]] — Builds sparse and hybrid Vector Search indexes for Google Merch Shop product search.
- [[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]] — Builds text embeddings from Stack Overflow titles and serves semantic search with Vector Search.
- [[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]] — Tunes text-embedding-005 for retrieval using synthetic Gemini queries and Document AI PDF chunks.
- [[embeddings-vector-search-quickstart|Agent Platform Vector Search Quickstart]] — Builds and queries a streaming-update Vector Search index from product embeddings.

### Gemini (99)
- [[gemini-agent-engine-evaluating-crewai-agent-engine-customized-template|Evaluate a CrewAI agent on Vertex AI Agent Engine (Customized template)]] — Evaluates a CrewAI Gemini agent on Vertex AI Agent Engine with tool, trajectory, and response metrics.
- [[gemini-agent-engine-evaluating-langchain-agent-engine-prebuilt-template|Evaluating a LangChain Agent on Vertex AI Agent Engine (Prebuilt template)]] — Deploys and evaluates a LangChain Gemini agent on Vertex AI Agent Engine using Gen AI Evaluation.
- [[gemini-agent-engine-evaluating-langgraph-agent-engine-customized-template|Evaluate a LangGraph agent on Vertex AI Agent Engine (Customized template)]] — Builds a Gemini LangGraph agent on Agent Engine and evaluates tools, trajectories, and responses.
- [[gemini-agent-engine-intro-agent-engine|Intro to Building and Deploying an Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, streams, customizes, and deletes a LangChain Gemini agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-langgraph-human-in-the-loop|Building and Deploying a Human-in-the-Loop LangGraph Application with Agent Engine on Vertex AI]] — Builds, tests, deploys, and resumes a human-in-the-loop LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-memory-get-started-with-memory-bank-adk|Get started with Vertex AI Memory Bank - ADK]] — Builds an ADK agent with Vertex AI Memory Bank for long-term user memory across sessions.
- [[gemini-agent-engine-tracing-agents-in-agent-engine|Debugging and Optimizing Agents: A Guide to Tracing in Agent Engine]] — Builds, deploys, and traces a Gemini LangChain agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-google-maps-agent|Building and Deploying a Google Maps API Agent with Agent Engine]] — Builds, tests, deploys, and queries a Gemini Google Maps agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph-rag-agent|Building a Multi-Agent RAG Application with LangGraph and Agent Engine]] — Builds and deploys a LangGraph multi-agent RAG app on Vertex AI Agent Engine with Cloud SQL vector stores.
- [[gemini-agent-engine-tutorial-vertex-ai-search-rag-agent|Building a Conversational Search Agent with Agent Engine and RAG on Vertex AI Search]] — Builds and deploys a Gemini movie-search RAG agent with LangChain, Agent Engine, and Vertex AI Search.
- [[gemini-batch-prediction-monitor-batch-prediction-gemini-api|Monitor batch prediction with Gemini API]] — Orchestrates and monitors Gemini batch predictions with Vertex AI Pipelines and BigQuery output.
- [[gemini-evaluation-create-agent-and-run-evaluation|Create & Deploy Agent and Run Gen AI Agent Evaluation]] — Creates, deploys, runs, and evaluates an ecommerce ADK agent on Vertex AI Agent Engine.
- [[gemini-evaluation-create-genai-agent-evaluation|Create a Gen AI Agent Evaluation for a Deployed Agent]] — Runs inference and creates a persisted Gen AI Agent Evaluation for a deployed Vertex AI agent.
- [[gemini-evaluation-evaltask-approach-bring-your-own-autorater-with-custom-metric|Bring-Your-Own-Autorater using CustomMetric]] — Evaluates Gemini prompts with a client-side CustomMetric and a BYO Gemini autorater.
- [[gemini-evaluation-evaltask-approach-bring-your-own-computation-based-metric|Bring your own computation-based CustomMetric]] — Evaluates Gemini outputs with locally defined computation-based Vertex AI CustomMetric functions.
- [[gemini-evaluation-evaltask-approach-compare-and-migrate-from-palm-to-gemini|Migrate from PaLM to Gemini model]] — Compares PaLM text-bison and gemini-2.5-flash with Vertex AI EvalTask for summarization migration.
- [[gemini-evaluation-evaltask-approach-compare-generative-ai-models|Compare Generative AI Models]] — Evaluates Gemini models on summarization with Vertex AI Gen AI Evaluation Service.
- [[gemini-evaluation-evaltask-approach-customize-model-based-metrics|Customize Model-based Metrics to Evaluate a Gen AI model]] — Shows how to customize Vertex AI Gen AI Evaluation model-based metrics for Gemini summarization outputs.
- [[gemini-evaluation-evaltask-approach-enhancing-quality-and-explainability-with-eval|Enhancing quality and explainability with Vertex AI Evaluation]] — Ranks Gemini answers with Vertex AI pairwise and pointwise evaluation explanations.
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
- [[gemini-evaluation-evaluating-observability-datasets|Using Gen AI Evaluation SDK for Google Observability Gen AI multi-modal datasets]] — Evaluates Google Observability multimodal Gen AI data from GCS using Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-evaluating-third-party-llms-vertex-ai-gen-ai-eval-sdk|Evaluating Third-Party LLMs with the Vertex AI Gen AI Evaluation SDK]] — Evaluates third-party, MaaS, BYOM, and Gemini models with Vertex AI Gen AI Evaluation.
- [[gemini-evaluation-model-migration-with-gen-ai-eval|Migrating Foundation Models: A Practical Guide with Gen AI Evaluation Serivce]] — Compares model migration candidates with Vertex AI Gen AI Evaluation and prompt optimization workflows.
- [[gemini-evaluation-multi-agent-evals-with-arize-and-crewai|Overview]] — Evaluates a CrewAI research crew with Phoenix tracing and Vertex AI trajectory metrics.
- [[gemini-evaluation-quick-start-gen-ai-eval|Getting Started: Quick Gen AI Evaluation]] — Evaluates gemini-2.5-flash responses with Vertex AI Gen AI Eval Service using a default quality rubric.
- [[gemini-logging-intro-request-response-logging|Intro to Request and Response Logging with Gemini]] — Shows how to enable Gemini request-response logging to BigQuery, query logs, and disable logging.
- [[gemini-multimodal-dataset-intro-vertex-ai-multimodal-dataset|Intro to Agent Platform Multimodal Datasets]] — Builds Agent Platform multimodal datasets for Gemini tuning validation, resource estimates, tuning, and batch prediction.
- [[gemini-orchestration-llamaindex-workflows|LlamaIndex RAG Workflows using Gemini and Firestore]] — Builds a LlamaIndex RAG workflow with Gemini, Vertex embeddings, and Firestore storage.
- [[gemini-prompts-examples-chain-of-thought-react|Chain of Thought & ReAct]] — Demonstrates CoT prompting and ReAct agents with Vertex AI, LangChain, Wikipedia, and BigQuery.
- [[gemini-prompts-examples-question-answering|Question Answering with Generative Models on Vertex AI]] — Shows prompt patterns for Gemini question answering on Vertex AI, including simple fuzzy evaluation.
- [[gemini-prompts-examples-text-classification|Text Classification with Generative Models on Vertex AI]] — Classifies text with Gemini on Vertex AI using zero-shot, few-shot, and evaluation workflows.
- [[gemini-prompts-examples-text-extraction|Text Extraction with Generative Models on Vertex AI]] — Uses Gemini on Vertex AI to extract structured facts from text with constrained and few-shot prompts.
- [[gemini-prompts-examples-text-summarization|Text Summarization with Generative Models on Vertex AI]] — Demonstrates Gemini text summarization prompts on Vertex AI and evaluates summaries with ROUGE.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer|Get Started with Vertex AI Prompt Optimizer]] — Shows zero-shot and data-driven prompt optimization with Vertex AI Prompt Optimizer.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-custom-metric|Get started with Vertex Prompt Optimizer - Custom metric]] — Optimizes a Gemini prompt with Vertex AI Prompt Optimizer using a custom Cloud Function metric.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-long-prompt|Get Started with Vertex AI Prompt Optimizer - Long prompt]] — Runs Vertex AI Prompt Optimizer to improve a long Gemini prompt using data-driven evaluation.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-multimodality|Get Started with Vertex AI Prompt Optimizer - Multimodality]] — Optimizes a multimodal Gemini prompt with Vertex AI Prompt Optimizer on MathVista image QA.
- [[gemini-prompts-prompt-optimizer-get-started-with-vertex-ai-prompt-optimizer-tool-usage|Get Started with Vertex AI Prompt Optimizer - Tool usage]] — Optimizes a Gemini tool-calling system instruction with Vertex AI Prompt Optimizer data-driven mode.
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
- [[gemini-responsible-ai-react-rag-attacks-mitigations-examples|Gen AI and LLM Security - ReAct and RAG attacks & mitigations]] — Demonstrates ReAct and RAG prompt-injection attacks with Gemini and simple mitigations.
- [[gemini-sample-apps-photo-discovery-ag-web-ag-setup-re|Building a photo recognition agent: Agent Engine setup]] — Sets up and deploys a Gemini LangChain agent on Agent Engine with Wikipedia and Vertex AI Search tools.
- [[gemini-tuning-dpo-gemini-data-prep-tuning|Prepare High-Quality Preference Data for Gemini 2.5]] — Prepares and filters Gemini preference data with Vertex AI Gen AI Evaluation SDK for DPO and SFT.
- [[gemini-tuning-dpo-gemini-get-started|Get Started with Gemini Preference Optimization]] — Tunes Gemini 2.5 Flash with human preference data using Vertex AI preference optimization.
- [[gemini-tuning-sft-gemini-automatic-evaluation|Supervised Fine-Tuning with integrated Gen AI Evaluation]] — Fine-tunes gemini-2.5-flash with automatic Gen AI Evaluation metrics at each checkpoint.
- [[gemini-tuning-sft-gemini-on-image-captioning|Supervised Fine Tuning with Gemini 2.5 Flash for Image Captioning]] — Fine-tunes Gemini 2.5 Flash on GCS image-caption pairs and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-on-multiple-images|Supervised Fine Tuning with Gemini 2.0 Flash for change detection using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on paired images for spot-the-difference change detection.
- [[gemini-tuning-sft-gemini-predictive-maintenance|Supervised Fine-tuning Gemini 2.5 Flash for Predictive Maintenance]] — Fine-tunes Gemini 2.5 Flash on simulated sensor data to classify equipment maintenance status.
- [[gemini-tuning-sft-gemini-qa|Supervised fine-tuning with Gemini 2.0 Flash for Q&A using the Google Gen AI SDK]] — Fine-tunes Gemini 2.0 Flash on SQuAD Q&A with Vertex AI supervised tuning and evaluates EM/F1 gains.
- [[gemini-tuning-sft-gemini-summarization|Supervised Fine Tuning with Gemini 2.5 Flash for Article Summarization]] — Fine-tunes Gemini 2.5 Flash on WikiLingua article summaries and evaluates ROUGE before and after tuning.
- [[gemini-tuning-sft-gemini-visual-defect-detection|Supervised Fine-tuning Gemini 2.5 Flash for Visual Defect Detection]] — Fine-tunes Gemini 2.5 Flash on image-based manufacturing defect classification.
- [[gemini-use-cases-applying-llms-to-data-gemini-and-documentai-for-entity-extraction-test-document-ai-gemini|Test Document AI Gemini]] — Compares Document AI entity extraction with Gemini-based extraction on a PDF.
- [[gemini-use-cases-code-code-retrieval-augmented-generation|Use Retrieval Augmented Generation (RAG) with Gemini API]] — Builds a LangChain RAG pipeline over GitHub code notebooks using Gemini and Vertex AI embeddings.
- [[gemini-use-cases-code-code-scanning-and-vulnerability-detection|Code Vulnerability Scanning & Automated Remediation using Gemini API in Vertex AI (Gemini 2.0)]] — Scans Python files from GCS with Gemini 2.0 Flash and exports vulnerability reports to CSV and JSON.
- [[gemini-use-cases-document-processing-doc-parsing-with-llamaindex-and-llamaparse|Comparing LlamaIndex and LlamaParse for Dense Document Questioning Answering on Vertex AI]] — Compares LlamaIndex and LlamaParse RAG parsing methods for dense 10-Q document QA on Vertex AI.
- [[gemini-use-cases-document-processing-summarization-large-documents-langchain|Text Summarization of Large Documents using LangChain 🦜🔗]] — Summarizes large PDFs with LangChain and Gemini using stuff, map-reduce, and refine chains.
- [[gemini-use-cases-graphrag-graph-rag-spanner-sdk-adk|GraphRAG on Google Cloud With Spanner and Vertex AI Agent Engine]] — Builds a GraphRAG Q&A agent with Spanner Graph, Gemini, ADK, and Vertex AI Agent Engine.
- [[gemini-use-cases-marketing-creative-content-generation|Creative Content Generation with Gemini in Vertex AI and Imagen]] — Generates and personalizes GShoe marketing copy with Gemini, then outpaints product images with Imagen.
- [[gemini-use-cases-multimodal-data-curation-semantic-deduplication|Data Curation Pipeline: Splitting and Transcoding]] — Deduplicates video clips using video embeddings and BigQuery vector search.
- [[gemini-use-cases-retail-product-attributes-extraction|Product attributes extraction and detailed descriptions from images using Gemini 2.0]] — Extract product attributes and detailed retail descriptions from images with Gemini 2.0 on Vertex AI.
- [[gemini-use-cases-retrieval-augmented-generation-rag-based-on-sensitive-data-protection-using-faker|RAG Based on Sensitive Data Protection using Faker]] — Builds a RAG flow that anonymizes PII with Cloud DLP, Faker, Firestore, Chroma, and Gemini.
- [[gemini-use-cases-retrieval-augmented-generation-intra-knowledge-qna|Intra Knowledge QnA]] — Builds a Vertex AI and LangChain RAG Q&A app over an IRS PDF using Chroma embeddings.
- [[gemini-use-cases-retrieval-augmented-generation-llamaindex-rag|Leverage LlamaIndex with Vertex AI Vector Search to perform question answering RAG]] — Builds LlamaIndex RAG on Vertex AI Vector Search, compares prompts, and adds multi-document agents.
- [[gemini-use-cases-retrieval-augmented-generation-rag-embeddings-and-index-with-alloydb|Retrieval Augmented Generation(RAG) with AlloyDB]] — Builds a RAG workflow over patent abstracts using AlloyDB vector search and Gemini on Vertex AI.
- [[gemini-use-cases-retrieval-augmented-generation-rag-qna-with-bq-and-featurestore|Building a Gen AI RAG application with Vertex AI Feature Store and BigQuery]] — Builds a LangChain RAG Q&A app using BigQuery Vector Search and Vertex AI Feature Store.
- [[gemini-use-cases-retrieval-augmented-generation-rag-vector-embedding-in-bigquery|Augment Gemini Output with Vector Embeddings from BigQuery]] — Builds BigQuery vector-search RAG over patent abstracts and uses Gemini to generate project ideas.
- [[gemini-use-cases-retrieval-augmented-generation-retail-warranty-claim-chatbot|Building a Multimodal Chatbot for Warranty Claims using Gemini and Vector Search in Vertex AI]] — Builds a multimodal warranty-claims chatbot with Gemini, RAG, Vector Search, and function calling.
- [[gemini-use-cases-retrieval-augmented-generation-scalable-rag-with-bigframes|Production & Scalable RAG Pipeline Using BigFrames]] — Builds a scalable BigFrames RAG pipeline over Stack Overflow data with BigQuery, Vertex AI, and LangChain.

### Open Models (20)
- [[open-models-benchmarking-eagle-on-vertex-ai|Accelerate LLM Inference with EAGLE Speculative Decoding on Vertex AI]] — Benchmarks EAGLE speculative decoding for Llama 4 Scout on Vertex AI against a baseline endpoint.
- [[open-models-evaluation-evaluate-open-models-byod|Qwen 3 evaluation - Bring your own data eval]] — Compares fine-tuned and base Qwen 3 medical summaries using Vertex AI pairwise evaluation.
- [[open-models-evaluation-vertex-ai-tgi-evaluate-llm-with-open-judge|Using open autorater for running evaluations with Vertex AI Gen AI Evaluation]] — Deploys Selene as an open judge on Vertex AI and uses Gen AI Evaluation to score LLM responses.
- [[open-models-evaluation-vertex-ai-tgi-gemma-with-genai-evaluation|Hugging Face DLCs: Using Gemma for running evaluations with Vertex AI Gen AI Evaluation]] — Deploys Gemma 2 on Vertex AI TGI and evaluates summarization with Gen AI Evaluation.
- [[open-models-fine-tuning-get-started-with-oss-tuning-on-vertexai|MetaMath with Vertex AI Open Source Model Tuning]] — Fine-tunes a Llama 3.1 8B model on MetaMathQA using Vertex AI managed tuning.
- [[open-models-fine-tuning-vertex-ai-trl-fine-tuning-gemma|Hugging Face DLCs: Fine-tuning Gemma with Transformer Reinforcement Learning (TRL) on Vertex AI]] — Fine-tunes google/gemma-2b with TRL SFT and LoRA in a Vertex AI custom container job.
- [[open-models-get-started-with-model-garden-sdk|Get started with Vertex AI Model Garden SDK]] — Deploy and test open models on Vertex AI with the Model Garden SDK.
- [[open-models-get-started-with-model-garden-sdk-custom-import|Import, Deploy, and Serve custom open models on Vertex AI using Vertex AI Model Garden SDK.]] — Imports Hugging Face open-model weights to GCS, deploys them on Vertex AI, and serves predictions.
- [[open-models-get-started-with-model-garden-terraform-deployment|Get started with Model Garden Terraform Deployment]] — Deploys Model Garden and Hugging Face open models to Vertex AI endpoints with Terraform.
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

### Vertex AI Search (7)
- [[search-custom-embeddings-custom-embeddings|Custom Embeddings with Vertex AI Search]] — Builds a Vertex AI Search app using custom text-embedding-005 embeddings from Stack Overflow data.
- [[search-gemini-enterprise-gemini-enterprise-eval|Gemini Enterprise answer eval using BLEU, ROUGE, BERT, Similarity Score]] — Evaluates Gemini Enterprise answers against a golden dataset with NLP metrics and saves results.
- [[search-gemini-enterprise-gemini-enterprise-prompt-management|Gemini Enterprise custom agent with prompt management]] — Builds a Gemini Enterprise ADK SQL agent using Vertex AI Prompt Management and schema file context.
- [[search-gemini-enterprise-oss-model-with-gemini-enterprise|Open Source Models (Gemma) as a agent with Gemini Enterprise]] — Deploys Gemma on Cloud Run, wraps it with ADK, deploys to Agent Engine, and registers it in Gemini Enterprise.
- [[search-tuning-vertexai-search-tuning|Search tuning in Vertex AI Search]] — Tunes Vertex AI Search with JSONL/TSV Q&A data and tests a search app over Cloud Storage PDFs.
- [[search-vertexai-search-options-vertex-ai-search-website-summary|Q&A Chatbot with Vertex AI Search for summarized website results without advanced indexing]] — Builds a Q&A flow that searches a Vertex AI Search website data store, fetches the top page, and summarizes it with Gemini.
- [[search-vertexai-search-options-vertexai-search-options|Building Search Applications with Vertex AI Search]] — Builds Vertex AI Search workflows using Search API, Gemini grounding, and LangChain retrieval.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
