---
type: best-practices
concept: "Embeddings & Vector Search"
tags:
  - best-practices
notebooks: 17
updated: 2026-06-09
---

# Embeddings & Vector Search — Best Practices

> [!tip] Distilled from 17 notebooks tagged [[Embeddings & Vector Search]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank|Get started with Vertex AI Memory Bank]]**
- Use a stable user_id scope to retrieve memories for a specific guest.
- Store the complete conversation in a session before generating memories.
- Use scope-based retrieval for complete profiles or small memory sets.
- Use similarity search for specific questions, many memories, fast targeted responses, or conversational context.
- Delete the Agent Engine and memories after the tutorial to avoid charges.

**[[agents-skill-registry-intro-skill-registry|Intro to Skill Registry]]**
- Use a mandatory SKILL.md file with YAML frontmatter and markdown instructions.
- Make the skill name a unique identifier matching the skill package name.
- Start the skill description in third person as a capability statement.
- Use local_path so the SDK packages, compresses, uploads, provisions, and indexes the skill.
- Use timestamped skill IDs to avoid collisions during registration.

**[[embeddings-anomaly-sampling-engine|🛡️ AI Brand Safety: Three-Tier Agent Anomaly Detection]]**
- Compare prompts, tool calls, and responses against separate Vector Search indices to reduce structural false positives.
- Generate industry-specific golden baselines using the agent instruction and INDUSTRY_VERTICAL.
- Request JSON from Gemini with response_mime_type="application/json" and parse it with json.loads.
- Log full execution traces to BigQuery as a flight recorder for later threshold tuning without new LLM calls.
- Route safety finish reasons and novelty anomalies to Tier 1 for 100% audit.

**[[embeddings-bigquery-import|Import from BigQuery into Vector Search]]**
- Initialize aiplatform with project and location before creating the index.
- Use BATCH_UPDATE when creating the index for BigQuery import.
- Map BigQuery columns explicitly to datapoint fields including id_column and embedding_column.
- Include restricts and numeric_restricts mappings when filterable fields are present.
- Check the REST response status code and print error text on failure.

**[[embeddings-bigquery-ml-gemini-and-oss-text-embedding|Use Gemini and OSS Text-Embedding Models Against Your BigQuery Data]]**
- Create a dedicated BigQuery dataset for demo tables and models.
- Filter out NULL text values before calling ML.GENERATE_EMBEDDING.
- Use the same ML.GENERATE_EMBEDDING interface for managed Gemini and deployed OSS remote models.
- Adjust min_replica_count, max_replica_count, and machine_type to balance scalability and cost.
- For batch workloads, deploy the OSS model, run inference, then immediately undeploy it.

**[[embeddings-embedding-similarity-visualization|Visualizing embedding similarity from text documents using t-SNE plots]]**
- Use environment variables for GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_REGION when notebook parameters are not provided.
- Subsample with stratification so labels are roughly evenly distributed.
- Clean emails, names, From headers, and Subject markers before embedding text.
- Use retry logic around embedding requests with a 300 second timeout.
- Set output_dimensionality to 768 before applying t-SNE for visualization.

**[[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]]**
- Store both embedding and sparse_embedding on each item when building a hybrid index.
- Fit the sparse vectorizer on the corpus before generating item and query sparse embeddings.
- Use rrf_ranking_alpha to control the weight between dense and sparse search results.
- Consider subword tokenizers, BM25, or SPLADE instead of basic word-level TF-IDF for production requirements.
- Use fast Vector Search retrieval followed by reranking for higher-quality production retrieval or recommender systems.

**[[embeddings-intro-textemb-vectorsearch|Getting Started with Text Embeddings + Agent Platform Vector Search]]**
- Limit tutorial data size from the 23 million row Stack Overflow table before loading into memory.
- Batch embedding requests and add delay to avoid quota errors.
- Use dot product for similarity with the Google embedding model shown.
- Store Vector Search input as JSONL with id and embedding fields.
- Match index dimensions to the embedding output dimensionality.

**[[embeddings-intro-embeddings-tuning|Get started with embeddings tuning on Agent Platform]]**
- Prepare corpus, query, and labels files in the format required by embedding tuning.
- Split labels into train and test sets before running the tuning pipeline.
- Use a timestamped Cloud Storage path for tuning artifacts.
- Evaluate tuned embeddings with pipeline-produced NDCG metrics.
- Create cleanup flags for endpoint, model, job, bucket objects, and local tutorial files.

**[[embeddings-intro-multimodal-embeddings|Introduction to Gemini Multimodal Embeddings]]**
- Embed multiple text prompts in one API call for efficiency.
- Use output_dimensionality to reduce storage cost and improve search speed when lower dimensions are acceptable.
- Choose input structure deliberately: one Content object aggregates parts into one embedding, while multiple contents return separate embeddings.
- Create post-level multimodal representations by aggregating separate embeddings, for example by averaging.
- Truncate PDFs before embedding when they exceed the six-page limit.

**[[embeddings-large-embs-generation-for-vvs|Handling large-scale embedding generation for Agent Platform Vector Search]]**
- Throttle API calls to stay within embedding quota limits.
- Use multithreading to reduce latency impact and improve quota utilization.
- Checkpoint generated embeddings periodically to Cloud Storage.
- Record errors to a log file during long-running jobs.
- Use moderate text batch sizes such as 20 instead of always using the maximum 250.

**[[embeddings-task-type-embedding|Using "task type" embeddings for improving RAG search quality]]**
- Use QUESTION_ANSWERING for question texts and RETRIEVAL_DOCUMENT for answer documents in Q&A RAG.
- Use SEMANTIC_SIMILARITY as a baseline when comparing retrieval quality.
- Evaluate search quality with ranking metrics such as Mean Reciprocal Rank.
- Batch multiple texts per embedding API call to reduce repeated calls.
- Consider tuning text embeddings when pre-trained task-type embeddings do not fit proprietary or specialized content.

**[[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-audit-logs|Log Anomaly Detection & Investigation with Text Embeddings + BigQuery Vector Search]]**
- Aggregate daily user actions before embedding to make log analysis easier, faster, and more cost-effective.
- Include principal, action, resource, container, channel, IP, and count in the text used for embeddings.
- Normalize resource IDs and user-agent channels with BigQuery UDFs before embedding.
- Remove exact duplicate matches when comparing suspicious actions to historical actions.
- Use distance thresholds and visualizations to support anomaly investigation.

**[[embeddings-use-cases-outlier-detection-bq-vector-search-outlier-detection-infra-logs|Anomaly Detection of Infrastructure Logs using Gemini and BigQuery Vector Search]]**
- Group raw logs by a meaningful session identifier before summarization.
- Use a one-shot prompt and instruct Gemini not to repeat raw logs or speculate.
- Persist intermediate outputs in BigQuery tables so long-running jobs can resume after failures.
- Batch ML.GENERATE_TEXT calls to reduce loss from timeouts or quota exhaustion.
- Use CLUSTERING task_type for embeddings when the downstream task is clustering-based anomaly detection.

**[[embeddings-vector-search-2-intro|Introduction to Agent Platform Vector Search 2.0]]**
- Use a schema-enforced collection with separate data_schema and vector_schema.
- Use auto-embeddings by leaving vectors empty when vertex_embedding_config is configured.
- Use random.seed(42) for reproducible sampling of the product dataset.
- Use batch_create_data_objects instead of one create request per product for bulk imports.
- Use task_type="RETRIEVAL_DOCUMENT" for indexed product names and task_type="QUESTION_ANSWERING" for semantic queries.

**[[embeddings-vector-search-2-quickstart|Vector Search 2.0 Public Preview Quickstart]]**
- Define data_schema and vector_schema before creating data objects.
- Normalize generated dense vectors before storing or searching them.
- Sort sparse embedding indices when generating sparse vectors.
- Use batch create, batch update, batch delete, and batch search for multi-object operations.
- Use output_fields to control returned data, vector, and metadata fields.

**[[embeddings-vector-search-quickstart|Agent Platform Vector Search Quickstart]]**
- Use STREAM_UPDATE when product catalog changes should appear in search results quickly.
- Use a public endpoint unless there is a specific VPC requirement; it is IAM-secured by default.
- Batch streaming upserts in chunks of 1000 datapoints.
- Reuse existing indexes and endpoints if a Colab runtime disconnects during long operations.
- Delete index endpoints and indexes after the tutorial to avoid unexpected costs.

---
_Back to [[Embeddings & Vector Search]] · [[Best Practices|Best Practices Map]]_
