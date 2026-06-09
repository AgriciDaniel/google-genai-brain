---
type: best-practices
concept: Gemini Capabilities
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Gemini Capabilities — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Gemini Capabilities]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Keep model configuration explicit per request with GenerateContentConfig, system_instruction, safety_settings, tools, response_schema, response_mime_type, generation parameters, and model-selection or thinking controls.
- Use structured output for downstream systems by setting response_mime_type to application/json, defining response_schema or response_json_schema, marking required fields, allowing nullable fields when context may be missing, and validating parsed results.
- Use low temperature or temperature=0 for deterministic extraction, classification, tool-calling, and code-execution examples; keep Gemini 3+ sampling defaults when the notebook recommends default temperature behavior.
- Preserve full model response content in manual function-calling or tool histories so thought signatures are retained; prefer SDK chat history or automatic function calling when possible.
- Declare tools with clear FunctionDeclaration names, descriptions, typed parameters, required fields, and allowed function modes; execute tools only in trusted application code and verify function call names before dispatch.
- Use grounding when factuality matters: inspect grounding metadata, citations, search queries, retrieval queries, and grounding chunks, and choose Google Search, Enterprise Web Search, Maps, Vertex AI Search, or internal context based on compliance and data needs.
- Count or compute tokens before long-context or large multimodal requests, tune media_resolution for cost and latency, and use context caching for repeated large prefixes or shared documents.
- Use context caching deliberately: put large common content at the beginning of prompts, verify cached_content_token_count, set ttl or expire_time, remember caches are model-specific, and delete cached content when unused.
- For multimodal inputs, use Part.from_uri or file_data with explicit MIME types for Cloud Storage/public URIs and Part.from_bytes or inline_data for local files; include text context so media is grounded in user intent.
- For embeddings and retrieval, match query and document dimensionality, use the correct task type such as RETRIEVAL_QUERY, RETRIEVAL_DOCUMENT, or CLUSTERING, and rank with efficient dot product or cosine similarity.
- For batch and pipeline workflows, use timestamped output locations, poll jobs until terminal states, sample large outputs from BigQuery, persist intermediate tables, and add notification or monitoring logic when built-in completion alerts are unavailable.
- For memory-enabled agents, scope memories with a unique USER_ID, preload relevant memory at the start of a turn, explicitly add completed sessions to Memory Bank, and instruct the agent not to invent missing memories.
- For speech generation, choose Cloud Text-to-Speech when output encoding or bidirectional streaming matters, choose Agent Platform when already using Gemini-TTS there, and assign voices with multi_speaker_voice_config or per-line synthesis as required.
- Evaluate model behavior with reference data, custom task metrics, pairwise or pointwise Vertex AI Evaluation, schema-validity checks, extraction accuracy, DeepDiff-style inspection, and repeated model comparisons over the same inputs.
- Clean up billable resources such as Agent Engines, batch jobs, context caches, Vertex AI experiments, Cloud Storage buckets, BigQuery datasets, pipelines, data stores, and prompt optimizer artifacts after tutorials or experiments.

## Avoid this

- Running notebooks before enabling the required APIs or configuring authentication, project ID, location, quota project, staging bucket, service accounts, or environment variables.
- Assuming all features work globally or in every region; Text-to-Speech voices, Gemini-TTS, context caching, BigQuery datasets, Enterprise Web Search, batch prediction, tuning, and model access can be region- or allowlist-dependent.
- Mixing incompatible thinking controls, such as using Gemini 3 thinking_level with legacy thinking_budget, or assuming thinking can be turned off for models where it cannot.
- Dropping thought signatures or previous candidate content during manual function calling, which can cause later API requests to fail with missing thought_signature errors.
- Treating model tool calls as automatically executed; the application must run external functions, handle parallel or chained calls, and send function responses back to the model.
- Ignoring finish_reason, safety_ratings, missing candidates, or response.text being None when safety filters block content.
- Using mismatched schemas, optional fields, unsupported OpenAPI schema fields, missing required fields, or exact string matching for structured output evaluation when custom accuracy metrics are more robust.
- Exceeding modality limits or using unsupported input formats, such as too many images, long PDFs, long audio/video, inaccessible Cloud Storage/public URIs, missing MIME types, or incompatible embedding dimensionality.

## From the notebooks

**[[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]]**
- Use managed topics for common memory categories and custom topics for domain-specific memory extraction.
- Provide text context alongside file_data so multimodal memories are grounded in user intent.
- Scope generated memories with user_id.
- Use PreloadMemoryTool so relevant memories are fetched at the start of a conversation turn.
- Instruct the agent not to make up facts when memories are unavailable.

---
_Back to [[Gemini Capabilities]] · [[Best Practices|Best Practices Map]]_
