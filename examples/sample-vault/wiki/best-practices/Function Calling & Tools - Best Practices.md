---
type: best-practices
concept: "Function Calling & Tools"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Function Calling & Tools — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Function Calling & Tools]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]]**
- Test the A2A agent locally with set_up before deploying to Agent Engine.
- Define an AgentSkill with id, name, description, tags, examples, input modes, and output modes.
- Use context_id as the Vertex session_id to preserve continuity across A2A interactions.
- Use VertexAiSessionService when GOOGLE_CLOUD_AGENT_ENGINE_ID is present and InMemorySessionService for local execution.
- Return final answers as A2A artifacts and update task state through TaskUpdater.

---
_Back to [[Function Calling & Tools]] · [[Best Practices|Best Practices Map]]_
