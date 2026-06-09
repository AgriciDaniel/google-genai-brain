---
type: source
area: tools
repo_path: tools/llmevalkit/prompt-management-tutorial.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/tools/llmevalkit/prompt-management-tutorial.ipynb"
models:
  - gemini-2.0-flash-001
apis:
  - Vertex AI
  - Cloud Storage
  - Cloud Functions
  - Cloud Run
  - Cloud Resource Manager
sdks: []
concepts:
  - Prompt Engineering
  - Evaluation
  - "Tuning & Customization"
entities:
  - Vertex AI
  - Cloud Storage
  - Gemini
difficulty: intermediate
domain: education
tags:
  - source
  - tools
  - intermediate
ingested: 2026-06-09
source_sha1: aefce6a51c6fe5ad9ff554fdc4503ede5d2c77b1
---

# Tutorial for Running Prompt Management and Evaluation

> [!info] Source notebook
> Repo path: `tools/llmevalkit/prompt-management-tutorial.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/tools/llmevalkit/prompt-management-tutorial.ipynb)  ·  **intermediate**

**Runs prompt management, MathVista evaluation, and Vertex AI prompt optimization in a Streamlit app.**

## Summary
This notebook sets up the llmevalkit Streamlit app, configures Google Cloud auth, Cloud Storage, and IAM, then walks through creating and versioning a multimodal Gemini prompt. It demonstrates uploading a MathVista JSONL dataset, generating baseline responses, running model-based evaluation, launching Vertex AI prompt optimization, saving a better prompt version, and comparing records in a leaderboard.

## Diagrams

![[tools-llmevalkit-assets-image.gif]]
*image.gif* — [source](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/tools/llmevalkit/assets/image.gif)

![[tools-llmevalkit-assets-prompt-optimization-result.png]]
*prompt_optimization_result.png* — [source](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/tools/llmevalkit/assets/prompt_optimization_result.png)

![[tools-llmevalkit-assets-welcome-page.png]]
*welcome_page.png* — [source](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/tools/llmevalkit/assets/welcome_page.png)

## Key code patterns

### Copy sample dataset
```python
! gcloud storage cp gs://github-repo/prompts/prompt_optimizer/mathvista_dataset/mathvista_input.jsonl mathvista_input.jsonl
```
> Uses Cloud Storage to retrieve the MathVista JSONL evaluation input.

### Set project auth
```python
PROJECT_ID = "[your-project-id]"
LOCATION = "[your-project-region]"
! gcloud auth application-default login
! gcloud config set project {PROJECT_ID}
```
> Establishes Application Default Credentials and selects the Google Cloud project.

### Create evaluation bucket
```python
BUCKET_NAME = "[your-bucket-name]"
BUCKET_URI = f"gs://{BUCKET_NAME}"
! gcloud storage buckets create {BUCKET_URI} --location {LOCATION}
```
> Creates a Cloud Storage bucket used by the prompt management and dataset workflow.

### Grant service account roles
```python
PROJECT_NUMBER = !gcloud projects describe {PROJECT_ID} --format="get(projectNumber)"
SERVICE_ACCOUNT = f"{PROJECT_NUMBER[0]}-compute@developer.gserviceaccount.com"
for role in ['aiplatform.user', 'storage.objectAdmin']:
    ! gcloud projects add-iam-policy-binding {PROJECT_ID} \
      --member=serviceAccount:{SERVICE_ACCOUNT} \
      --role=roles/{role} --condition=None
```
> Gives the compute service account Vertex AI and Cloud Storage permissions needed by the app.

### Run Streamlit app
```python
! cd generative-ai/llmevalkit && streamlit run index.py & npx localtunnel --port 8501
```
> Starts the local prompt management UI and exposes it through localtunnel.

### Multimodal prompt template
```python
Problem: {{query}}
Image: {{image}} @@@image/jpeg
Answer: {{target}}
```
> Shows the prompt format for evaluating questions that include text, images, and ground truth answers.

## Models & APIs used
- **Models:** [[gemini-2.0-flash-001]]
- **APIs / services:** Vertex AI, Cloud Storage, Cloud Functions, Cloud Run, Cloud Resource Manager

## When to use this
Use this pattern when building a prompt lifecycle workflow with versioning, dataset-backed evaluation, and Vertex AI prompt optimization.

## Gotchas & caveats
- Requires cloning the generative-ai repo and installing requirements.txt.
- Colab requires auth.authenticate_user(); other environments use gcloud auth application-default login.
- A Google Cloud project and enabled APIs are required before using Vertex AI resources.
- The .env file must be copied from src/.env.example and filled with BUCKET_NAME, PROJECT_ID, and SERVICE_ACCOUNT.
- The bucket can be existing or created with gcloud storage buckets create.
- The compute service account needs roles/aiplatform.user and roles/storage.objectAdmin.
- The Streamlit app is exposed through localtunnel, whose password is the external IP.
- Prompt optimization can take about 20 minutes and progress is viewed in Vertex AI custom jobs.

## Best practices
- Version prompts each time changes are saved so iterations can be compared.
- Test a prompt with sample input before saving and evaluating it.
- Create datasets in Cloud Storage and upload CSV, JSON, or JSONL files for evaluation.
- Run an initial evaluation before prompt changes to establish a baseline.
- Use human-in-the-loop rating and automated metrics for evaluation.
- Save evaluation results to prompt records to track performance over time.
- Compare optimized prompt versions and select the highest scoring instruction.

## Related
- **Concepts:** [[Prompt Engineering]] · [[Evaluation]] · [[Tuning & Customization]]
- **Entities:** [[Vertex AI]] · [[Cloud Storage]] · [[Gemini]]
- **Area:** [[Tools Notebooks]]
- **Best practices:** [[Prompt Engineering - Best Practices]] · [[Evaluation - Best Practices]] · [[Tuning & Customization - Best Practices]]
