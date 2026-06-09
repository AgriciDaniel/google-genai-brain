---
type: best-practices
concept: "Function Calling & Tools"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# Function Calling & Tools — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[Function Calling & Tools]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Use function declarations and schemas to constrain tool arguments instead of parsing freeform text or generating arbitrary SQL.
- Give every tool a specific name, description, parameter type, property description, and required-field list where appropriate.
- Set temperature to 0 for deterministic function-calling, guardrail, code execution, and tool-review examples when repeatability matters.
- Always execute tools in application code or a managed executor, then append the tool results back to the model before requesting the final answer.
- Handle multiple or parallel function calls by executing independent calls concurrently when safe and returning all function responses in bulk.
- Validate tool-call names and arguments before execution, and validate returned rows or payloads with structured models such as Pydantic where used.
- Test tool functions directly and test agents locally before deploying to Vertex AI Agent Engine or another remote runtime.
- Use sessions, thread_id, context_id, ChatMessageHistory, RunnableWithMessageHistory, or VertexAiSessionService to preserve conversation and tool history when follow-up turns depend on state.
- Use environment variables, Secret Manager, scoped ADC credentials, and IAM roles instead of hardcoding API keys or secrets.
- Declare deployment requirements, source packages, entrypoint modules, class_methods, build options, and staging buckets explicitly for Agent Engine deployments.
- Use root_agent.py, AdkApp, ModuleAgent, lazy initialization, or source-based deployment patterns when local objects contain non-pickleable tool state such as MCPToolset or ApiRegistry.
- Run generated or untrusted code in Agent Engine Sandbox or another controlled environment, and parse stdout, stderr, files, executable_code, and execution results separately.
- Enable tracing, streaming, state inspection, and evaluation datasets so tool behavior can be debugged and measured beyond the final answer.
- Evaluate tool use separately from final response quality using single-tool metrics, trajectory metrics, custom pointwise metrics, and reference trajectories.
- Delete deployed agents, sandboxes, Cloud Storage buckets, Cloud Run services, Cloud SQL instances, experiments, and other tutorial resources after use to avoid ongoing charges.

## Avoid this

- Assuming Gemini or OpenAI-compatible Chat Completions executes tools automatically; the application must run tools and return tool results.
- Deploying before local testing, direct tool testing, or set_up initialization, which makes packaging, state, and IAM failures harder to debug.
- Forgetting required Google Cloud setup: project, billing, Vertex AI or Agent Platform APIs, service agents, IAM roles, ADC or Colab authentication, and regional configuration.
- Hardcoding secrets such as API keys, Reddit credentials, or Maps keys instead of using environment variables or Secret Manager.
- Packaging non-pickleable local agent objects, MCP toolsets, or API registry state instead of using root_agent.py, ModuleAgent, source deployment, or lazy initialization.
- Omitting deployment requirements, staging buckets, source packages, custom installation scripts, or runtime service account permissions needed by remote tools.
- Ignoring model, region, endpoint, and preview limitations such as global versus regional endpoints, context caching availability, model-specific forced or parallel function-calling support, and preview API schema changes.
- Reading outputs too early by failing to poll async deployments, tasks, evaluations, or indexing jobs until completed.

## From the notebooks

**[[agents-agent-engine-tutorial-a2a-on-agent-engine|Get started with A2A on Agent Engine]]**
- Test the A2A agent locally with set_up before deploying to Agent Engine.
- Define an AgentSkill with id, name, description, tags, examples, input modes, and output modes.
- Use context_id as the Vertex session_id to preserve continuity across A2A interactions.
- Use VertexAiSessionService when GOOGLE_CLOUD_AGENT_ENGINE_ID is present and InMemorySessionService for local execution.
- Return final answers as A2A artifacts and update task state through TaskUpdater.

---
_Back to [[Function Calling & Tools]] · [[Best Practices|Best Practices Map]]_
