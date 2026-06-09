---
type: best-practices
concept: "RAG & Grounding"
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# RAG & Grounding — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[RAG & Grounding]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use managed retrieval services such as Vertex AI RAG Engine, Vertex AI Search, Agent Platform Vector Search, or managed database vector stores when scalability, latency, IAM, and infrastructure management matter.
- Use the same embedding model and compatible dimensionality for document chunks, indexed vectors, and query embeddings; verify vector dimensions and distance measures match the backend.
- Choose embedding task types deliberately, such as RETRIEVAL_DOCUMENT for indexed documents and QUESTION_ANSWERING or RETRIEVAL_QUERY for user questions, instead of treating all embeddings as generic similarity embeddings.
- Configure chunk_size, chunk_overlap, top_k, similarity_top_k, vector_distance_threshold, and filters based on retrieval metrics rather than defaults.
- Preserve source metadata such as page number, chunk number, file path, URI, document ID, graph entity, or table key so generated answers can cite and debug their support.
- Inspect retrieval results directly before generation with tools such as rag.retrieval_query, search requests, source documents, grounding_chunks, grounding_supports, and url_context_metadata.
- Prompt the model to answer only from retrieved context when building grounded QA, and display citations or grounding metadata when the API returns them.
- Test retrieval functions and agents locally before deploying to Agent Engine, and pin deployment requirements to the same versions used in development notebooks.
- Use batch embedding and bulk import APIs, respect model request limits, and add exponential backoff or pacing for RESOURCE_EXHAUSTED and transient GenAI API errors.
- Evaluate both retrieval and generation quality with metrics such as recall@k, precision@k, nDCG@k, MRR, groundedness, accuracy, completeness, reference-free evaluation, and referenced evaluation when golden answers exist.
- Use structured schemas, Pydantic models, function declarations, and query parameters when grounding with tools or databases instead of allowing unconstrained SQL or free-form tool input.
- For internal or regulated content, prefer Vertex AI Search, Enterprise Web Search, URL context, or private retrieval backends over public web grounding when privacy, logging, or residency requirements matter.
- Scope long-term memory by user or application context, configure TTL, and store only meaningful extracted memories rather than indiscriminately persisting full conversations.
- Apply defense in depth against RAG and ReAct prompt injection, including strict tool input and output validation, OCR for hidden text when needed, low temperature for reproducibility, and user consent for dangerous operations.
- Clean up Agent Engine apps, RAG corpora, Vector Search indexes and endpoints, Cloud SQL instances, Feature Store resources, BigQuery datasets, Cloud Storage buckets, and search engines after tutorials or experiments to avoid unexpected costs.

## Avoid this

- Assuming retrieved context is available immediately after ingestion, indexing, memory generation, FeatureView sync, or Vector Search deployment; many notebooks note delays from seconds to tens of minutes.
- Using mismatched embedding dimensions, distance measures, task types, or models between indexed documents and query embeddings.
- Creating only a Vertex AI Search data store without the required search app or enabling required Enterprise and generative features for the grounding workflow.
- Relying on pretrained model knowledge instead of passing retrieved context, or failing to instruct the model to answer only from provided sources.
- Ignoring quotas and batching limits, which can cause embedding or generation calls to fail with rate-limit or RESOURCE_EXHAUSTED errors.
- Leaving billable resources running, including deployed agents, search engines, indexes, index endpoints, Cloud SQL instances, buckets, corpora, Workbench instances, and pipeline jobs.
- Changing Memory Bank scope keys or user_id scoping and then assuming previous memories should still be visible.
- Treating demo parsers, regex ReAct logic, preview APIs, experimental live APIs, or simple logprob heuristics as production-ready implementations.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-on-adk|Get started with Memory Bank on ADK]]**
- Use add_events_to_memory for production agents to stream recent events incrementally.
- Use add_session_to_memory at the end of a session when processing the whole session is acceptable.
- Provide both a memory tool on the Agent and a memory service on the Runner when using built-in ADK memory tools.
- Use callbacks to automate memory generation after turns.
- Use Agent Engine SDK generate with wait_for_completion when blocking memory generation is required.

**[[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]]**
- Prepare corpus, query, and labels files in the format required by embedding tuning.
- Split labels into train and test sets before running the tuning pipeline.
- Use a timestamped Cloud Storage path for tuning artifacts.
- Evaluate tuned embeddings with pipeline-produced NDCG metrics.
- Create cleanup flags for endpoint, model, job, bucket objects, and local tutorial files.

---
_Back to [[RAG & Grounding]] · [[Best Practices|Best Practices Map]]_
