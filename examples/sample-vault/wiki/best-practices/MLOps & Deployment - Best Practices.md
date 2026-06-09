---
type: best-practices
concept: "MLOps & Deployment"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# MLOps & Deployment — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[MLOps & Deployment]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]]**
- Stores project, model, model region, and location settings in config.json for the containerized agent.
- Uses a Dockerfile and requirements.txt to make the agent runtime reproducible.
- Wraps the ADK root_agent with agent_engines.AdkApp before exposing runtime endpoints.
- Defines both regular and streaming FastAPI endpoints for agent invocation.
- Uses agent_framework="google-adk" so the deployed agent can be used through the Google Cloud console playground.

---
_Back to [[MLOps & Deployment]] · [[Best Practices|Best Practices Map]]_
