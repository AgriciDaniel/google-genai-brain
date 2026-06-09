---
type: entity
kind: service
tags:
  - entity
official_docs: "https://cloud.google.com/vertex-ai/generative-ai/docs/model-garden/explore-models"
used_by: 18
updated: 2026-06-09
---

# Model Garden

> [!info] Vertex AI's catalog of first-party, open, and partner models you can discover, tune, and deploy.  ·  [Official docs](https://cloud.google.com/vertex-ai/generative-ai/docs/model-garden/explore-models)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[Vision]] · [[Image & Video Generation]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 18 notebooks

### Gemini (5)
- [[gemini-code-execution-intro-code-execution|Intro to Generating and Executing Python Code with Gemini 3]] — Uses Gemini 3.5 Flash code execution to generate, run, inspect, and stream Python results via Vertex AI.
- [[gemini-evaluation-evaluate-models-in-vertex-ai-studio-and-model-garden|Use Gen AI Evaluation SDK to Evaluate Models in Vertex AI Studio, Model Garden, and Model Registry]] — Evaluates Gemini, Llama MaaS, Claude, and prompt templates with Vertex AI Gen AI Evaluation SDK.
- [[gemini-evaluation-evaluating-third-party-llms-vertex-ai-gen-ai-eval-sdk|Evaluating Third-Party LLMs with the Vertex AI Gen AI Evaluation SDK]] — Evaluates third-party, MaaS, BYOM, and Gemini models with Vertex AI Gen AI Evaluation.
- [[gemini-getting-started-intro-gemini-curl|Getting Started with the Gemini API in Vertex AI with cURL / REST API]] — Uses cURL to call Gemini 3.5 Flash on Vertex AI for text, chat, tools, multimodal, and JSON output.
- [[gemini-use-cases-applying-llms-to-data-bigquery-generative-ai-intro|Introduction to Generative AI functions in BigQuery]] — Introduces BigQuery generative AI functions for SQL-based text analysis and forecasting.

### Open Models (12)
- [[open-models-agents-qwen3-adk-vertexai|Building an ADK agent using QWEN 3 on Vertex AI]] — Builds and deploys an ADK weather agent using Qwen3 on Vertex AI and Agent Engine.
- [[open-models-benchmarking-eagle-on-vertex-ai|Accelerate LLM Inference with EAGLE Speculative Decoding on Vertex AI]] — Benchmarks EAGLE speculative decoding for Llama 4 Scout on Vertex AI against a baseline endpoint.
- [[open-models-evaluation-vertex-ai-tgi-gemma-with-genai-evaluation|Hugging Face DLCs: Using Gemma for running evaluations with Vertex AI Gen AI Evaluation]] — Deploys Gemma 2 on Vertex AI TGI and evaluates summarization with Gen AI Evaluation.
- [[open-models-fine-tuning-get-started-with-oss-tuning-on-vertexai|MetaMath with Vertex AI Open Source Model Tuning]] — Fine-tunes a Llama 3.1 8B model on MetaMathQA using Vertex AI managed tuning.
- [[open-models-fine-tuning-vertex-ai-trl-fine-tuning-gemma|Hugging Face DLCs: Fine-tuning Gemma with Transformer Reinforcement Learning (TRL) on Vertex AI]] — Fine-tunes google/gemma-2b with TRL SFT and LoRA in a Vertex AI custom container job.
- [[open-models-get-started-with-model-garden-sdk|Get started with Vertex AI Model Garden SDK]] — Deploy and test open models on Vertex AI with the Model Garden SDK.
- [[open-models-get-started-with-model-garden-sdk-custom-import|Import, Deploy, and Serve custom open models on Vertex AI using Vertex AI Model Garden SDK.]] — Imports Hugging Face open-model weights to GCS, deploys them on Vertex AI, and serves predictions.
- [[open-models-get-started-with-model-garden-terraform-deployment|Get started with Model Garden Terraform Deployment]] — Deploys Model Garden and Hugging Face open models to Vertex AI endpoints with Terraform.
- [[open-models-serving-vertex-ai-pytorch-inference-paligemma-with-custom-handler|Hugging Face DLCs: Serving PaliGemma using Pytorch Inference on Vertex AI with Custom Handler]] — Deploys gated PaliGemma from Hugging Face to Vertex AI using a PyTorch DLC and custom handler.
- [[open-models-use-cases-bigquery-ml-llama-inference|Use Any OSS Gen AI Model Against Your BigQuery Data]] — Deploys Llama 3.3 70B on Vertex AI and calls it from BigQuery ML for medical transcript analytics.
- [[open-models-use-cases-model-garden-litellm-inference|Serving Open-Source LLMs on Vertex AI with LiteLLM and OpenAI-Compatible APIs]] — Deploys a Llama 3.1 Model Garden model on Vertex AI and calls it through LiteLLM OpenAI-style APIs.
- [[open-models-use-cases-vertex-ai-deepseek-smolagents|Build and deploy a Hugging Face smolagent using DeepSeek-r1 on Vertex AI]] — Deploys DeepSeek R1 Distill Qwen 7B on Vertex AI and wraps it in a smolagents math verifier agent.

### Partner Models (1)
- [[partner-models-claude-claude-multimodal-function-calling|Multimodal Function Calling with Claude Models]] — Uses Claude on Vertex AI for multimodal prompting and tool use with a Wikipedia lookup.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
