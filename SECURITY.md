# Security Policy

## Reporting a vulnerability

If you find a security issue (for example a leaked credential in a commit, or a
script that could exfiltrate data), please report it privately:

- DM a maintainer in the [AI Marketing Hub Pro community](https://www.skool.com/ai-marketing-hub-pro), or
- open a [private security advisory](https://github.com/AI-Marketing-Hub/generative-ai/security/advisories/new).

Please do not open a public issue for security reports.

## Scope and posture

This is a knowledge brain, not a service. It is advisory and read-only:

- It needs **no credentials** to build or read. None are stored in the repo,
  the vault, or its history.
- It does **not** run Google Cloud workloads or make authenticated API calls.
- The build pipeline reads local files and (optionally) drives `codex` and a
  Claude Workflow for synthesis and verification; it performs no network writes.

## What we check

Every change is expected to keep the repo credential-free
(`git grep -inE 'api[_-]?key|secret|password|bearer|BEGIN .*PRIVATE KEY'`) and to
pass the lint gate and tests (see CI).
