---
type: best-practices
concept: Applied Use Cases
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Applied Use Cases — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Applied Use Cases]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Start every notebook workflow by validating project, billing, API enablement, authentication, quota project, location, and required IAM roles before making model or service calls.
- Use explicit system instructions, domain context, examples, glossary terms, golden queries, topic descriptions, and tool instructions so the model has the business and data context needed for reliable behavior.
- Constrain model outputs with response schemas, JSON MIME types, OpenAPI-style function parameters, typed BigQuery AI functions, or output_schema when downstream code must parse or query the result.
- Test tool functions, retrieval calls, BigQuery queries, and local agent behavior directly before wiring them into deployed agents, graphs, or multi-step orchestration.
- Use low temperature or fixed seeds where the workflow needs repeatable routing, classification, tool arguments, search-agent behavior, or evaluation outputs, while still accounting for possible variation.
- Ground answers in retrieved or connected data rather than pretrained knowledge for domain-specific workflows, and keep metadata such as page, chunk, source document, filename, or table context with retrieved content.
- Use the same embedding model and appropriate task_type for related document and query embeddings; store dense and sparse representations when hybrid search is required.
- Batch, poll, and retry long-running or quota-sensitive work such as Agent Engine deployments, Data Agent operations, tuning jobs, vector index creation, embedding generation, Gemini summarization, and A2A tasks.
- Preserve existing IAM policies before setting updates, grant only required roles to connection or service accounts, and allow time for IAM propagation before dependent BigQuery or Vertex AI calls.
- Persist intermediate results in BigQuery tables, Cloud Storage, or cached contexts so expensive or long-running workflows can be inspected, resumed, and reused.
- Evaluate with multiple metrics and inspect row-level explanations or samples; compare models, prompt versions, retrieval behavior, tuned models, and custom autoraters on the target use case before recommending changes.
- Use train, validation, and test splits for tuning workflows, validate chosen/rejected examples or JSONL records before launching jobs, and compare base and tuned responses on the same prompts.
- Handle multiple response shapes defensively, including missing candidates, invalid JSON, safety-filtered responses, direct messages versus tasks, streamed text/schema/data/chart/error events, and missing audio or image data.
- Mask secrets and tokens in logs, load API keys from environment variables or prompts, and avoid printing full credentials or voice keys in user interfaces.
- Run cleanup sections for Agent Engines, endpoints, indexes, index endpoints, BigQuery datasets, connections, Cloud Storage buckets, experiments, and tuned deployments to avoid ongoing costs.

## Avoid this

- Forgetting to enable required APIs, billing, or authentication before running calls to Vertex AI, Agent Platform, BigQuery, Dataform, Text-to-Speech, Document AI, Vertex AI Search, or Gemini Data Analytics.
- Mixing incompatible regions or assuming defaults: many notebooks use us-central1, global, US, or us connections, while speech, tuning, Agent Engine, BigQuery, and Looker workflows have specific regional constraints.
- Missing IAM on service accounts or connections, especially roles/aiplatform.user, Storage Object Viewer or User, BigQuery connection roles, Discovery Engine permissions, or Agent Engine service-agent permissions.
- Overwriting an existing data agent IAM policy by calling Set IAM Policy without first fetching and preserving the current policy.
- Assuming long-running operations are immediate; deployments, tuning jobs, Data Agent creation, vector search deployment, indexing, embeddings, and large summarization jobs require polling and can take minutes to hours.
- Assuming model output is always parseable or complete; JSON can be invalid, candidates can be absent, finish reasons can vary, audioContent can be missing, and A2A message sends can return either tasks or direct messages.
- Leaving billable resources active after tutorials, including deployed Agent Engines, tuned endpoints, Vector Search resources, BigQuery datasets, connections, experiments, Cloud Storage buckets, and vector indexes.
- Relying on semantic search alone for proprietary terms, new product names, SKUs, or out-of-domain identifiers when hybrid dense plus sparse retrieval is more appropriate.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]]**
- Create a baseline with default managed topics before adding custom topics.
- Use the same conversation for default and custom engines to make the comparison apples-to-apples.
- Keep custom topics focused on separate domain dimensions to reduce overlap and improve precision.
- Write detailed topic descriptions with examples and exclusions for what belongs in other topics.
- Use realistic few-shot conversations that show the desired memory extraction style.

---
_Back to [[Applied Use Cases]] · [[Best Practices|Best Practices Map]]_
