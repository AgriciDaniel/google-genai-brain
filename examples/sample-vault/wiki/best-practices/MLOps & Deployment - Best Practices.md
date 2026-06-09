---
type: best-practices
concept: "MLOps & Deployment"
tags:
  - best-practices
notebooks: 1
updated: 2026-06-09
---

# MLOps & Deployment — Best Practices

> [!tip] Distilled from 1 notebooks tagged [[MLOps & Deployment]] in the GoogleCloudPlatform/generative-ai repository. The **From the notebooks** section below cites the per-notebook source for grounding.

## Do this

- Keep project, region, model, bucket, endpoint, and runtime settings explicit and reusable through config files or environment variables.
- Use reproducible packaging: Dockerfile, requirements.txt, setup.py, Terraform, managed SDK deployment options, or Cloud Storage model snapshots depending on the runtime.
- Test agents, custom handlers, tool definitions, serving containers, and prediction paths locally before deploying to Agent Runtime, Agent Engine, Vertex AI, Cloud Run, or GKE.
- Store durable session state, memory, datasets, pipeline artifacts, model artifacts, and evaluation outputs outside ephemeral runtimes using managed services such as Vertex AI Sessions, Memory Bank, Cloud Storage, BigQuery, or Vertex AI Experiments.
- Use dedicated service accounts and grant explicit roles for Vertex AI, Artifact Registry, Cloud Storage, Cloud Build, Cloud Run, Cloud SQL, Secret Manager, Dataflow, GKE, and Discovery Engine as required.
- Keep production services private by default with IAM authentication; avoid tutorial-only unauthenticated Cloud Run, Toolbox, or function deployments in production.
- Check supported deployment options, EULAs, gated-model access, quotas, accelerator availability, machine compatibility, and regional constraints before deploying models.
- Use Secret Manager or fine-grained tokens for Hugging Face and tool credentials instead of baking secrets into images or source code.
- Poll asynchronous operations until terminal states and fail clearly when batch prediction, tuning, pipeline, Dataflow, deployment, or agent creation jobs do not succeed.
- Use tracing, logs, Cloud Trace filters, DataFrames, sampled BigQuery outputs, row-level metrics, and aggregate summaries to debug and evaluate deployed systems.
- For RAG and batch workflows, validate input schemas, use separate training, validation, and prediction subsets, partition large tables, deduplicate incremental outputs, and avoid loading large BigQuery data into local memory.
- Tune serving concurrency, keep-alive settings, startup warming, autoscaling targets, GPU memory settings, and model length or LoRA limits based on accelerator capacity.
- Use parameterized SQL, request timeouts, retry handling, JSON validation, and explicit HTTP method checks when agents or functions call external tools or services.
- Clean up tutorial resources aggressively, including agents, endpoints, buckets, datasets, Cloud Run services, GKE clusters, Artifact Registry repositories, Cloud SQL instances, pipeline jobs, and local directories.

## Avoid this

- Forgetting to enable required APIs, billing, ADC authentication, service-agent roles, or project and region variables before running deployment code.
- Using in-memory session storage for production agents, which loses state on shutdown and does not work reliably across scaled Cloud Run or GKE instances.
- Deploying unauthenticated Cloud Run, Toolbox, or function services from tutorial samples without replacing them with production IAM authentication.
- Assuming asynchronous operations are complete immediately instead of polling agent creation, batch prediction, Dataflow, tuning, deployment, pod readiness, or pipeline state.
- Ignoring region, quota, accelerator, and machine compatibility constraints, especially for Cloud Run GPU, H100 or L4 deployments, Model Garden endpoints, and US-region BigQuery data.
- Mishandling gated Hugging Face models by missing license acceptance, read-only tokens, Secret Manager usage, or required service-account permissions.
- Loading large BigQuery or model artifacts into local memory or container images without considering BigFrames remote functions, Cloud Storage transfers, GCS FUSE paths, startup time, and storage limits.
- Leaving endpoints, agents, buckets, datasets, clusters, Cloud SQL instances, Artifact Registry repositories, Cloud Functions, or Cloud Run services running after tutorials, causing unnecessary charges.

## From the notebooks

**[[agents-agent-engine-tutorial-deploy-your-containerised-agent|Deploy your containerized agent on Agent Runtime (prev. Agent Engine)]]**
- Stores project, model, model region, and location settings in config.json for the containerized agent.
- Uses a Dockerfile and requirements.txt to make the agent runtime reproducible.
- Wraps the ADK root_agent with agent_engines.AdkApp before exposing runtime endpoints.
- Defines both regular and streaming FastAPI endpoints for agent invocation.
- Uses agent_framework="google-adk" so the deployed agent can be used through the Google Cloud console playground.

---
_Back to [[MLOps & Deployment]] · [[Best Practices|Best Practices Map]]_
