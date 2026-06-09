---
type: best-practices
concept: "Audio & Speech"
tags:
  - best-practices
notebooks: 9
updated: 2026-06-09
---

# Audio & Speech — Best Practices

> [!tip] Distilled from 9 notebooks tagged [[Audio & Speech]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[audio-music-getting-started-lyria2-music-generation|Lyria 2 Music Generation]]**
- Use detailed prompts describing style, mood, tempo, rhythm, and instrumentation.
- Use negative_prompt to specify audio qualities to exclude.
- Use seed for deterministic generation when not using sample_count.
- Decode bytesBase64Encoded output before playing the audio.
- Rely on response.raise_for_status() to surface failed API calls.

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

**[[audio-speech-getting-started-get-started-with-chirp3-instant-custom-voice|Get started with Chirp 3: Instant custom voice]]**
- Use application default credentials and set the quota project before API calls.
- Separate reference audio and voice talent consent audio in the generateVoiceCloningKey request.
- Base64-encode WAV audio before sending it in the JSON payload.
- Check for missing audioContent before trying to play generated audio.
- Encapsulate REST calls and audio conversion in helper functions before wiring the UI.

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

**[[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]]**
- Use controlled generation with response_mime_type set to application/json and a response_schema.
- Parse Gemini output with json.loads and handle JSONDecodeError and KeyError.
- Skip audio synthesis when no dialogue is generated.
- Use a regional Text-to-Speech API endpoint based on TTS_LOCATION.
- Keep speaker labels constrained to R and S for MultiSpeakerMarkup turns.

**[[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]]**
- Use response_schema with Gemini to produce structured output for downstream processing.
- Use a narrator voice for scene settings and title narration.
- Filter available voices before assigning them to characters.
- Use one Text-to-Speech call per dialogue line when different voices are required.
- Combine generated clips with short silence between lines and remove intermediate MP3 files.

---
_Back to [[Audio & Speech]] · [[Best Practices|Best Practices Map]]_
