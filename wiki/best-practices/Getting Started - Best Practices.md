---
type: best-practices
concept: Getting Started
tags:
  - best-practices
notebooks: 11
updated: 2026-06-09
---

# Getting Started — Best Practices

> [!tip] Distilled from 11 notebooks tagged [[Getting Started]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]]**
- Create a baseline with default managed topics before adding custom topics.
- Use the same conversation for default and custom engines to make the comparison apples-to-apples.
- Keep custom topics focused on separate domain dimensions to reduce overlap and improve precision.
- Write detailed topic descriptions with examples and exclusions for what belongs in other topics.
- Use realistic few-shot conversations that show the desired memory extraction style.

**[[agents-gemini-data-analytics-a2a-http-sample|Gemini Data Analytics: A2A HTTP API Sample]]**
- Retrieve the Agent Card first to verify connectivity and agent capabilities.
- Use uuid.uuid4() to create unique message_id values.
- Use blocking=False for long-running tasks and poll terminal task states.
- Use bounded backoff while polling task status.
- Inspect both task artifacts and direct message content or metadata.

**[[agents-gemini-data-analytics-intro-gemini-data-analytics-http|Intro to Gemini Data Analytics]]**
- Provide critical context for the agent through system_instruction.
- Attach example_queries and glossary_terms when using BigQuery datasources.
- Attach looker_golden_queries only when Looker is selected and the flag is enabled.
- Use updateMask when patching data agent fields.
- Route streamed system messages by type: text, schema, data, chart, and error.

**[[agents-skill-registry-intro-skill-registry|Intro to Skill Registry]]**
- Use a mandatory SKILL.md file with YAML frontmatter and markdown instructions.
- Make the skill name a unique identifier matching the skill package name.
- Start the skill description in third person as a capability statement.
- Use local_path so the SDK packages, compresses, uploads, provisions, and indexes the skill.
- Use timestamped skill IDs to avoid collisions during registration.

**[[audio-music-getting-started-lyria3-music-generation|Lyria 3 Music Generation]]**
- Set response_modalities to include both AUDIO and TEXT when both outputs are needed.
- Provide genre, vocal style, and instruments in prompts for text-to-music generation.
- Use types.Part.from_bytes with the correct image MIME type for image-conditioned generation.
- Read PROJECT_ID and LOCATION from environment variables when notebook parameters are unset.
- Clean model text output before displaying Markdown and audio.

**[[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]]**
- Use VoiceConfig with PrebuiltVoiceConfig to choose documented voice options.
- Use response_modalities=["AUDIO"] when requesting speech output.
- Use MultiSpeakerVoiceConfig with one SpeakerVoiceConfig per speaker for multi-speaker clips.
- Place audio tags immediately before the phrase or sentence they should influence.
- Avoid overusing audio tags and match them to natural changes in tone or pace.

**[[audio-speech-getting-started-get-started-with-chirp-3-hd-voices|Get started with Chirp 3 HD voices using Text-to-Speech]]**
- Use PROJECT_ID from GOOGLE_CLOUD_PROJECT when no explicit project ID is provided.
- Build API_ENDPOINT from TTS_LOCATION so global and regional endpoints are handled consistently.
- Use ClientOptions to pass the Text-to-Speech API endpoint explicitly.
- Split long text into sentence chunks before streaming synthesis.
- Send the streaming configuration before streaming text inputs.

**[[audio-speech-getting-started-get-started-with-chirp-3-transcription|Get started with Chirp 3 Transcription]]**
- Use AutoDetectDecodingConfig so the API detects audio encoding.
- Use a regional Speech-to-Text endpoint based on STT_LOCATION.
- Use Cloud Storage URIs for batch recognition inputs and outputs.
- Use language_codes=["auto"] for language-agnostic transcription.
- Configure SpeakerDiarizationConfig inside RecognitionFeatures for diarization.

**[[audio-speech-getting-started-get-started-with-gemini-tts-voices|Get started with Gemini-TTS voices using Text-to-Speech]]**
- Choose Cloud Text-to-Speech API when specific output encodings or bidirectional streaming are needed.
- Choose Agent Platform API when already using Gemini-TTS from AI Studio or other Agent Platform models.
- Use natural-language prompts to steer style, accent, pace, tone, and emotional expression.
- Use multi_speaker_voice_config to assign speaker aliases to specific voices.
- Stream audio chunks immediately to the frontend in real-time applications.

**[[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]]**
- Limit tutorial data size from the 23 million row Stack Overflow table before loading into memory.
- Batch embedding requests and add delay to avoid quota errors.
- Use dot product for similarity with the Google embedding model shown.
- Store Vector Search input as JSONL with id and embedding fields.
- Match index dimensions to the embedding output dimensionality.

**[[embeddings-vector-search-2-quickstart|Vector Search 2.0 Public Preview Quickstart]]**
- Define data_schema and vector_schema before creating data objects.
- Normalize generated dense vectors before storing or searching them.
- Sort sparse embedding indices when generating sparse vectors.
- Use batch create, batch update, batch delete, and batch search for multi-object operations.
- Use output_fields to control returned data, vector, and metadata fields.

---
_Back to [[Getting Started]] · [[Best Practices|Best Practices Map]]_
