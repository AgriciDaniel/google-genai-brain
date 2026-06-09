---
type: best-practices
concept: Vision
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Vision — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Vision]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[embeddings-large-embs-generation-for-vvs|Handling large-scale embedding generation for Agent Platform Vector Search]]**
- Throttle API calls to stay within embedding quota limits.
- Use multithreading to reduce latency impact and improve quota utilization.
- Checkpoint generated embeddings periodically to Cloud Storage.
- Record errors to a log file during long-running jobs.
- Use moderate text batch sizes such as 20 instead of always using the maximum 250.

---
_Back to [[Vision]] · [[Best Practices|Best Practices Map]]_
