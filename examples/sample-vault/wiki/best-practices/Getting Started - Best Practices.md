---
type: best-practices
concept: Getting Started
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# Getting Started — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[Getting Started]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use a real Google Cloud project with the required APIs enabled before running examples; set PROJECT_ID and LOCATION explicitly or through GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_REGION fallbacks.
- Prefer the Google Gen AI SDK unified interface for Vertex AI projects, and use REST, cURL, OpenAI-compatible Chat Completions, LangChain, or WebSockets when the notebook's integration path requires that level of control.
- Keep GenerateContentConfig or equivalent request configuration explicit: system_instruction, safety_settings, generation parameters, thinking configuration, response_modalities, response_mime_type, response_schema, tools, and media_resolution should be deliberate.
- Use concise, specific prompts that ask one task at a time; add representative zero-shot, one-shot, or few-shot examples when needed, and state when provided context is the only source of truth.
- Use system instructions to steer behavior, formatting, persona, and task boundaries, but keep persona constraints controlled because they can override other instructions.
- Use streaming for user-facing latency, async calls for higher-throughput applications, batch inference for large non-latency-sensitive workloads, and Live API or WebSockets for bidirectional audio, video, or native audio interaction.
- Inspect finish_reason, safety_ratings, usage_metadata, thoughts token counts, total token counts, and response parts before assuming text, image, audio, tool calls, or structured data are present.
- Use count_tokens or compute_tokens before dispatching large multimodal, long-context, video, audio, or document requests when token volume, latency, or cost matters.
- For structured output, set response_mime_type to application/json, provide response_schema or response_json_schema, mark required fields explicitly, use nullable fields when context may be missing, and consume response.parsed when available.
- For function calling, define clear OpenAPI-style function parameters, use deterministic settings where appropriate, execute tools in trusted application code, return function responses to the model, and handle multiple function calls in one turn.
- For Gemini 3 manual tool histories, preserve the full previous candidate content, including thought signatures, or use SDK chat history and automatic function calling so the SDK manages that state.
- For multimodal work, use Part.from_uri for Cloud Storage, public web, YouTube, PDF, audio, HTML, or video inputs and Part.from_bytes for local files; always provide correct MIME types and set response modalities to match expected outputs.
- For image and audio generation, check finish_reason before assuming output exists, handle text and inline_data parts separately, use ImageConfig for aspect ratio or size controls, and decode streamed PCM or base64 audio according to the notebook's sample rate and format.
- For embeddings, RAG, and Vector Search, batch requests with pacing, match index dimensions to embedding output, normalize vectors when the notebook does so, configure chunk size and overlap, inspect retrieved context directly, and tune top_k or distance thresholds.
- For data agents, logging, evaluation, optimization, and IAM operations, preserve existing policies or configs before updating, use update masks where shown, provide datasource context such as glossary terms and example queries, and validate jobs or configs before starting long-running work.

## Avoid this

- Running notebooks before enabling the required APIs, setting PROJECT_ID and LOCATION, authenticating in Colab, or configuring Application Default Credentials and quota project for local or cURL workflows.
- Using the wrong location or endpoint: some examples default to global, some require us-central1 or regional endpoints, context caching is not available on the global endpoint, and some BigQuery, TTS, STT, Live API, Vector Search, and batch workflows have regional constraints.
- Assuming every response contains plain text: safety blocking can make response.text None, image generation can return a non-STOP finish reason, message:send can return either a task or direct message, and generated content can appear across text, inline_data, thought, executable_code, code_execution_result, artifact, or metadata parts.
- Combining Gemini 3 thinking_level with legacy thinking_budget, trying to turn off thinking where the notebook says it cannot be turned off, or dropping thought_signature fields in raw manual function-calling histories, all of which can cause 400 errors.
- Expecting Gemini function calling to execute tools automatically; the notebooks keep tool execution in application code and require returned tool results to be appended back into the conversation.
- Mishandling multimodal or audio payloads: missing MIME types, incorrect base64 flags, non-public web URIs, wrong Cloud Storage project access, wrong PCM sample rate or endian format, or missing IMAGE or AUDIO in response_modalities.
- Failing to poll or bound long-running work such as batch jobs, Vector Search indexes, imports, data analytics tasks, prompt optimization, or logging propagation; many examples require result polling, backoff, timeouts, or cancellation.
- Overwriting IAM policies or leaving billable tutorial resources running; Set IAM Policy can replace existing permissions, and indexes, endpoints, collections, buckets, logging configs, batch jobs, and Workbench resources can continue to incur cost.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]]**
- Create a baseline with default managed topics before adding custom topics.
- Use the same conversation for default and custom engines to make the comparison apples-to-apples.
- Keep custom topics focused on separate domain dimensions to reduce overlap and improve precision.
- Write detailed topic descriptions with examples and exclusions for what belongs in other topics.
- Use realistic few-shot conversations that show the desired memory extraction style.

**[[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]]**
- Use VoiceConfig with PrebuiltVoiceConfig to choose documented voice options.
- Use response_modalities=["AUDIO"] when requesting speech output.
- Use MultiSpeakerVoiceConfig with one SpeakerVoiceConfig per speaker for multi-speaker clips.
- Place audio tags immediately before the phrase or sentence they should influence.
- Avoid overusing audio tags and match them to natural changes in tone or pace.

---
_Back to [[Getting Started]] · [[Best Practices|Best Practices Map]]_
