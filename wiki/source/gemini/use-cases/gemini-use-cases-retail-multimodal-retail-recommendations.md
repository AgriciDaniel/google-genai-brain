---
type: source
area: gemini
repo_path: gemini/use-cases/retail/multimodal_retail_recommendations.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retail/multimodal_retail_recommendations.ipynb"
models:
  - gemini-3.5-flash
apis:
  - Vertex AI
  - Cloud Storage
sdks:
  - google-genai
concepts:
  - Gemini Capabilities
  - Prompt Engineering
  - Applied Use Cases
entities:
  - Vertex AI
  - Google GenAI SDK
  - Cloud Storage
  - Gemini
difficulty: intro
domain: retail
tags:
  - source
  - gemini
  - intro
ingested: 2026-06-09
source_sha1: c484c33b9e9072e37f516a8549fa06e8771ed962
---

# Multimodal retail recommendation: using Gemini to recommend items based on images and image reasoning

> [!info] Source notebook
> Repo path: `gemini/use-cases/retail/multimodal_retail_recommendations.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/use-cases/retail/multimodal_retail_recommendations.ipynb)  ·  **intro**

**Builds a Gemini multimodal retail recommender that explains chair fit for a room image.**

## Summary
This notebook teaches how to use Gemini through Vertex AI with text and image prompts for retail recommendations. It starts by describing a room image, then asks for open-ended furniture and chair recommendations, and finally provides four chair images for grounded comparison. The workflow also demonstrates streaming responses and JSON-formatted output for integrating recommendations into an application.

## Key code patterns

### Initialize GenAI on Vertex AI
```python
from google import genai

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")
LOCATION = os.environ.get("GOOGLE_CLOUD_REGION", "us-central1")
client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
```
> Configures the Google GenAI SDK to call Gemini through Vertex AI in a specific project and region.

### Create image parts from URIs
```python
from google.genai.types import Part

room_image = Part.from_uri(
    file_uri=room_image_url,
    mime_type="image/jpeg",
)
```
> Represents hosted JPEG images as multimodal input parts for Gemini prompts.

### Mix images and text in one prompt
```python
contents = [
    room_image,
    "Describe what's visible in this room and the overall atmosphere:",
]
responses = client.models.generate_content_stream(
    model=MODEL_ID,
    contents=contents,
)
```
> Shows the core multimodal pattern: combine image and text in ordered contents for visual understanding.

### Label candidate images
```python
contents = [
    "Consider the following chairs:",
    "chair 1:", furniture_images[0],
    "chair 2:", furniture_images[1],
    "room:", room_image,
    "For each chair, explain whether it would be appropriate",
]
```
> Labels image options so the model can reference each candidate and reduce hallucinations.

### Request JSON output
```python
responses = client.models.generate_content_stream(
    model=MODEL_ID,
    contents=contents,
    config=GenerateContentConfig(response_mime_type="application/json"),
)
```
> Constrains the response format for easier integration with recommendation systems.

## Models & APIs used
- **Models:** [[gemini-3.5-flash]]
- **APIs / services:** Vertex AI, Cloud Storage
- **SDKs / libraries:** `google-genai`

## When to use this
Use this pattern when you need a quick multimodal retail recommender that compares provided product images against a customer scene and explains fit.

## Gotchas & caveats
- Uses billable Vertex AI components.
- Colab requires an explicit Google Cloud authentication step.
- PROJECT_ID must be provided or available as GOOGLE_CLOUD_PROJECT.
- LOCATION defaults to us-central1 from GOOGLE_CLOUD_REGION when unset.
- Image inputs are loaded from URI with mime_type="image/jpeg".
- The notebook notes that labeling item numbers in prompts helps reduce hallucinations and improve results.

## Best practices
- Combine text and image in a single prompt for visual understanding.
- Label each candidate image within the prompt so the model can reference options clearly.
- Provide the available item images when recommendations should be limited to store inventory.
- Use response_mime_type="application/json" when recommendations need to plug into an application.

## Related
- **Concepts:** [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Applied Use Cases]]
- **Entities:** [[Vertex AI]] · [[Google GenAI SDK]] · [[Cloud Storage]] · [[Gemini]]
- **Area:** [[Gemini Notebooks]]
- **Best practices:** [[Gemini Capabilities - Best Practices]] · [[Prompt Engineering - Best Practices]] · [[Applied Use Cases - Best Practices]]
