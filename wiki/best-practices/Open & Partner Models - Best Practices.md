---
type: best-practices
concept: "Open & Partner Models"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Open & Partner Models — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Open & Partner Models]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]]**
- Create a dedicated BigQuery dataset for demo tables and models.
- Filter out NULL text values before calling ML.GENERATE_EMBEDDING.
- Use the same ML.GENERATE_EMBEDDING interface for managed Gemini and deployed OSS remote models.
- Adjust min_replica_count, max_replica_count, and machine_type to balance scalability and cost.
- For batch workloads, deploy the OSS model, run inference, then immediately undeploy it.

---
_Back to [[Open & Partner Models]] · [[Best Practices|Best Practices Map]]_
