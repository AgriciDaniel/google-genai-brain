---
type: best-practices
concept: Evaluation
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Evaluation — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Evaluation]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use a fixed dataset, metric set, prompt template, and experiment structure when comparing models, prompts, RAG outputs, or third-party systems.
- Initialize Vertex AI with explicit project and location values, preferably with GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_REGION fallbacks.
- Keep evaluation datasets structured and task-specific, with columns such as prompt, response, reference, context, instruction, intermediate_events, predicted_trajectory, and reference_trajectory as required.
- Run inference before evaluation when agent or model evaluation needs generated response columns, intermediate events, traces, or tool-call outputs.
- Define clear metric criteria and rating rubrics before running model-based or custom evaluations, and inspect MetricPromptTemplateExamples before customizing templates.
- Request structured JSON from autoraters and classifiers with response_mime_type, response_schema, or strict output formats, then parse and validate results explicitly.
- Inspect row-level results, explanations, raw outputs, rubric verdicts, and mismatches instead of relying only on aggregate scores.
- Use reference answers when available, and use reference-free groundedness or context-based evaluation when judging RAG answers without golden responses.
- For agents, evaluate single tool selection before full trajectories, then evaluate trajectory order, precision, recall, final response quality, latency, and failure rate separately.
- For RAG retrieval, use task-type embeddings appropriately and evaluate retrieval quality with ranking metrics such as Mean Reciprocal Rank.
- For multimodal image and video evaluation, generate rubrics from prompts, inspect generated questions and validator reliability, and use counterexample prompts to validate score behavior.
- Use batching, Cloud Storage JSONL, BigQuery joins, Dataflow pipelines, or asynchronous batch evaluation when evaluation volume is large.
- Throttle evaluation calls with evaluation_service_qps or RateLimiter utilities when quota or autorater QPS is a concern.
- Meta-evaluate autoraters against golden labels with agreement and correlation metrics before trusting them for important decisions.
- Clean up Vertex AI experiments, remote agents, staging buckets, pipeline jobs, and evaluation resources when notebooks are complete.

## Avoid this

- Running notebooks without enabling Vertex AI API, setting PROJECT_ID and LOCATION, authenticating in Colab, or restarting the runtime after package installation.
- Treating small demonstration datasets as rigorous benchmarks even though several notebooks recommend around 100 examples for stronger aggregate metrics.
- Comparing models or prompts with different datasets, prompt templates, metrics, regions, or experiment settings, which weakens the comparison.
- Passing incorrectly shaped datasets, mismatched column names, missing reference fields, or un-serialized JSON trajectories and tool calls into EvalTask.
- Trusting autorater output without strict schemas, parsing functions, raw-output inspection, or meta-evaluation against golden labels.
- Ignoring row-level failures, rubric verdicts, generated questions, validator reliability, or explanations and looking only at summary scores.
- Forgetting that agent deployments can take around 10 minutes and often require Cloud Storage staging, session inputs, returned intermediate steps, or AgentInfo metadata.
- Missing scale and environment constraints such as Cloud Storage destinations, service-account roles, online evaluation quotas, region-specific model availability, and GA versus preview SDK metric changes.

## From the notebooks

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

---
_Back to [[Evaluation]] · [[Best Practices|Best Practices Map]]_
