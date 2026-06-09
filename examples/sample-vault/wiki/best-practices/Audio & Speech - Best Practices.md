---
type: best-practices
concept: "Audio & Speech"
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# Audio & Speech — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[Audio & Speech]] in the GoogleCloudPlatform/generative-ai repository.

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
