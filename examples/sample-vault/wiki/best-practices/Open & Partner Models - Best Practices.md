---
type: best-practices
concept: "Open & Partner Models"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Open & Partner Models — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Open & Partner Models]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use environment variables or secure storage for project, region, provider API keys, Hugging Face tokens, and other sensitive configuration instead of hardcoding them.
- Check deployment options, region support, EULAs, gated-model license acceptance, IAM roles, and GPU or service quotas before starting long-running deployments.
- Smoke test every deployed endpoint or serving container with a minimal request before connecting it to agents, evaluation jobs, BigQuery, LiteLLM, or application code.
- Use Cloud Storage staging buckets for model artifacts, tuning datasets, evaluation outputs, and Vertex AI initialization, and keep buckets regional when the workflow requires region alignment.
- Use the same dataset, prompt template, baseline, and metrics when comparing model architectures, migration candidates, fine-tuned models, adapters, or prompt variants.
- Track evaluations with Vertex AI Experiments and inspect EvaluationDataset, EvaluationResult, explanations, score distributions, confusion matrices, and item-level agreement before trusting aggregate metrics.
- For structured outputs, constrain generation with low temperature, typed schemas, guided JSON, output_schema, response_schema, or explicit autorater output formats where the notebook path supports them.
- Apply model-specific prompt formatting such as tokenizer chat templates for TGI, Selene, Gemma, and other instruction-tuned Hugging Face endpoints.
- Use parameter-efficient and resource-aware fine-tuning techniques such as LoRA, 4-bit loading, 8-bit optimizers, gradient checkpointing, fixed seeds, train-validation splits, and GCS-backed output directories.
- For serving, explicitly configure health routes, predict routes, ports, timeouts, concurrency, keep-alive behavior, autoscaling targets, and startup checks so failures surface before traffic reaches the model.
- Keep private services private with IAM authentication, identity tokens, dedicated service accounts, private GKE nodes, internal load balancers, or no-allow-unauthenticated Cloud Run deployments as shown in the notebooks.
- Refresh Google Cloud access tokens before long benchmarks, OpenAI-compatible calls, LiteLLM calls, or private service requests when credentials may expire.
- Use realistic benchmarks and token accounting for performance work, including shared hardware, identical concurrency levels, local tokenizers, smoke tests, and median latency reporting.
- For BigQuery workflows, create Cloud resource connections, grant the connection service account Vertex AI access, filter NULL text before embedding generation, persist generated outputs when needed, and wait for IAM propagation.
- Delete or undeploy billable resources after tutorials, especially GPU endpoints, Cloud Run GPU services, GKE clusters, Model Registry entries, Agent Engine apps, experiments, buckets, BigQuery datasets, and BigQuery connections.

## Avoid this

- Assuming APIs, billing, IAM, Cloud resource connections, model terms, or regional model availability are already configured; many workflows fail until these prerequisites are explicitly handled.
- Leaving GPU endpoints, Cloud Run services, GKE resources, Agent Engine apps, BigQuery assets, experiments, or staging buckets running after a tutorial, causing avoidable charges.
- Using gated Hugging Face or Model Garden models without accepting the license, passing a valid read-only token, or setting accept_eula=True where required.
- Ignoring quota and hardware constraints such as NVIDIA L4, H100, A100, machine type compatibility, Cloud Run GPU allocation, or regional accelerator availability.
- Treating small tutorial samples, 10-row demos, short training runs, or lightweight evaluations as rigorous benchmarks without expanding datasets and metrics.
- Forgetting that access tokens and identity tokens can expire, especially during long benchmark runs, private Cloud Run requests, OpenAI-compatible Vertex AI calls, or LiteLLM calls.
- Mismatching request and response shapes, such as missing prompt/image_base64/inputs fields, invalid function-call JSON, unexpected BYOM prediction response shapes, or missing reasoning_content handling.
- Skipping model-specific runtime details such as chat templates, thinking token budgets, LoRA rank limits, GCS FUSE paths, Ollama keep-alive settings, Cloud Run --no-cpu-throttling, or Vertex AI compatibility patches.

## From the notebooks

**[[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]]**
- Create a dedicated BigQuery dataset for demo tables and models.
- Filter out NULL text values before calling ML.GENERATE_EMBEDDING.
- Use the same ML.GENERATE_EMBEDDING interface for managed Gemini and deployed OSS remote models.
- Adjust min_replica_count, max_replica_count, and machine_type to balance scalability and cost.
- For batch workloads, deploy the OSS model, run inference, then immediately undeploy it.

---
_Back to [[Open & Partner Models]] · [[Best Practices|Best Practices Map]]_
