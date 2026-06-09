---
type: best-practices
concept: "Tuning & Customization"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Tuning & Customization — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Tuning & Customization]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use high-quality, well-labeled, task-relevant data; low-quality data can hurt tuned model performance and introduce bias.
- Create separate training, validation, and test or evaluation splits before tuning so reported quality is not measured on examples seen during training.
- Store tuning datasets, validation data, evaluation outputs, OCR results, and model artifacts in Cloud Storage using clear or timestamped paths.
- Validate input formats before launch: Gemini JSONL schemas, preference pairs, multimodal read configurations, image fileData references, embedding corpus/query/label files, TSV mappings, and prompt optimizer validation samples.
- Establish a baseline before customization, then compare the base model, prompt, search app, or embedding model with the tuned or optimized result on the same task.
- Choose metrics that match the task: ROUGE for summarization or captions, EM/F1 for Q&A, NDCG for embeddings, rubric metrics for model migration, custom metrics for task-specific SFT, and human plus automated ratings for prompts.
- Start with default or recommended tuning and prompt optimizer settings, then adjust epochs, learning rate multiplier, adapter size, beta, generation parameters, or multi-metric settings only when the data and objective justify it.
- Use validation data during tuning and store detailed row-level evaluation results in Cloud Storage for later inspection.
- For classification-style evaluation, use low temperature and bounded output length to reduce response variability.
- For preference optimization, validate chosen and rejected examples, filter incomplete rows, inspect score distributions, and keep pairs with clear quality separation.
- For multimodal tuning, use GCS-hosted images, respect image count, size, and MIME constraints, attach read configurations, and run validity assessment before supervised fine-tuning.
- For open-model tuning, prefer parameter-efficient techniques such as LoRA, 4-bit or 8-bit loading, gradient checkpointing, and appropriate GPU runtimes or managed containers.
- Use secure storage or environment variables for provider keys and Hugging Face tokens instead of hardcoding secrets in notebooks.
- Monitor asynchronous tuning, batch prediction, prompt optimization, and deployment jobs until terminal states before using their outputs.
- Delete tuned endpoints, experiments, Cloud Storage artifacts, search engines, data stores, and temporary tutorial resources to avoid ongoing charges.

## Avoid this

- Launching jobs before enabling required APIs, billing, authentication, region, bucket, or service-account permissions.
- Using local files where the managed service expects Cloud Storage URIs for training, validation, evaluation, translation TSV, or tuning artifacts.
- Skipping train/validation/test splits or evaluating tuned outputs on data that was used for training.
- Copying legacy Gemini hyperparameters directly to newer Gemini models instead of using current defaults or checking tuning data statistics.
- Starting tuning with malformed data, such as missing preference fields, invalid GeminiExample turn order, empty splits, mismatched DOCX blocks, over-200-word translation lines, or incorrect image MIME/file references.
- Assuming asynchronous jobs are ready immediately; tuning, evaluation, prompt optimization, endpoint deployment, and batch prediction can take minutes to hours.
- Ignoring cost and cleanup: Vertex AI, Agent Platform, Cloud Storage, BigQuery, endpoints, GPUs, and search resources are billable.
- Hardcoding API keys or tokens in notebook code instead of using environment variables or secure storage.

## From the notebooks

**[[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]]**
- Prepare corpus, query, and labels files in the format required by embedding tuning.
- Split labels into train and test sets before running the tuning pipeline.
- Use a timestamped Cloud Storage path for tuning artifacts.
- Evaluate tuned embeddings with pipeline-produced NDCG metrics.
- Create cleanup flags for endpoint, model, job, bucket objects, and local tutorial files.

---
_Back to [[Tuning & Customization]] · [[Best Practices|Best Practices Map]]_
