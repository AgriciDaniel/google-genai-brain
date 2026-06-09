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
| [[Getting Started]] | 2 |
| [[Gemini Capabilities]] | 1 |
| [[Prompt Engineering]] | 1 |
| [[Function Calling & Tools]] | 1 |
| [[Agents & ADK]] | 7 |
| [[Agent Engine]] | 7 |
| [[RAG & Grounding]] | 2 |
| [[Embeddings & Vector Search]] | 4 |
| [[Audio & Speech]] | 2 |
| [[Multimodal Live API]] | 1 |
| [[Evaluation]] | 1 |
| [[Tuning & Customization]] | 1 |
| [[Open & Partner Models]] | 1 |
| [[MLOps & Deployment]] | 1 |
| [[Applied Use Cases]] | 1 |

## Notebooks by area

| Area | Notebooks |
| --- | --- |
| [[Agents & ADK Notebooks]] | 7 |
| [[Embeddings & Vector Search Notebooks]] | 3 |
| [[Audio Notebooks]] | 2 |

## Top models

| Model | Notebooks |
| --- | --- |
| [[gemini-2.5-flash]] | 6 |
| [[text-embedding-005]] | 3 |
| [[gemini-embedding-001]] | 2 |
| [[gemini-live-2.5-flash-native-audio]] | 1 |
| [[gemini-3.1-flash-lite]] | 1 |
| [[lyria-002]] | 1 |
| [[gemini-3.1-flash-tts-preview]] | 1 |
| [[gemini-3.5-flash]] | 1 |
| [[text-embedding-004]] | 1 |
| `publishers/intfloat/models/e5@multilingual-e5-small` | 1 |
| [[gemini-2.0-flash]] | 1 |

## Entities

| Entity | Notebooks |
| --- | --- |
| [[Vertex AI]] | 11 |
| [[Gemini]] | 11 |
| [[Vertex AI SDK]] | 8 |
| [[Google GenAI SDK]] | 6 |
| [[Agent Development Kit]] | 6 |
| [[Cloud Storage]] | 4 |
| [[BigQuery]] | 2 |
| [[Grounding]] | 1 |
| [[Function Calling]] | 1 |
| [[Lyria]] | 1 |
| [[Vector Search]] | 1 |
| [[LangChain]] | 1 |

## Dataview (optional)

```dataview
TABLE area, difficulty, length(file.outlinks) AS links
FROM "wiki/source"
SORT area ASC
```

---
_[[index|Home]]_
