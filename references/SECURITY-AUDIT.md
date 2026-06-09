# Security Audit

Date: 2026-06-09. Scope: the full repository, its entire git history, the
codex-derived data, and the build scripts. Goal: confirm no credentials, API
keys, or other secrets are present.

## Method and results

| Check | Tool | Result |
|---|---|---|
| Live-key shapes (Google API key, GitHub/OpenAI/AWS/Slack tokens, private keys) across all 2120 history blobs | git cat-file + regex | **0 found** |
| Secondary patterns (keyword-assigned secrets, Bearer tokens, DB connection strings, DataForSEO creds, `.env` path) across full history | git cat-file + regex | 2 found (see Remediation) |
| Entropy + plugin scan of shipped content (incl. all `.raw/extracted/`) | detect-secrets 1.5.0 | 636 `source_sha1` content hashes (benign) + 12 documentation placeholders (benign), **0 real secrets** |
| Credential / key files tracked (`.env`, `auth.json`, `.pem`, `.key`, service account) | git ls-files | **none** |
| PII (maintainer private email) in content | git grep | **0** (commits use the GitHub `noreply` address) |
| Script safety: outbound network, `eval`/`exec`/`pickle`/`os.system`/`shell=True`, credential reads | grep review | **clean** (only `git clone`; env reads are vault-path overrides, not credentials) |

## Remediation applied

Two credential-looking strings originated from Google's own public notebooks
(`gemini/use-cases/graphrag/agentic_graph_rag_neo4j.ipynb` and
`gemini/deep-research/intro_deep_research.ipynb`): a demo `neo4j_password` and a
Colab `#@param` Bearer token. They were never in the shipped files (wiki pages or
extractions); they existed only inside the transient `.raw/text/` lean-text blobs
that were committed early and later untracked.

These were purged from **all** git history with `git filter-repo` (removing
`.raw/text`, `.raw/imagerefs`, `.raw/demo` from every commit), and the cleaned
history was force-pushed. A re-scan of the full rewritten history returns **0**.

Note: after a force-push, GitHub may retain the old commit objects as unreachable
until garbage collection. The strings are Google's already-public demo values in a
private repo, so residual exposure risk is negligible.

## Standing controls

- `.gitignore` keeps regenerable transients (`.raw/text`, `.raw/imagerefs`,
  `.raw/demo`) out of the repo permanently.
- CI runs a credential-shape scan on every push (`.github/workflows/ci.yml`).
- The brain needs no credentials to build or read; see `SECURITY.md`.
