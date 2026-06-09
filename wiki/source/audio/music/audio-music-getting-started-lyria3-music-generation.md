---
type: source
area: audio
repo_path: audio/music/getting-started/lyria3_music_generation.ipynb
notebook_url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb"
models:
  - lyria-3-clip-preview
  - lyria-3-pro-preview
apis:
  - Agent Platform API
  - aiplatform.googleapis.com
sdks:
  - google-genai
  - IPython.display
concepts:
  - Getting Started
  - "Audio & Speech"
  - Applied Use Cases
entities:
  - Google GenAI SDK
  - Lyria
difficulty: intro
domain: media
tags:
  - source
  - audio
  - intro
ingested: 2026-06-09
source_sha1: 4c7a3ba24c15a2e48a349d5c8859f405b7e47ad5
---

# Lyria 3 Music Generation

> [!info] Source notebook
> Repo path: `audio/music/getting-started/lyria3_music_generation.ipynb`  ·  [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/audio/music/getting-started/lyria3_music_generation.ipynb)  ·  **intro**

**Generates Lyria 3 music tracks, clips, lyrics, and streams with the Google Gen AI SDK.**

## Summary
This notebook teaches how to call Lyria 3 from Agent Platform using the Google Gen AI SDK for Python. It demonstrates project setup, text-to-music generation, image-conditioned clips, custom lyrics, Interactions API calls, and streaming text/audio responses.

## Key code patterns

### Create GenAI client
```python
client = genai.Client(
    enterprise=True,
    project=PROJECT_ID,
    location=LOCATION,
)
```
> Initializes the SDK client for Agent Platform with project and region settings.

### Generate text-to-music
```python
response = client.models.generate_content(
    model=music_model,
    contents=prompt,
    config=types.GenerateContentConfig(
        response_modalities=["AUDIO", "TEXT"]
    ),
)
```
> Requests both generated audio and text such as lyrics or song structure.

### Use image prompt
```python
contents=[
    types.Part.from_bytes(data=image, mime_type="image/png"),
    "Generate an instrumental clip based on this input image...",
]
```
> Shows multimodal music clip generation from image bytes plus text guidance.

### Stream interactions
```python
stream = client.interactions.create(
    model=music_model,
    input="Generate a song about spending a day in Seoul in Korean.",
    stream=True,
)
```
> Uses the Interactions API to process incremental text and audio deltas.

## Models & APIs used
- **Models:** [[lyria-3-clip-preview]], [[lyria-3-pro-preview]]
- **APIs / services:** Agent Platform API, aiplatform.googleapis.com
- **SDKs / libraries:** `google-genai`, `IPython.display`

## When to use this
Use this pattern when building applications that generate Lyria 3 music from text, images, lyrics, or streamed interactions.

## Gotchas & caveats
- Requires an existing Google Cloud project.
- Requires enabling the Agent Platform API.
- Colab requires authenticate_user().
- LOCATION defaults to global from GOOGLE_CLOUD_REGION.
- Image prompt requests can include up to 10 images.
- Streaming audio data is base64 decoded before playback.
- Supported music languages listed are English, German, Spanish, French, Hindi, Japanese, Korean, and Portuguese.

## Best practices
- Set response_modalities to include both AUDIO and TEXT when both outputs are needed.
- Provide genre, vocal style, and instruments in prompts for text-to-music generation.
- Use types.Part.from_bytes with the correct image MIME type for image-conditioned generation.
- Read PROJECT_ID and LOCATION from environment variables when notebook parameters are unset.
- Clean model text output before displaying Markdown and audio.

## Related
- **Concepts:** [[Getting Started]] · [[Audio & Speech]] · [[Applied Use Cases]]
- **Entities:** [[Google GenAI SDK]] · [[Lyria]]
- **Area:** [[Audio Notebooks]]
- **Best practices:** [[Getting Started - Best Practices]] · [[Audio & Speech - Best Practices]] · [[Applied Use Cases - Best Practices]]
