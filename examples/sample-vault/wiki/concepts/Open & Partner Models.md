---
type: concept
tags:
  - concept
  - moc
notebooks: 1
updated: 2026-06-09
---

# Open & Partner Models

> [!abstract] Open & Partner Models on Google Cloud is the area covering how engineers use non-Gemini foundation models, open-source models, and partner models through Google Cloud services such as Vertex AI, BigQuery, Cloud Run, GKE, and Agent Engine. It includes deployment, serving, evaluation, fine-tuning, agent integration, and SQL/data workflows for models from Model Garden, Hugging Face, MaaS providers, and partners such as Anthropic.

_Synthesized across 1 notebooks. See the source pages under **Notebooks** below for line-level grounding._

This area is centered on bringing open and partner models into managed Google Cloud workflows without giving up production controls such as IAM, private endpoints, quota-aware scaling, Cloud Storage staging, Model Registry, and cleanup of billable resources.

The notebooks repeatedly show three dominant paths: deploy models from Model Garden or Hugging Face to Vertex AI endpoints, serve models with runtime stacks such as vLLM, TGI, Ollama, or PyTorch DLCs, and call those models from higher-level systems such as BigQuery, ADK agents, LangGraph, LiteLLM, the OpenAI SDK, or Gemini Enterprise.

Evaluation is a first-class workflow: use the Vertex AI Gen AI Evaluation SDK with fixed datasets, reusable metrics, pairwise or pointwise rubrics, experiments, and autoraters before treating a model migration, fine-tune, prompt change, or third-party comparison as meaningful.

## Canonical workflow

1. Choose the model family and serving path: Model Garden MaaS, imported Hugging Face weights, custom Vertex AI endpoint, Cloud Run GPU, GKE with vLLM, BigQuery remote model, or partner API on Vertex AI.
2. Enable required APIs, set PROJECT_ID and region, configure authentication, create or select Cloud Storage buckets, and grant only the required IAM roles to service accounts and BigQuery connections.
3. Check model terms, gated-model access, EULAs, regional availability, machine and accelerator compatibility, and GPU or service quotas before deployment.
4. Deploy or import the model with the selected runtime, explicitly configuring predict and health routes, runtime environment variables, scaling settings, machine type, accelerators, and staging artifacts.
5. Smoke test the endpoint or service with a minimal prediction before wiring it into BigQuery, LiteLLM, OpenAI SDK, ADK, LangGraph, Gradio, Cloud Functions, or Gemini Enterprise.
6. Evaluate outputs with fixed datasets, appropriate metrics, rubrics, experiments, autoraters, or baseline comparisons before promoting a model, prompt, adapter, or migration candidate.
7. Tune cost and performance with concurrency, autoscaling, token limits, replica counts, batching, GPU utilization, and model keep-alive settings.
8. Persist useful generated outputs and clean up endpoints, models, experiments, buckets, BigQuery datasets, connections, Cloud Run services, GKE resources, and Agent Engine resources after the workflow.

## Best practices

See **[[Open & Partner Models - Best Practices]]** for the full distilled guide.

- Use environment variables or secure storage for project, region, provider API keys, Hugging Face tokens, and other sensitive configuration instead of hardcoding them.
- Check deployment options, region support, EULAs, gated-model license acceptance, IAM roles, and GPU or service quotas before starting long-running deployments.
- Smoke test every deployed endpoint or serving container with a minimal request before connecting it to agents, evaluation jobs, BigQuery, LiteLLM, or application code.
- Use Cloud Storage staging buckets for model artifacts, tuning datasets, evaluation outputs, and Vertex AI initialization, and keep buckets regional when the workflow requires region alignment.
- Use the same dataset, prompt template, baseline, and metrics when comparing model architectures, migration candidates, fine-tuned models, adapters, or prompt variants.
- Track evaluations with Vertex AI Experiments and inspect EvaluationDataset, EvaluationResult, explanations, score distributions, confusion matrices, and item-level agreement before trusting aggregate metrics.

## Key models & APIs

- Vertex AI API, Vertex AI Model Garden SDK, Vertex AI Gen AI Evaluation SDK, Vertex AI Model Registry, Vertex AI Agent Engine and reasoning_engines.AdkApp, BigQuery AI.GENERATE, AI.GENERATE_TABLE, ML.GENERATE_EMBEDDING, and remote models, BigQuery Connection API and Cloud resource connections, Cloud Run GPU with Ollama and vLLM, Google Kubernetes Engine with vLLM and Gen2 Cloud Functions, Hugging Face Deep Learning Containers: TGI and PyTorch inference, LiteLLM OpenAI-compatible APIs, OpenAI SDK against Vertex AI MaaS and endpoints, AnthropicVertex client for Claude on Vertex AI, ADK, FunctionTool, InMemorySessionService, and adk.Runner, LangGraph and LangChain RAG workflows, gemini-2.5-flash, gemini-2.5-pro, gemini-2.0-flash, gemini-2.0-flash-lite, gemini-embedding-001, text-embedding-005, Gemma models including google/gemma-2b, google/gemma-7b-it, google/gemma-2-9b-it, google/gemma-2-2b-it, google/gemma-3-4b-it, gemma2, and gemma3, Llama models including meta/llama3_1@llama-3.1-8b-instruct, Llama-3.3-70B-Instruct, Llama 3.2 variants, Llama 4 Scout, and Llama MaaS models, Qwen models including publishers/qwen/models/qwen3@qwen3-1.7b, qwen3:8b, Qwen/Qwen2.5-0.5B, and Qwen 3 BYOD evaluation responses, DeepSeek models including deepseek-ai/deepseek-r1-0528-maas, deepseek-ai/deepseek-v3.1-maas, and deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, Claude models including claude-3-haiku@20240307, claude-3-5-sonnet@20240620, and claude-3-5-sonnet-v2@20241022, OpenAI and GPT-OSS models mentioned in evaluation or MaaS workflows including gpt-5-mini, gpt-4o, unsloth/gpt-oss-20b, and openai/gpt-oss-20b-maas, Hugging Face and partner models including google/paligemma-3b-mix-448, CYFRAGOVPL/PLLuM-12B-chat, black-forest-labs/FLUX.1-dev, AtlaAI/Selene-1-Mini-Llama-3.1-8B, publishers/intfloat/models/e5@multilingual-e5-small, and TimesFM

## Notebooks (1)

### Embeddings & Vector Search (1)
- [[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]] — Generate BigQuery embeddings with Gemini and a deployed OSS E5 model.

## Related concepts

- [[Embeddings & Vector Search]]

---
_Part of the [[index|Generative AI Google Brain]] · [[Open & Partner Models - Best Practices]]_
