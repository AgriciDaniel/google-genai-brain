---
type: entity
kind: service
tags:
  - entity
official_docs: "https://cloud.google.com/bigquery/docs/generative-ai-overview"
used_by: 41
updated: 2026-06-09
---

# BigQuery

> [!info] Google Cloud's serverless data warehouse. Used in this repo for vector storage, BigQuery ML generative functions, and as a grounding/RAG data source.  ·  [Official docs](https://cloud.google.com/bigquery/docs/generative-ai-overview)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Vertex AI Search]] · [[Embeddings & Vector Search]] · [[Vision]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 41 notebooks

### Agents & ADK (5)
- [[agents-agent-engine-tutorial-get-started-with-cloud-api-registry|Get started with Cloud API Registry on Vertex AI Agent Engine]] — Builds and deploys an ADK BigQuery data analyst agent using Cloud API Registry on Vertex AI Agent Engine.
- [[agents-gemini-data-analytics-a2a-http-sample|Gemini Data Analytics: A2A HTTP API Sample]] — Calls Gemini Data Analytics DataA2AService over HTTP for agent cards, messages, artifacts, and cancellation.
- [[agents-gemini-data-analytics-a2a-sdk-sample|Gemini Data Analytics: A2A SDK API Sample]] — Uses the A2A Python SDK to send synchronous-style requests to Gemini Data Analytics.
- [[agents-gemini-data-analytics-intro-gemini-data-analytics-http|Intro to Gemini Data Analytics]] — Shows REST-based Gemini Data Analytics agents over BigQuery, Looker, or Looker Studio data.
- [[agents-gemini-data-analytics-intro-gemini-data-analytics-sdk|Intro to Gemini Data Analytics]] — Shows how to create Gemini Data Analytics agents over BigQuery, Looker, or Looker Studio and chat with them.

### Embeddings & Vector Search (6)
- [[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]] — Builds ADK agent anomaly detection with Gemini baselines, Vector Search scoring, and tiered audits.
- [[embeddings-bigquery-import|Import from BigQuery into Vector Search]] — Imports BigQuery embedding rows into a Vertex AI Vector Search index using the import REST API.
- [[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]] — Generate BigQuery embeddings with Gemini and a deployed OSS E5 model.
- [[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]] — Builds text embeddings from Stack Overflow titles and serves semantic search with Vector Search.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-audit-logs|Log Anomaly Detection & Investigation with Text Embeddings + BigQuery Vector Search]] — Detects audit log anomalies using text-embedding-005 embeddings and BigQuery VECTOR_SEARCH.
- [[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-infra-logs|Anomaly Detection of Infrastructure Logs using Gemini and BigQuery Vector Search]] — Detects HDFS log anomalies with Gemini summaries, text embeddings, and BigQuery Vector Search.

### Gemini (24)
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.
- [[gemini-batch-prediction-intro-batch-prediction|Intro to Batch Inference with the Gemini API]] — Runs Gemini batch inference jobs using Cloud Storage and BigQuery inputs and outputs.
- [[gemini-batch-prediction-monitor-batch-prediction-gemini-api|Monitor batch prediction with Gemini API]] — Orchestrates and monitors Gemini batch predictions with Vertex AI Pipelines and BigQuery output.
- [[gemini-evaluation-evaltask-approach-evaluating-prompts-at-scale-with-gemini-batch-prediction-api|Evaluating prompts at scale with Gemini Batch Prediction API]] — Evaluates Gemini image-classification prompts at scale with Batch Prediction and BigQuery.
- [[gemini-logging-intro-request-response-logging|Intro to Request and Response Logging with Gemini]] — Shows how to enable Gemini request-response logging to BigQuery, query logs, and disable logging.
- [[gemini-mcp-intro-to-mcp|Intro to Model Context Protocol (MCP) integration with Vertex AI]] — Shows how to connect Gemini on Vertex AI to custom and prebuilt MCP servers.
- [[gemini-multimodal-dataset-intro-vertex-ai-multimodal-dataset|Intro to Agent Platform Multimodal Datasets]] — Builds Agent Platform multimodal datasets for Gemini tuning validation, resource estimates, tuning, and batch prediction.
- [[gemini-prompts-examples-chain-of-thought-react|Chain of Thought & ReAct]] — Demonstrates CoT prompting and ReAct agents with Vertex AI, LangChain, Wikipedia, and BigQuery.
- [[gemini-rag-engine-rag-engine-feature-store|Vertex AI RAG Engine with Vertex AI Feature Store]] — Builds a Vertex AI RAG Engine corpus backed by Vertex AI Feature Store and queries it with Gemini.
- [[gemini-use-cases-applying-llms-to-data-ai-assisted-data-science-ai-assisted-data-science|AI-Assisted Data Science Workflows in BigQuery]] — Builds a BigQuery multimodal housing workflow with Gemini enrichment, BQML clustering, and vector search.
- [[gemini-use-cases-applying-llms-to-data-analyze-poster-images-in-bigquery-poster-image-analysis|Analyzing movie posters in BigQuery with Gemini]] — Analyzes movie poster images in BigQuery with Gemini, embeddings, and vector search.
- [[gemini-use-cases-applying-llms-to-data-bigquery-ai-operators|Semantic Analysis in BigQuery with AI Functions]] — Uses BigQuery AI functions with Gemini to rank, classify, filter, join, and enrich pet product data.
- [[gemini-use-cases-applying-llms-to-data-bigquery-dataframes-ml-drug-name-generation|BigQuery DataFrames ML: Prescription Drug Name Generation]] — Generates pharmaceutical brand name ideas with BigQuery DataFrames ML and Gemini.
- [[gemini-use-cases-applying-llms-to-data-bigquery-embeddings-vector-search|Text + multimodal embedding generation and vector search in BigQuery]] — Builds text and image embeddings in BigQuery for semantic product search.
- [[gemini-use-cases-applying-llms-to-data-bigquery-generative-ai-intro|Introduction to Generative AI functions in BigQuery]] — Introduces BigQuery generative AI functions for SQL-based text analysis and forecasting.
- [[gemini-use-cases-applying-llms-to-data-multimodal-analysis-bigquery-analyze-multimodal-data-bigquery|Analyze Multimodal Data in BigQuery]] — Shows BigQuery multimodal analysis over structured tables and GCS media using ObjectRefs and Gemini.
- [[gemini-use-cases-applying-llms-to-data-semantic-search-in-bigquery-stackoverflow-questions-semantic-search|Performing Semantic Search in BigQuery]] — Builds semantic search over Stack Overflow questions in BigQuery with Vertex AI text embeddings.
- [[gemini-use-cases-document-processing-patents-understanding|Patents Document Understanding with Gemini]] — Uses Gemini batch prediction on Vertex AI to extract structured fields and figure boxes from patent PDFs.
- [[gemini-use-cases-multimodal-data-curation-semantic-deduplication|Data Curation Pipeline: Splitting and Transcoding]] — Deduplicates video clips using video embeddings and BigQuery vector search.
- [[gemini-use-cases-retrieval-augmented-generation-rag-embeddings-and-index-with-alloydb|Retrieval Augmented Generation(RAG) with AlloyDB]] — Builds a RAG workflow over patent abstracts using AlloyDB vector search and Gemini on Vertex AI.
- [[gemini-use-cases-retrieval-augmented-generation-rag-qna-with-bq-and-featurestore|Building a Gen AI RAG application with Vertex AI Feature Store and BigQuery]] — Builds a LangChain RAG Q&A app using BigQuery Vector Search and Vertex AI Feature Store.
- [[gemini-use-cases-retrieval-augmented-generation-rag-vector-embedding-in-bigquery|Augment Gemini Output with Vector Embeddings from BigQuery]] — Builds BigQuery vector-search RAG over patent abstracts and uses Gemini to generate project ideas.
- [[gemini-use-cases-retrieval-augmented-generation-rag-with-bigquery|Run RAG Pipelines in BigQuery with BQML and Vector Search]] — Builds a BigQuery RAG pipeline over a PDF using Document AI, embeddings, vector search, and Gemini.
- [[gemini-use-cases-retrieval-augmented-generation-scalable-rag-with-bigframes|Production & Scalable RAG Pipeline Using BigFrames]] — Builds a scalable BigFrames RAG pipeline over Stack Overflow data with BigQuery, Vertex AI, and LangChain.

### Open Models (2)
- [[open-models-serving-vertex-ai-ollama-gemma2-rag-agent|Running a Gemma 2-based agentic RAG with Ollama on Vertex AI and LangGraph]] — Deploys a Gemma 2 Ollama container on Vertex AI and uses it in a LangGraph SQL RAG agent.
- [[open-models-use-cases-bigquery-ml-llama-inference|Use Any OSS Gen AI Model Against Your BigQuery Data]] — Deploys Llama 3.3 70B on Vertex AI and calls it from BigQuery ML for medical transcript analytics.

### SDK (1)
- [[sdk-intro-genai-sdk|Getting started with Google Generative AI using the Gen AI SDK]] — Introduces Google Gen AI SDK on Vertex AI for Gemini prompts, tools, caching, batches, and embeddings.

### Vertex AI Search (3)
- [[search-custom-embeddings-custom-embeddings|Custom Embeddings with Vertex AI Search]] — Builds a Vertex AI Search app using custom text-embedding-005 embeddings from Stack Overflow data.
- [[search-gemini-enterprise-gemini-enterprise-eval|Gemini Enterprise answer eval using BLEU, ROUGE, BERT, Similarity Score]] — Evaluates Gemini Enterprise answers against a golden dataset with NLP metrics and saves results.
- [[search-gemini-enterprise-mcp-with-gemini-enterprise|MCP Server with Gemini Enterprise]] — Builds an MCP HR leave tool on Cloud Run, connects it to an ADK Gemini agent, and registers it with Gemini Enterprise.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
