---
type: entity
kind: service
tags:
  - entity
official_docs: "https://cloud.google.com/bigquery/docs/generative-ai-overview"
used_by: 12
updated: 2026-06-09
---

# BigQuery

> [!info] Google Cloud's serverless data warehouse. Used in this repo for vector storage, BigQuery ML generative functions, and as a grounding/RAG data source.  ·  [Official docs](https://cloud.google.com/bigquery/docs/generative-ai-overview)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Embeddings & Vector Search]] · [[Evaluation]] · [[Open & Partner Models]] · [[Applied Use Cases]]

## Used in 12 notebooks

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

### Gemini (1)
- [[gemini-agents-genai-experience-concierge-agent-design-patterns-function-calling|Function Calling Agent]] — Builds a Gemini function-calling retail assistant over Cymbal Retail data in BigQuery.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
