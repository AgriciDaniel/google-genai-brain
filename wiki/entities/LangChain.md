---
type: entity
kind: framework
tags:
  - entity
official_docs: "https://python.langchain.com/docs/integrations/platforms/google/"
used_by: 34
updated: 2026-06-09
---

# LangChain

> [!info] A popular framework for composing LLM applications. Integrates with Vertex AI for chains, retrieval, and tool use.  ·  [Official docs](https://python.langchain.com/docs/integrations/platforms/google/)

## Related concepts

- [[Getting Started]] · [[Gemini Capabilities]] · [[Prompt Engineering]] · [[Function Calling & Tools]] · [[Agents & ADK]] · [[Agent Engine]] · [[RAG & Grounding]] · [[Vertex AI Search]] · [[Embeddings & Vector Search]] · [[Audio & Speech]] · [[Evaluation]] · [[Tuning & Customization]] · [[Open & Partner Models]] · [[MLOps & Deployment]] · [[Applied Use Cases]]

## Used in 34 notebooks

### Embeddings & Vector Search (1)
- [[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]] — Tunes text-embedding-005 for retrieval using synthetic Gemini queries and Document AI PDF chunks.

### Gemini (28)
- [[gemini-agent-engine-evaluating-langchain-agent-engine-prebuilt-template|Evaluating a LangChain Agent on Vertex AI Agent Engine (Prebuilt template)]] — Deploys and evaluates a LangChain Gemini agent on Vertex AI Agent Engine using Gen AI Evaluation.
- [[gemini-agent-engine-intro-agent-engine|Intro to Building and Deploying an Agent with Agent Engine in Vertex AI]] — Builds, tests, deploys, streams, customizes, and deletes a LangChain Gemini agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-langchain-vertex-ai-session-service|Persisting LangChain History with Vertex AI Session Service]] — Persists LangChain chat and tool history in Vertex AI Agent Engine Session Service.
- [[gemini-agent-engine-langgraph-human-in-the-loop|Building and Deploying a Human-in-the-Loop LangGraph Application with Agent Engine on Vertex AI]] — Builds, tests, deploys, and resumes a human-in-the-loop LangGraph agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-memory-get-started-with-memory-bank-langgraph|Get started with Vertex AI Memory Bank - LangGraph]] — Builds a LangGraph chatbot with Vertex AI Memory Bank for long-term personalized memory.
- [[gemini-agent-engine-tracing-agents-in-agent-engine|Debugging and Optimizing Agents: A Guide to Tracing in Agent Engine]] — Builds, deploys, and traces a Gemini LangChain agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-google-maps-agent|Building and Deploying a Google Maps API Agent with Agent Engine]] — Builds, tests, deploys, and queries a Gemini Google Maps agent on Vertex AI Agent Engine.
- [[gemini-agent-engine-tutorial-langgraph-rag-agent|Building a Multi-Agent RAG Application with LangGraph and Agent Engine]] — Builds and deploys a LangGraph multi-agent RAG app on Vertex AI Agent Engine with Cloud SQL vector stores.
- [[gemini-agent-engine-tutorial-mcp-toolbox-for-databases|Deploying an Agent with Agent Engine and MCP Toolbox for Databases]] — Deploys a Gemini hotel-booking agent on Agent Engine using Cloud SQL, Cloud Run Toolbox, and LangGraph.
- [[gemini-agent-engine-tutorial-vertex-ai-search-rag-agent|Building a Conversational Search Agent with Agent Engine and RAG on Vertex AI Search]] — Builds and deploys a Gemini movie-search RAG agent with LangChain, Agent Engine, and Vertex AI Search.
- [[gemini-evaluation-evaltask-approach-evaluate-langchain-chains|Evaluate LangChain]] — Evaluates a LangChain recipe chatbot with Vertex AI Rapid Evaluation and custom Gemini-based metrics.
- [[gemini-evaluation-evaltask-approach-evaluating-langgraph-agent|Evaluating Agents - Evaluate a LangGraph agent with Vertex AI Gen AI Evaluation Service]] — Evaluates a LangGraph Gemini agent with Vertex AI Gen AI Evaluation metrics and BYOD data.
- [[gemini-getting-started-intro-gemini-chat|Getting Started with Chat with Gemini]] — Shows stateful Gemini chat with Google GenAI SDK and LangChain on Vertex AI.
- [[gemini-orchestration-intro-langchain-gemini|Getting Started with LangChain 🦜️🔗 + Gemini API in Vertex AI]] — Introduces LangChain with Gemini on Vertex AI for prompts, embeddings, retrieval, memory, and chains.
- [[gemini-orchestration-langgraph-gemini-podcast|Build Your Own AI Podcasting Agent with LangGraph, Gemini, and Chirp 3]] — Builds a LangGraph podcast agent using Gemini research loops and Chirp 3 text-to-speech audio.
- [[gemini-prompts-examples-chain-of-thought-react|Chain of Thought & ReAct]] — Demonstrates CoT prompting and ReAct agents with Vertex AI, LangChain, Wikipedia, and BigQuery.
- [[gemini-sample-apps-photo-discovery-ag-web-ag-setup-re|Building a photo recognition agent: Agent Engine setup]] — Sets up and deploys a Gemini LangChain agent on Agent Engine with Wikipedia and Vertex AI Search tools.
- [[gemini-use-cases-code-code-retrieval-augmented-generation|Use Retrieval Augmented Generation (RAG) with Gemini API]] — Builds a LangChain RAG pipeline over GitHub code notebooks using Gemini and Vertex AI embeddings.
- [[gemini-use-cases-document-processing-summarization-large-documents-langchain|Text Summarization of Large Documents using LangChain 🦜🔗]] — Summarizes large PDFs with LangChain and Gemini using stuff, map-reduce, and refine chains.
- [[gemini-use-cases-graphrag-agentic-graph-rag-neo4j|🛡️ Agentic GraphRAG: Cybersecurity Threat Intelligence]] — Builds and deploys an ADK GraphRAG threat-intel agent using Neo4j and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-graph-rag-spanner-sdk-adk|GraphRAG on Google Cloud With Spanner and Vertex AI Agent Engine]] — Builds a GraphRAG Q&A agent with Spanner Graph, Gemini, ADK, and Vertex AI Agent Engine.
- [[gemini-use-cases-graphrag-tourism-agentic-graph-rag-neo4j|🌿 Eco-Nomad Swarm: 100% Real-Data Sustainable Travel Orchestration]] — Builds a Vertex AI ADK travel swarm using Neo4j GraphRAG and live APIs for sustainable trip briefs.
- [[gemini-use-cases-healthcare-react-gemini-healthcare-api|ReAct (Reasoning + Acting) + Custom tool for Healthcare NL API + Gemini 2.0 + LangChain]] — Builds a LangChain ReAct agent using Gemini 2.0 and Healthcare NLP to suggest medical billing codes.
- [[gemini-use-cases-retrieval-augmented-generation-rag-based-on-sensitive-data-protection-using-faker|RAG Based on Sensitive Data Protection using Faker]] — Builds a RAG flow that anonymizes PII with Cloud DLP, Faker, Firestore, Chroma, and Gemini.
- [[gemini-use-cases-retrieval-augmented-generation-intra-knowledge-qna|Intra Knowledge QnA]] — Builds a Vertex AI and LangChain RAG Q&A app over an IRS PDF using Chroma embeddings.
- [[gemini-use-cases-retrieval-augmented-generation-llamaindex-rag|Leverage LlamaIndex with Vertex AI Vector Search to perform question answering RAG]] — Builds LlamaIndex RAG on Vertex AI Vector Search, compares prompts, and adds multi-document agents.
- [[gemini-use-cases-retrieval-augmented-generation-rag-qna-with-bq-and-featurestore|Building a Gen AI RAG application with Vertex AI Feature Store and BigQuery]] — Builds a LangChain RAG Q&A app using BigQuery Vector Search and Vertex AI Feature Store.
- [[gemini-use-cases-retrieval-augmented-generation-scalable-rag-with-bigframes|Production & Scalable RAG Pipeline Using BigFrames]] — Builds a scalable BigFrames RAG pipeline over Stack Overflow data with BigQuery, Vertex AI, and LangChain.

### Open Models (2)
- [[open-models-serving-vertex-ai-ollama-gemma2-rag-agent|Running a Gemma 2-based agentic RAG with Ollama on Vertex AI and LangGraph]] — Deploys a Gemma 2 Ollama container on Vertex AI and uses it in a LangGraph SQL RAG agent.
- [[open-models-use-cases-cloud-run-ollama-gemma2-rag-qa|Cloud Run GPU Inference: Gemma 2 RAG Q&A with Ollama and LangChain]] — Deploys Gemma 2 on Cloud Run GPU with Ollama and builds a LangChain RAG Q&A chain.

### Vertex AI Search (2)
- [[search-vertexai-search-options-vertex-ai-search-website-summary|Q&A Chatbot with Vertex AI Search for summarized website results without advanced indexing]] — Builds a Q&A flow that searches a Vertex AI Search website data store, fetches the top page, and summarizes it with Gemini.
- [[search-vertexai-search-options-vertexai-search-options|Building Search Applications with Vertex AI Search]] — Builds Vertex AI Search workflows using Search API, Gemini grounding, and LangChain retrieval.

### Workshops (1)
- [[workshops-ai-agents-ai-agents-for-engineers|AI Agents for Engineers (Evolution of AI Agents)]] — Compares zero-shot, LangChain, and LangGraph essay generation with Gemini and Tavily search.

---
_Entity · [[entities|All entities]] · [[index|Home]]_
