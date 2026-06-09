---
type: best-practices
concept: Applied Use Cases
tags:
  - best-practices
notebooks: 17
updated: 2026-06-09
---

# Applied Use Cases — Best Practices

> [!tip] Distilled from 17 notebooks tagged [[Applied Use Cases]] in the GoogleCloudPlatform/generative-ai repository.

## From the notebooks

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-custom-topics|Customizing Memory Topics]]**
- Create a baseline with default managed topics before adding custom topics.
- Use the same conversation for default and custom engines to make the comparison apples-to-apples.
- Keep custom topics focused on separate domain dimensions to reduce overlap and improve precision.
- Write detailed topic descriptions with examples and exclusions for what belongs in other topics.
- Use realistic few-shot conversations that show the desired memory extraction style.

**[[agents-agent-engine-memory-bank-get-started-with-memory-bank-governance|Governance with Vertex AI Memory Bank]]**
- Use GenerateMemories with direct_memories_source or direct_contents_source when consolidation is needed instead of manual create.
- Set granular TTL values for different memory creation and update paths.
- Use scopes such as user_id to isolate customer memories.
- Use managed topic labels to filter customer data by category.
- Use revision labels such as data_source and verified for governance workflows.

**[[agents-gemini-data-analytics-a2a-http-sample|Gemini Data Analytics: A2A HTTP API Sample]]**
- Retrieve the Agent Card first to verify connectivity and agent capabilities.
- Use uuid.uuid4() to create unique message_id values.
- Use blocking=False for long-running tasks and poll terminal task states.
- Use bounded backoff while polling task status.
- Inspect both task artifacts and direct message content or metadata.

**[[agents-gemini-data-analytics-a2a-sdk-sample|Gemini Data Analytics: A2A SDK API Sample]]**
- Use Google Cloud user authentication and refresh credentials before creating the client.
- Pass the bearer token through an httpx.AsyncClient Authorization header.
- Use the high-level a2a-sdk instead of manual stubs.
- Enable streaming and polling in ClientConfig.
- Use a UUID for each A2A message_id.

**[[agents-gemini-data-analytics-intro-gemini-data-analytics-http|Intro to Gemini Data Analytics]]**
- Provide critical context for the agent through system_instruction.
- Attach example_queries and glossary_terms when using BigQuery datasources.
- Attach looker_golden_queries only when Looker is selected and the flag is enabled.
- Use updateMask when patching data agent fields.
- Route streamed system messages by type: text, schema, data, chart, and error.

**[[agents-gemini-data-analytics-intro-gemini-data-analytics-sdk|Intro to Gemini Data Analytics]]**
- Provide business and data context in system_instruction to improve answer quality.
- Use structured datasource references for BigQuery, Looker, or Looker Studio.
- Add BigQuery example queries and glossary terms when available.
- Use validated Looker golden queries when using Looker context.
- Preserve existing IAM policy by getting it before setting updated permissions.

**[[agents-managed-agents-managed-agents-world-cup-analysis|Managed Agents API - Analyzing the 2026 World Cup]]**
- Validate project API enablement and IAM roles before creating the agent.
- Mask access tokens in logs instead of printing full secrets.
- Refresh OAuth tokens when missing or expired.
- Use timezone-aware UTC expiry checks for credentials.
- Keep agent skills in a configured Cloud Storage bucket or use the Google Cloud Skills Registry.

**[[audio-music-getting-started-lyria3-music-generation|Lyria 3 Music Generation]]**
- Set response_modalities to include both AUDIO and TEXT when both outputs are needed.
- Provide genre, vocal style, and instruments in prompts for text-to-music generation.
- Use types.Part.from_bytes with the correct image MIME type for image-conditioned generation.
- Read PROJECT_ID and LOCATION from environment variables when notebook parameters are unset.
- Clean model text output before displaying Markdown and audio.

**[[audio-speech-getting-started-get-started-with-chirp3-instant-custom-voice|Get started with Chirp 3: Instant custom voice]]**
- Use application default credentials and set the quota project before API calls.
- Separate reference audio and voice talent consent audio in the generateVoiceCloningKey request.
- Base64-encode WAV audio before sending it in the JSON payload.
- Check for missing audioContent before trying to play generated audio.
- Encapsulate REST calls and audio conversion in helper functions before wiring the UI.

**[[audio-speech-use-cases-podcast-multi-speaker-podcast|Create a Multi-Speaker Podcast with Gemini 2.0 & Text-to-Speech]]**
- Use controlled generation with response_mime_type set to application/json and a response_schema.
- Parse Gemini output with json.loads and handle JSONDecodeError and KeyError.
- Skip audio synthesis when no dialogue is generated.
- Use a regional Text-to-Speech API endpoint based on TTS_LOCATION.
- Keep speaker labels constrained to R and S for MultiSpeakerMarkup turns.

**[[audio-speech-use-cases-storytelling-storytelling|Narrate a Multi-character Story with Gemini and Text-to-Speech]]**
- Use response_schema with Gemini to produce structured output for downstream processing.
- Use a narrator voice for scene settings and title narration.
- Filter available voices before assigning them to characters.
- Use one Text-to-Speech call per dialogue line when different voices are required.
- Combine generated clips with short silence between lines and remove intermediate MP3 files.

**[[embeddings-hybrid-search|Combining Semantic & Keyword Search: A Hybrid Search Tutorial with Agent Platform Vector Search]]**
- Store both embedding and sparse_embedding on each item when building a hybrid index.
- Fit the sparse vectorizer on the corpus before generating item and query sparse embeddings.
- Use rrf_ranking_alpha to control the weight between dense and sparse search results.
- Consider subword tokenizers, BM25, or SPLADE instead of basic word-level TF-IDF for production requirements.
- Use fast Vector Search retrieval followed by reranking for higher-quality production retrieval or recommender systems.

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

**[[gemini-agent-engine-tutorial-ag2-on-agent-engine|AG2 (formerly Autogen) Multi-Agents Example on Vertex AI Agent Engine]]**
- Authenticate in Colab with google.colab.auth or use Application Default Credentials outside Colab.
- Test ResearchApp locally before deploying to Vertex AI Agent Engine.
- Use Cache.disk() to reduce inference cost.
- Use human_input_mode="NEVER" for the deployed UserProxyAgent query flow.
- Clean up deployed Agent Engines to avoid unnecessary costs.

**[[gemini-agent-engine-tutorial-google-maps-agent|Building and Deploying a Google Maps API Agent with Agent Engine]]**
- Test individual tool functions before wiring them into the agent.
- Test the agent locally before deploying it to Agent Engine.
- Use temperature 0 for deterministic agent behavior in this workflow.
- Declare deployment requirements explicitly in the Agent Engine create config.
- Grant only the needed Storage Object User role to the Agent Engine service account for bucket access.

---
_Back to [[Applied Use Cases]] · [[Best Practices|Best Practices Map]]_
