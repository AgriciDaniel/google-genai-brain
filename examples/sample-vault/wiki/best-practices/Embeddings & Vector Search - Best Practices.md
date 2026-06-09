---
type: best-practices
concept: "Embeddings & Vector Search"
tags:
  - best-practices
notebooks: 4
updated: 2026-06-09
---

# Embeddings & Vector Search — Best Practices

> [!tip] Distilled from 4 notebooks tagged [[Embeddings & Vector Search]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use the same embedding model, dimensionality, and compatible distance measure for stored vectors and query vectors.
- Choose task types deliberately, such as RETRIEVAL_DOCUMENT for indexed content, QUESTION_ANSWERING or RETRIEVAL_QUERY for questions, SEMANTIC_SIMILARITY for similarity baselines, and CLUSTERING for clustering-style anomaly detection.
- Match index dimensions to embedding output dimensionality; specify output_dimensionality when lower storage cost or faster search is acceptable.
- Batch embedding, import, upsert, update, delete, and search operations where supported, while respecting per-request limits such as maximum texts, tokens, or datapoints.
- Throttle embedding and generation traffic, use retries with exponential backoff, checkpoint long-running embedding jobs, and log per-item errors so large jobs can resume.
- Clean, normalize, and enrich source data before embedding, including removing null or blank text, combining relevant fields, converting HTML to Markdown, normalizing log fields, and preserving metadata such as source URI, page, chunk, and document name.
- Use chunk_size and chunk_overlap for document corpora, then tune them with retrieval metrics instead of assuming one universal setting.
- Store embeddings and intermediate outputs in durable systems such as BigQuery, Cloud Storage, or a vector store so workflows are reproducible and do not require repeated model calls.
- Use metadata filters, restricts, numeric restricts, output_fields, or filter columns to constrain retrieval and control returned fields.
- Verify index readiness before relying on search results by polling long-running operations, checking VECTOR_INDEXES coverage, last_refresh_time, deployment state, sync status, or list_files output.
- Evaluate retrieval quality with recall@k, precision@k, nDCG@k, Mean Reciprocal Rank, distance distributions, source-node inspection, or answer keys with citations.
- For RAG, ground generation in retrieved context, instruct the model to answer only from provided sources, include source citations, and inspect retrieved context directly during debugging.
- Use hybrid dense and sparse search when semantic search alone may miss exact product names, SKUs, proprietary terms, or out-of-domain keywords; tune rrf_ranking_alpha for dense versus sparse weighting.
- Use managed services such as Vertex AI Vector Search, BigQuery VECTOR_SEARCH, Vertex AI Search, RAG Engine, Feature Store, or AlloyDB for scalable production retrieval instead of local FAISS or notebook-only stores.
- Delete or undeploy unused indexes, endpoints, collections, corpora, buckets, datasets, connections, Feature Store resources, endpoints, and model deployments to avoid ongoing charges.

## Avoid this

- Creating an index with dimensions, task type assumptions, or distance settings that do not match the embeddings used for queries and stored datapoints.
- Assuming long-running index creation, deployment, import, sync, or vector index population is complete without polling or checking readiness fields.
- Ignoring quotas and batch limits, which can cause ResourceExhausted errors, timeouts, partial failures, or very long notebook runs.
- Leaving billable resources such as Vector Search endpoints, indexes, collections, Cloud Storage buckets, BigQuery datasets, Feature Stores, AlloyDB clusters, or deployed OSS endpoints running after tutorials.
- Using semantic search alone when keyword, SKU, codenames, sparse signals, filters, reranking, or hybrid search are needed for quality.
- Embedding sensitive data before anonymization, or failing to check both inputs and outputs when using embeddings in security-sensitive RAG flows.
- Running notebooks without required API enablement, billing, authentication, region setup, Cloud resource connections, or IAM grants for service accounts.
- Treating sample thresholds, top-k values, chunk settings, distance thresholds, or small synthetic datasets as production-ready without evaluation and tuning.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]]**
- Use a stable user_id scope to retrieve memories for a specific guest.
- Store the complete conversation in a session before generating memories.
- Use scope-based retrieval for complete profiles or small memory sets.
- Use similarity search for specific questions, many memories, fast targeted responses, or conversational context.
- Delete the Agent Engine and memories after the tutorial to avoid charges.

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

**[[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]]**
- Create a dedicated BigQuery dataset for demo tables and models.
- Filter out NULL text values before calling ML.GENERATE_EMBEDDING.
- Use the same ML.GENERATE_EMBEDDING interface for managed Gemini and deployed OSS remote models.
- Adjust min_replica_count, max_replica_count, and machine_type to balance scalability and cost.
- For batch workloads, deploy the OSS model, run inference, then immediately undeploy it.

**[[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]]**
- Prepare corpus, query, and labels files in the format required by embedding tuning.
- Split labels into train and test sets before running the tuning pipeline.
- Use a timestamped Cloud Storage path for tuning artifacts.
- Evaluate tuned embeddings with pipeline-produced NDCG metrics.
- Create cleanup flags for endpoint, model, job, bucket objects, and local tutorial files.

---
_Back to [[Embeddings & Vector Search]] · [[Best Practices|Best Practices Map]]_
