---
type: best-practices
concept: Evaluation
tags:
  - best-practices
notebooks: 5
updated: 2026-06-09
---

# Evaluation — Best Practices

> [!tip] Distilled from 5 notebooks tagged [[Evaluation]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

**[[embeddings-task-type-embedding|Using "task type" embeddings for improving RAG search quality]]**
- Use QUESTION_ANSWERING for question texts and RETRIEVAL_DOCUMENT for answer documents in Q&A RAG.
- Use SEMANTIC_SIMILARITY as a baseline when comparing retrieval quality.
- Evaluate search quality with ranking metrics such as Mean Reciprocal Rank.
- Batch multiple texts per embedding API call to reduce repeated calls.
- Consider tuning text embeddings when pre-trained task-type embeddings do not fit proprietary or specialized content.

**[[gemini-agent-engine-evaluating-crewai-agent-engine-customized-template|Evaluate a CrewAI agent on Vertex AI Agent Engine (Customized template)]]**
- Evaluate agents both online and offline, using subjective and objective evaluation signals.
- Track single tool selection, trajectory order, response generation, latency, and failure rate when evaluating agents.
- Use reference trajectories in the evaluation dataset when checking expected tool calls.
- Wrap custom agent output so it includes response and predicted_trajectory for evaluation.
- Clean up experiments and remote agents after the notebook run.

**[[gemini-agent-engine-evaluating-langchain-agent-engine-prebuilt-template|Evaluating a LangChain Agent on Vertex AI Agent Engine (Prebuilt template)]]**
- Evaluate agents with both objective metrics and subjective feedback to build trust in behavior.
- Use agent_executor_kwargs={"return_intermediate_steps": True} so tool calls can be evaluated.
- Prepare evaluation data with prompts and reference trajectories for tool and trajectory metrics.
- Evaluate single tool selection before broader trajectory and response quality metrics.
- Use custom pointwise metrics when response quality depends on whether the response follows tool choices.

**[[gemini-agent-engine-evaluating-langgraph-agent-engine-customized-template|Evaluate a LangGraph agent on Vertex AI Agent Engine (Customized template)]]**
- Evaluate agents both online and offline using subjective and objective signals.
- Use prompts, reference responses, and reference trajectories in evaluation datasets when available.
- Start with single tool selection, then evaluate full trajectories and generated responses.
- Use trajectory metrics such as exact match, in-order match, any-order match, precision, and recall.
- Parse custom agent output into response and predicted_trajectory before passing it to EvalTask.

---
_Back to [[Evaluation]] · [[Best Practices|Best Practices Map]]_
