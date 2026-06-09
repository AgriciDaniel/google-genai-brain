---
type: best-practices
concept: Evaluation
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Evaluation — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Evaluation]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

---
_Back to [[Evaluation]] · [[Best Practices|Best Practices Map]]_
