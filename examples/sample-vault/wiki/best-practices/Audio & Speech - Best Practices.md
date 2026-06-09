---
type: best-practices
concept: "Audio & Speech"
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# Audio & Speech — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[Audio & Speech]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use detailed prompts for generative audio and speech style, including genre, mood, tempo, rhythm, instrumentation, accent, pace, tone, vocal style, and emotional expression.
- Use negative_prompt with Lyria when specific audio qualities should be excluded.
- Use seed for deterministic Lyria generation when sample_count is not used.
- Set response_modalities explicitly, such as AUDIO for TTS or AUDIO and TEXT when both outputs are needed.
- Use structured Gemini output with response_mime_type set to application/json and a response_schema when downstream synthesis depends on predictable dialogue or script structure.
- Select documented voices through VoiceConfig, PrebuiltVoiceConfig, MultiSpeakerVoiceConfig, multi_speaker_voice_config, or filtered available voices before assigning speakers or characters.
- Keep speaker labels and aliases constrained and consistent between the prompt and multi-speaker voice configuration.
- For streaming synthesis or recognition, send the streaming configuration first, then send text inputs or audio chunks in order.
- Split long text into sentence chunks before streaming synthesis, and use batch recognition rather than synchronous recognition for longer audio.
- Use AutoDetectDecodingConfig for transcription so Speech-to-Text can detect audio encoding automatically.
- Use Cloud Storage URIs for batch recognition inputs and writable Cloud Storage folders for batch outputs.
- Use language_codes=["auto"] when language-agnostic transcription is required, and configure SpeakerDiarizationConfig inside RecognitionFeatures for diarization.
- Decode base64 audio outputs before playback, and handle raw PCM 16-bit 24 kHz audio without WAV headers when using Agent Platform Gemini-TTS outputs.
- Check for missing audioContent, parse Gemini JSON defensively, handle JSONDecodeError and KeyError, and skip synthesis when no dialogue is generated.
- For Chirp 3 Instant Custom Voice, separate reference audio from voice talent consent audio, use the required consent script, base64-encode WAV input, and mask stored voice keys in user interfaces.

## Avoid this

- Calling APIs before creating a Google Cloud project, enabling the required API, authenticating in Colab, or setting Application Default Credentials and quota project.
- Using the wrong endpoint or assuming global availability when Chirp 3, Gemini-TTS, Text-to-Speech, or Speech-to-Text regional availability applies.
- Setting both seed and sample_count in the same Lyria request.
- Trying to play returned audio without first decoding base64, wrapping raw PCM, or respecting the expected int16 24 kHz playback format.
- Assuming multi-speaker behavior is always available: Gemini 3.1 Flash TTS supports up to 2 speakers, Text-to-Speech multi-speaker dialogue may require allowlisting, and different voices per story line require separate TTS calls.
- Using audio tags too often, placing them away from the phrase they should influence, or using non-English tags when English tags are recommended.
- Attempting voice cloning without allowlisted access, correct LINEAR16 24000 Hz WAV files, separate consent audio, the required consent script, OAuth access token, or x-goog-user-project header.
- Assigning more characters than available voices, using replacement PDFs that are not accessible, or writing batch diarization outputs to a non-writable Cloud Storage folder.

## From the notebooks

**[[audio-music-getting-started-lyria2-music-generation|Lyria 2 Music Generation]]**
- Use detailed prompts describing style, mood, tempo, rhythm, and instrumentation.
- Use negative_prompt to specify audio qualities to exclude.
- Use seed for deterministic generation when not using sample_count.
- Decode bytesBase64Encoded output before playing the audio.
- Rely on response.raise_for_status() to surface failed API calls.

**[[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]]**
- Use VoiceConfig with PrebuiltVoiceConfig to choose documented voice options.
- Use response_modalities=["AUDIO"] when requesting speech output.
- Use MultiSpeakerVoiceConfig with one SpeakerVoiceConfig per speaker for multi-speaker clips.
- Place audio tags immediately before the phrase or sentence they should influence.
- Avoid overusing audio tags and match them to natural changes in tone or pace.

---
_Back to [[Audio & Speech]] · [[Best Practices|Best Practices Map]]_
