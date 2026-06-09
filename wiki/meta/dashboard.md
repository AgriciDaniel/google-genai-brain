---
type: dashboard
tags:
  - dashboard
updated: 2026-06-09
---

# Dashboard

> [!info] Static tables (work without plugins). Dataview blocks below activate if the Dataview community plugin is installed.

## Notebooks by concept

| Concept | Notebooks |
| --- | --- |
| [[Getting Started]] | 11 |
| [[Gemini Capabilities]] | 8 |
| [[Prompt Engineering]] | 1 |
| [[Function Calling & Tools]] | 19 |
| [[Agents & ADK]] | 40 |
| [[Agent Engine]] | 36 |
| [[RAG & Grounding]] | 9 |
| [[Embeddings & Vector Search]] | 17 |
| [[Vision]] | 1 |
| [[Audio & Speech]] | 9 |
| [[Multimodal Live API]] | 2 |
| [[Evaluation]] | 5 |
| [[Tuning & Customization]] | 1 |
| [[Open & Partner Models]] | 1 |
| [[MLOps & Deployment]] | 5 |
| [[Applied Use Cases]] | 17 |

## Notebooks by area

| Area | Notebooks |
| --- | --- |
| [[Agents & ADK Notebooks]] | 27 |
| [[Gemini Notebooks]] | 16 |
| [[Embeddings & Vector Search Notebooks]] | 15 |
| [[Audio Notebooks]] | 9 |

## Top models

| Model | Notebooks |
| --- | --- |
| [[gemini-2.5-flash]] | 25 |
| [[gemini-embedding-001]] | 8 |
| [[text-embedding-005]] | 7 |
| [[gemini-2.0-flash]] | 6 |
| [[gemini-3.5-flash]] | 5 |
| `claude-sonnet-4@20250514` | 2 |
| [[antigravity-preview-05-2026]] | 2 |
| [[gemini-3.1-flash-tts-preview]] | 2 |
| [[text-embedding-004]] | 2 |
| [[gemini-live-2.5-flash-native-audio]] | 1 |
| [[gemini-3.1-flash-lite]] | 1 |
| [[gemini-2.0-flash-live-preview-04-09]] | 1 |
| `vertex_ai/claude-sonnet-4-5@20250929` | 1 |
| `vertex_ai/meta/llama-3.3-70b-instruct-maas` | 1 |
| [[lyria-002]] | 1 |
| [[lyria-3-clip-preview]] | 1 |
| [[lyria-3-pro-preview]] | 1 |
| `Chirp 3 Instant Custom Voice` | 1 |
| [[en-US-Chirp3-HD-Aoede]] | 1 |
| [[chirp_3]] | 1 |
| [[gemini-2.5-flash-tts]] | 1 |
| [[gemini-2.0-flash-001]] | 1 |
| [[en-GB-Chirp3-HD-Zubenelgenubi]] | 1 |
| [[en-GB-Chirp3-HD-Umbriel]] | 1 |
| `publishers/intfloat/models/e5@multilingual-e5-small` | 1 |

## Entities

| Entity | Notebooks |
| --- | --- |
| [[Vertex AI]] | 57 |
| [[Gemini]] | 53 |
| [[Cloud Storage]] | 36 |
| [[Vertex AI SDK]] | 28 |
| [[Google GenAI SDK]] | 25 |
| [[Agent Development Kit]] | 19 |
| [[Function Calling]] | 13 |
| [[BigQuery]] | 12 |
| [[Vector Search]] | 9 |
| [[LangChain]] | 9 |
| [[Model Context Protocol]] | 6 |
| [[LangGraph]] | 6 |
| [[Chirp]] | 5 |
| [[Grounding]] | 4 |
| [[Lyria]] | 2 |
| [[CrewAI]] | 2 |
| [[Gen AI Evaluation Service]] | 2 |
| [[Cloud Run]] | 1 |

## Dataview (optional)

```dataview
TABLE area, difficulty, length(file.outlinks) AS links
FROM "wiki/source"
SORT area ASC
```

---
_[[index|Home]]_
