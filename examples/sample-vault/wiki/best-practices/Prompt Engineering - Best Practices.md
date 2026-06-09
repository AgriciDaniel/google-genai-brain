---
type: best-practices
concept: Prompt Engineering
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Prompt Engineering — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Prompt Engineering]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Be concise, specific, grammatically clear, and ask one task at a time.
- Use system instructions to set durable behavior, guardrails, persona boundaries, output restrictions, and source-of-truth rules.
- Use zero-shot, one-shot, or few-shot prompting intentionally; keep examples representative and avoid overloading the prompt with too many examples.
- For grounded Q&A, extraction, RAG, and agents, explicitly instruct the model to use provided context, retrieved documents, tools, or visible evidence instead of prior knowledge.
- Use low temperature or temperature 0 for deterministic classification, extraction, SQL generation, medical coding, security demonstrations, and repeatable evaluations.
- For structured outputs, set response_mime_type to application/json and use response_schema, response_json_schema, Pydantic schemas, enums, or closed vocabularies where appropriate.
- Mark required fields explicitly and use nullable fields when the input may not contain enough information.
- Test prompts on one or a few examples before running batch prediction, optimizer jobs, long document summarization, or large-scale evaluation.
- Compare prompt variants with the same EvalTask dataset, metrics, model, and experiment configuration for fair results.
- Inspect explanations, raw autorater output, intermediate steps, source documents, and per-example failures, not only aggregate scores.
- Use prompt templates with dataset columns or runtime variables so prompts can be compiled, evaluated, versioned, and reused consistently.
- Use 50-100 distinct validation samples when running Vertex AI Prompt Optimizer for more reliable results.
- Store evaluation IDs, timestamps, prompt text, input URIs, model version, usage metadata, and results for traceability.
- Use external tools, retrieval, BigQuery, Healthcare NLP, Tavily search, or other APIs when the model lacks current, private, or domain-specific information.
- Apply layered safety controls, including input and output checks, DLP where relevant, safety settings, untrusted-file validation, mission checks, and human review for sensitive domains.

## Avoid this

- Assuming the model has real-time, private, or complete domain knowledge without retrieval, tools, or provided context.
- Relying on requested citations or confident wording as proof of factual grounding.
- Leaving fields optional by accident in structured output schemas or writing output instructions that contradict the schema.
- Parsing free-form markdown or regex output when JSON mode, schemas, enums, or closed vocabularies would be more robust.
- Using too many examples, poorly matched examples, or unbalanced examples that overfit or distort classification behavior.
- Launching batch prediction, optimization, tuning, or evaluation jobs before validating prompts and configs on small samples.
- Comparing prompts or models with different datasets, metrics, parameters, or model settings and treating the results as fair.
- Forgetting environment prerequisites such as project ID, location, authentication, API enablement, Cloud Storage buckets, IAM roles, quotas, runtime restarts, or billable resource cleanup.

## From the notebooks

**[[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]]**
- Use VoiceConfig with PrebuiltVoiceConfig to choose documented voice options.
- Use response_modalities=["AUDIO"] when requesting speech output.
- Use MultiSpeakerVoiceConfig with one SpeakerVoiceConfig per speaker for multi-speaker clips.
- Place audio tags immediately before the phrase or sentence they should influence.
- Avoid overusing audio tags and match them to natural changes in tone or pace.

---
_Back to [[Prompt Engineering]] · [[Best Practices|Best Practices Map]]_
