---
type: doc
area: gemini
repo_path: gemini/sample-apps/quickbot/multi-agent-travel-concierge-with-adk/backend/README.md
url: "https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/sample-apps/quickbot/multi-agent-travel-concierge-with-adk/backend/README.md"
tags:
  - doc
  - gemini
---

> [!quote] Repository doc · `gemini/sample-apps/quickbot/multi-agent-travel-concierge-with-adk/backend/README.md` · [Open on GitHub](https://github.com/GoogleCloudPlatform/generative-ai/blob/main/gemini/sample-apps/quickbot/multi-agent-travel-concierge-with-adk/backend/README.md)  ·  Part of [[Gemini Notebooks]]
## Setting up

Create a virtual environment on the root of the application and activate it.

```
python3 -m venv .venv
source .venv/bin/activate
pip3 install -r requirements.txt
```

### Running the set up script

```
python3 setup.py
```

### Running the application on local
Create a virtual environment, activate it, install the requirements, set environmental variables from local.env and run the application

```
. ./local.env
uvicorn main:app --reload --port 8080
```

---
_[[Repository Docs]] · [[index|Home]]_
