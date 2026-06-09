---
type: best-practices
concept: Getting Started
tags:
  - best-practices
notebooks: 2
updated: 2026-06-09
---

# Getting Started — Best Practices

> [!tip] Distilled from 2 notebooks tagged [[Getting Started]] in the GoogleCloudPlatform/generative-ai repository.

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
