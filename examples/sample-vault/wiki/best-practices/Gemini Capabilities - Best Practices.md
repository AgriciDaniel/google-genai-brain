---
type: best-practices
concept: Gemini Capabilities
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Gemini Capabilities — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Gemini Capabilities]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-memory-bank-tutorial-get-started-with-multimodal-agents-with-memory-bank|Building a Multimodal Trip Planner with ADK on Vertex AI Agent Engine Memory Bank]]**
- Use managed topics for common memory categories and custom topics for domain-specific memory extraction.
- Provide text context alongside file_data so multimodal memories are grounded in user intent.
- Scope generated memories with user_id.
- Use PreloadMemoryTool so relevant memories are fetched at the start of a conversation turn.
- Instruct the agent not to make up facts when memories are unavailable.

---
_Back to [[Gemini Capabilities]] · [[Best Practices|Best Practices Map]]_
