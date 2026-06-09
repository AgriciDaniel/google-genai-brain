---
type: source
area: gemini
repo_path: gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb"
models: []
apis:
  - Vertex AI
  - Gen AI Evaluation Service
sdks:
  - "google-cloud-aiplatform[evaluation]"
  - vertexai
  - pandas
concepts:
  - Evaluation
entities:
  - Vertex AI
  - Vertex AI SDK
  - Gen AI Evaluation Service
difficulty: intro
domain: ""
tags:
  - source
  - gemini
  - intro
ingested: 2026-06-09
source_sha1: 7db26bab09d855b2c21e0931e0f857b6709ad60a
---

# Getting Started with Vertex AI Python SDK for Gen AI Evaluation Service

> [!info] Source notebook
> Repo path: `gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/evaluation/evaltask_approach/intro_to_gen_ai_evaluation_service_sdk.ipynb)  ·  **intro**

**Defines a custom pointwise metric and evaluates stored LLM responses with Vertex AI Gen AI Evaluation Service.**

## Summary
This notebook teaches how to use the Vertex AI Python SDK for Gen AI Evaluation Service. It installs the evaluation extra, authenticates and initializes Vertex AI, defines a custom text_quality pointwise metric with criteria and a rating rubric, evaluates a pandas dataset of stored responses with EvalTask, displays results, and deletes the created ExperimentRun.

## Key code patterns

### Initialize Vertex AI
```python
PROJECT_ID = "[your-project-id]"
LOCATION = "us-central1"
EXPERIMENT_NAME = "my-eval-task-experiment"

vertexai.init(project=PROJECT_ID, location=LOCATION)
```
> Evaluation runs are tied to a Google Cloud project, region, and experiment.

### Define custom pointwise metric
```python
text_quality = PointwiseMetric(
    metric="text_quality",
    metric_prompt_template=PointwiseMetricPromptTemplate(
        criteria={"fluency": "...", "entertaining": "..."},
        rating_rubric={"1": "...", "0": "...", "-1": "..."},
    ),
)
```
> Custom criteria and rubrics define how generated text quality is judged.

### Evaluate stored responses
```python
eval_dataset = pd.DataFrame({"response": responses})

eval_result = EvalTask(
    dataset=eval_dataset,
    metrics=[text_quality],
    experiment=EXPERIMENT_NAME,
).evaluate()
```
> EvalTask evaluates a dataset of model responses against the configured metrics.

### Display and clean up run
```python
notebook_utils.display_eval_result(eval_result)

aiplatform.ExperimentRun(
    run_name=eval_result.metadata["experiment_run"],
    experiment=eval_result.metadata["experiment"],
).delete()
```
> The notebook shows result inspection and deletion of the created ExperimentRun.

## Models & APIs used
- **APIs / services:** Vertex AI, Gen AI Evaluation Service
- **SDKs / libraries:** `google-cloud-aiplatform[evaluation]`, `vertexai`, `pandas`

## When to use this
Use this pattern to score stored generative AI text responses with custom rubric-based Vertex AI evaluation metrics.

## Gotchas & caveats
- The notebook uses billable Vertex AI components.
- The runtime must restart after installing google-cloud-aiplatform[evaluation].
- Colab requires explicit auth.authenticate_user().
- PROJECT_ID must be set before running vertexai.init().
- The tutorial uses LOCATION = "us-central1".

## Best practices
- Define evaluation criteria and rating rubrics before running EvalTask.
- Store responses in a pandas DataFrame with a response column for evaluation.
- Inspect both summary metrics and row-based metrics in the EvalResult.
- Delete the created ExperimentRun during cleanup.

## Related
- **Concepts:** [[Evaluation]]
- **Entities:** [[Vertex AI]] · [[Vertex AI SDK]] · [[Gen AI Evaluation Service]]
- **Area:** [[Gemini Notebooks]]
- **Best practices:** [[Evaluation - Best Practices]]
