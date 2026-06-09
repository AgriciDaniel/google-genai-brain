---
type: source
area: gemini
repo_path: gemini/tuning/dpo_gemini_get_started.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb"
models:
  - gemini-2.5-flash
apis:
  - Vertex AI
  - Cloud Storage
sdks:
  - google-genai
  - google-cloud-aiplatform
  - datasets
concepts:
  - "Tuning & Customization"
  - Applied Use Cases
entities:
  - Vertex AI
  - Google GenAI SDK
  - Vertex AI SDK
  - Cloud Storage
  - Gemini
difficulty: intro
domain: ""
tags:
  - source
  - gemini
  - intro
ingested: 2026-06-09
source_sha1: 5573624cf406da4d582544aa763d64c382e33597
---

# Get Started with Gemini Preference Optimization

> [!info] Source notebook
> Repo path: `gemini/tuning/dpo_gemini_get_started.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/tuning/dpo_gemini_get_started.ipynb)  ·  **intro**

**Tunes Gemini 2.5 Flash with human preference data using Vertex AI preference optimization.**

## Summary
This notebook teaches preference optimization by converting human-preferred and rejected responses into Gemini tuning format. It loads UltraFeedback data, writes JSONL training and validation files, uploads them to Cloud Storage, submits a Vertex AI preference tuning job, checks job status, and compares base versus tuned model outputs.

## Key code patterns

### Initialize Vertex Gemini client
```python
from google import genai

LOCATION = "us-central1"
client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location=LOCATION,
)
```
> Connects google-genai to Vertex AI in the configured Google Cloud project and region.

### Convert preferences to Gemini JSONL
```python
return {
    "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
    "completions": [
        {"score": 1.0, "completion": {"role": "model", "parts": [{"text": chosen_response}] }},
        {"score": 0.0, "completion": {"role": "model", "parts": [{"text": rejected_response}] }},
    ],
}
```
> Maps chosen and rejected UltraFeedback responses into the preference tuning format expected by Gemini.

### Submit preference tuning job
```python
tuning_job = client.tunings.tune(
    base_model="gemini-2.5-flash",
    training_dataset=types.TuningDataset(gcs_uri=TRAIN_URI),
    config=types.CreateTuningJobConfig(
        method="PREFERENCE_TUNING",
        beta=BETA,
        validation_dataset=types.TuningDataset(gcs_uri=VAL_URI),
    ),
)
```
> Starts an asynchronous Vertex AI tuning job from Cloud Storage JSONL data.

### Generate with tuned endpoint
```python
tuned_response = client.models.generate_content(
    model=tuning_job.tuned_model.endpoint,
    contents=test_prompt,
    config={
        "thinking_config": {"thinking_budget": 0},
        "max_output_tokens": 1024,
        "temperature": 1.0,
    },
)
```
> Uses the tuned model endpoint as the model name for post-training comparison.

## Models & APIs used
- **Models:** [[gemini-2.5-flash]]
- **APIs / services:** Vertex AI, Cloud Storage
- **SDKs / libraries:** `google-genai`, `google-cloud-aiplatform`, `datasets`

## When to use this
Use this pattern when you have paired preferred and rejected responses and want Gemini outputs to better match human preferences.

## Gotchas & caveats
- Requires a Google Cloud project with billing enabled.
- Requires the Vertex AI API to be enabled.
- Colab users must authenticate with google.colab.auth.authenticate_user().
- PROJECT_ID must be set or available through GOOGLE_CLOUD_PROJECT.
- The notebook uses us-central1 and states it has the best availability.
- Cloud Storage bucket names must be globally unique.
- Colab may require a runtime restart after installing packages.
- Tuning is asynchronous and the notebook estimates 30-60 minutes for training.

## Best practices
- Validate chosen and rejected examples before writing tuning data.
- Use JSONL with one Gemini preference example per line for training data.
- Upload training and validation files to Cloud Storage before tuning.
- Use a validation dataset with the tuning job.
- Start with recommended hyperparameters and avoid beta=0 because it prevents learning.
- Compare base and tuned responses on the same prompt.
- Delete the tuned endpoint to stop billing for the deployed model.

## Related
- **Concepts:** [[Tuning & Customization]] · [[Applied Use Cases]]
- **Entities:** [[Vertex AI]] · [[Google GenAI SDK]] · [[Vertex AI SDK]] · [[Cloud Storage]] · [[Gemini]]
- **Area:** [[Gemini Notebooks]]
- **Best practices:** [[Tuning & Customization - Best Practices]] · [[Applied Use Cases - Best Practices]]
