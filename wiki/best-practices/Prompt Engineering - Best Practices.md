---
type: best-practices
concept: Prompt Engineering
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Prompt Engineering — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Prompt Engineering]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[audio-speech-getting-started-gemini-3-1-flash-tts|Gemini 3.1 Flash Text-to-Speech Generation]]**
- Use VoiceConfig with PrebuiltVoiceConfig to choose documented voice options.
- Use response_modalities=["AUDIO"] when requesting speech output.
- Use MultiSpeakerVoiceConfig with one SpeakerVoiceConfig per speaker for multi-speaker clips.
- Place audio tags immediately before the phrase or sentence they should influence.
- Avoid overusing audio tags and match them to natural changes in tone or pace.

---
_Back to [[Prompt Engineering]] · [[Best Practices|Best Practices Map]]_
