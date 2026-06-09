---
type: best-practices
concept: "MLOps & Deployment"
tags:
  - best-practices
notebooks: 5
updated: 2026-06-09
---

# MLOps & Deployment — Best Practices

> [!tip] Distilled from 5 notebooks tagged [[MLOps & Deployment]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]]**
- Stores project, model, model region, and location settings in config.json for the containerized agent.
- Uses a Dockerfile and requirements.txt to make the agent runtime reproducible.
- Wraps the ADK root_agent with agent_engines.AdkApp before exposing runtime endpoints.
- Defines both regular and streaming FastAPI endpoints for agent invocation.
- Uses agent_framework="google-adk" so the deployed agent can be used through the Google Cloud console playground.

**[[agents-cloud-run-agents-with-memory-get-started-with-memory-for-adk-in-cloud-run|Get started with Sessions and Memory Bank for ADK agents in Cloud Run]]**
- Store production ADK session data outside the agent runtime.
- Use VertexAISessionService for scalable managed session storage.
- Provide a memory tool on the Agent and a memory_service on the Runner.
- Use a session_service on the Runner when using managed sessions.
- Create new sessions during testing to prove long-term memory carries across sessions.

**[[agents-gke-agents-with-memory-get-started-with-memory-for-adk-in-gke|Get started with Sessions and Memory Bank for ADK agents in Google Kubernetes Engine]]**
- Store production ADK session data outside the agent runtime.
- Use VertexAISessionService for scalable managed session storage.
- Use VertexAiMemoryBankService for persistent long-term memory.
- Provide both a memory tool on the Agent and a memory service on the Runner.
- Provide a session service on the Runner when using managed sessions.

**[[agents-managed-agents-intro-managed-agents-python|Intro to Managed Agents API on Agent Platform (Python)]]**
- Validate authentication, API enablement, service agent role, and user access before creating agents.
- Use unique agent IDs with uuid to avoid naming collisions.
- Poll agent creation status with client.agents.get because creation is asynchronous.
- Delete test agents after the demo to keep the project clean.
- Reuse environment IDs when filesystem or execution context must persist across turns.

**[[gemini-agent-engine-tracing-agents-in-agent-engine|Debugging and Optimizing Agents: A Guide to Tracing in Agent Engine]]**
- Enable tracing with enable_tracing=True when debugging agent execution.
- Test the agent locally before deploying it to Agent Engine.
- Use Cloud Trace filters such as openinference.span.kind:AGENT and root:AgentExecutor to narrow trace results.
- Inspect traces in both the Cloud Console and the Cloud Trace Python SDK.
- Convert spans to pandas DataFrames for programmatic trace analysis.

---
_Back to [[MLOps & Deployment]] · [[Best Practices|Best Practices Map]]_
