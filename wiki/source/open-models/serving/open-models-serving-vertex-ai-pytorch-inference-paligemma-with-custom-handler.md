---
type: source
area: open-models
repo_path: open-models/serving/vertex_ai_pytorch_inference_paligemma_with_custom_handler.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/serving/vertex_ai_pytorch_inference_paligemma_with_custom_handler.ipynb"
models:
  - google/paligemma-3b-mix-448
apis:
  - Vertex AI
  - Cloud Storage
  - Artifact Registry
sdks:
  - vertexai
  - google-cloud-aiplatform
  - transformers
  - torch
  - huggingface_hub
concepts:
  - "Open & Partner Models"
  - Vision
  - "MLOps & Deployment"
entities:
  - Vertex AI
  - Vertex AI SDK
  - Cloud Storage
  - Model Garden
difficulty: advanced
domain: ""
tags:
  - source
  - open-models
  - advanced
ingested: 2026-06-09
source_sha1: 3752e4d767951a6fb84acb690c80b775f5c15852
---

# Hugging Face DLCs: Serving PaliGemma using Pytorch Inference on Vertex AI with Custom Handler

> [!info] Source notebook
> Repo path: `open-models/serving/vertex_ai_pytorch_inference_paligemma_with_custom_handler.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/open-models/serving/vertex_ai_pytorch_inference_paligemma_with_custom_handler.ipynb)  ·  **advanced**

**Deploys gated PaliGemma from Hugging Face to Vertex AI using a PyTorch DLC and custom handler.**

## Summary
The notebook teaches how to serve Google PaliGemma on Vertex AI with a Hugging Face PyTorch inference container and a custom handler. It walks through authentication, local handler testing, uploading model artifacts to Cloud Storage, registering the model, deploying to a GPU endpoint, and sending online predictions via Python, gcloud, and cURL.

## Key code patterns

### Initialize Vertex AI
```python
import vertexai

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
    staging_bucket=BUCKET_URI,
)
```
> Configures the project, region, and staging bucket before model upload and deployment.

### Load PaliGemma
```python
processor = PaliGemmaProcessor.from_pretrained(
    "google/paligemma-3b-mix-448"
)
model = PaliGemmaForConditionalGeneration.from_pretrained(
    "google/paligemma-3b-mix-448",
    low_cpu_mem_usage=True,
    device_map="auto",
).eval()
```
> Loads the gated Hugging Face model and processor for local inference testing.

### Custom handler contract
```python
class EndpointHandler:
    def __init__(self, model_dir="/opt/huggingface/model", **kwargs):
        self.processor = PaliGemmaProcessor.from_pretrained(model_dir)
        self.model = PaliGemmaForConditionalGeneration.from_pretrained(
            model_dir, device_map="auto", torch_dtype=torch.bfloat16
        ).eval()

    def __call__(self, data):
        return {"predictions": predictions}
```
> Defines the Hugging Face inference handler used by the Vertex AI serving container.

### Image prediction payload
```python
prediction_request = {
    "instances": [{
        "prompt": "caption it",
        "image_base64": base64.b64encode(image_bytes).decode("utf-8"),
        "generation_kwargs": {"max_new_tokens": 100, "do_sample": False},
    }]
}
```
> Shows the request shape expected by the custom handler for vision-language inference.

### Upload and deploy model
```python
model = Model.upload(
    display_name="google--paligemma-3b-mix-448",
    artifact_uri=str(model_uri),
    serving_container_image_uri=HF_DLC_IMAGE,
    serving_container_ports=[8080],
)
deployed_model = model.deploy(
    endpoint=Endpoint.create(display_name=ENDPOINT_NAME),
    machine_type="g2-standard-4",
    accelerator_type="NVIDIA_L4",
    accelerator_count=1,
)
```
> Registers model artifacts and deploys them to a GPU-backed Vertex AI endpoint.

## Models & APIs used
- **Models:** `google/paligemma-3b-mix-448`
- **APIs / services:** Vertex AI, Cloud Storage, Artifact Registry
- **SDKs / libraries:** `vertexai`, `google-cloud-aiplatform`, `transformers`, `torch`, `huggingface_hub`

## When to use this
Use this pattern to serve a Hugging Face vision-language model on Vertex AI when standard container behavior needs custom preprocessing or postprocessing.

## Gotchas & caveats
- The PaliGemma model is gated and requires accepting the Hugging Face license plus a read-only access token.
- The project must enable aiplatform.googleapis.com and artifactregistry.googleapis.com.
- The service account needs Vertex AI User, Artifact Registry Reader, and Storage Object Admin roles.
- LocalModel testing requires a local Docker installation.
- Vertex AI deployment can take around 15 to 25 minutes.
- The notebook uses us-central1 by default when GOOGLE_CLOUD_REGION is unset.
- The deployed endpoint uses g2-standard-4 with one NVIDIA_L4 accelerator.

## Best practices
- Test the handler logic locally before packaging it as handler.py.
- Use HF_HOME to control the local Hugging Face cache location.
- Upload large model files to Cloud Storage with gsutil parallel composite uploads.
- Validate request instances contain both prompt and image_base64.
- Use torch.inference_mode() for generation.
- Provide cleanup flags for endpoint, model, and bucket deletion.

## Related
- **Concepts:** [[Open & Partner Models]] · [[Vision]] · [[MLOps & Deployment]]
- **Entities:** [[Vertex AI]] · [[Vertex AI SDK]] · [[Cloud Storage]] · [[Model Garden]]
- **Area:** [[Open Models Notebooks]]
- **Best practices:** [[Open & Partner Models - Best Practices]] · [[Vision - Best Practices]] · [[MLOps & Deployment - Best Practices]]
