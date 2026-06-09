---
type: best-practices
concept: "RAG & Grounding"
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# RAG & Grounding — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[RAG & Grounding]] in the GoogleCloudPlatform/generative-ai repository.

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
