---
type: source
area: gemini
repo_path: gemini/code-execution/intro_agentic_vision.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/code-execution/intro_agentic_vision.ipynb"
models:
  - gemini-3.5-flash
apis:
  - Vertex AI
  - Cloud Storage
sdks:
  - google-genai
  - Pillow
  - requests
  - IPython
concepts:
  - Gemini Capabilities
  - "Function Calling & Tools"
  - Vision
entities:
  - Vertex AI
  - Google GenAI SDK
  - Cloud Storage
  - Gemini
difficulty: intermediate
domain: ""
tags:
  - source
  - gemini
  - intermediate
ingested: 2026-06-09
source_sha1: 0dcd24b05a03b8648c162d1f428c35385e3ea05f
---

# Intro to Gemini Agentic Vision

> [!info] Source notebook
> Repo path: `gemini/code-execution/intro_agentic_vision.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/code-execution/intro_agentic_vision.ipynb)  ·  **intermediate**

**Uses Gemini code execution for agentic vision tasks: zooming, plotting, and image annotation.**

## Summary
This notebook teaches how Gemini code execution lets a model generate and run Python code while analyzing images. It configures the Google Gen AI SDK with Vertex AI, sends image prompts to gemini-3.5-flash, enables the code_execution tool, and parses reasoning, generated code, execution results, and returned images. The workflow demonstrates zoom-and-inspect, visual math with chart generation, and pixel-level image annotation.

## Key code patterns

### Create Vertex AI GenAI client
```python
PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")
LOCATION = "global"
client = genai.Client(
    enterprise=True,
    project=PROJECT_ID,
    location=LOCATION,
)
```
> Uses a Google Cloud project and Vertex AI location for Gemini calls.

### Enable code execution tool
```python
response = client.models.generate_content(
    model=MODEL_ID,
    contents=[image, prompt],
    config=types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution)]
    ),
)
```
> Allows Gemini to generate and execute Python while solving visual tasks.

### Load image content
```python
image_bytes = requests.get(image_path).content
image = types.Part.from_bytes(
    data=image_bytes,
    mime_type="image/jpeg",
)
```
> Shows how to pass downloaded image bytes into a multimodal Gemini request.

### Use Cloud Storage image URI
```python
image = types.Part.from_uri(
    file_uri="https://storage.googleapis.com/cloud-samples-data/generative-ai/image/benchmark.jpeg",
    mime_type="image/jpeg",
)
```
> Uses hosted sample images directly as Gemini input parts.

### Parse multipart response
```python
for part in response.candidates[0].content.parts:
    if part.text is not None:
        print(part.text)
    if part.executable_code is not None:
        print(part.executable_code.code)
    if part.code_execution_result is not None:
        print(part.code_execution_result.output)
    if part.as_image() is not None:
        display(Image.open(io.BytesIO(part.as_image().image_bytes)))
```
> Separates model reasoning, generated code, execution output, and generated images.

## Models & APIs used
- **Models:** [[gemini-3.5-flash]]
- **APIs / services:** Vertex AI, Cloud Storage
- **SDKs / libraries:** `google-genai`, `Pillow`, `requests`, `IPython`

## When to use this
Use this pattern when visual reasoning needs code-backed inspection, calculation, plotting, cropping, or annotation.

## Gotchas & caveats
- Requires google-genai installation.
- Colab users must authenticate with google.colab.auth.authenticate_user().
- Requires a Google Cloud project or API key; the notebook uses a Google Cloud project.
- Vertex AI API must be enabled.
- PROJECT_ID must be set explicitly or available as GOOGLE_CLOUD_PROJECT.
- The notebook uses LOCATION = "global".
- Code execution is enabled only when tools includes types.Tool(code_execution=types.ToolCodeExecution).

## Best practices
- Enable code execution when the model needs to crop, inspect, calculate, plot, or draw instead of guessing from a static image.
- Parse response parts explicitly to inspect reasoning text, generated code, execution output, and resulting images.
- Use PIL and IPython display to render images returned from code execution.
- Use structured image parts from bytes or URI with the correct MIME type.

## Related
- **Concepts:** [[Gemini Capabilities]] · [[Function Calling & Tools]] · [[Vision]]
- **Entities:** [[Vertex AI]] · [[Google GenAI SDK]] · [[Cloud Storage]] · [[Gemini]]
- **Area:** [[Gemini Notebooks]]
- **Best practices:** [[Gemini Capabilities - Best Practices]] · [[Function Calling & Tools - Best Practices]] · [[Vision - Best Practices]]
