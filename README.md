# network-alert-summarizer

Feed raw NETCONF alarm events and get structured, human-readable root-cause summaries from an LLM.

## Project structure

```
network-alert-summarizer/
├── main.py              # Entry point — loads sampleAlarm.json and prints summaries
├── llmsummarize.py      # Provider-agnostic get_alert_summary(client, message, model)
├── config.py            # SUMMARIZE_PROMPT_TEMPLATE (structured JSON output format)
├── sampleAlarm.json     # Sample NETCONF alarm payload
├── requirements.txt     # Python dependencies
├── .env.example         # Required environment variables (copy to .env)
```

## Setup

**1. Create and activate a virtual environment**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**2. Install dependencies**

```powershell
pip install -r requirements.txt
```

**3. Configure environment variables**

```powershell
Copy-Item .env.example .env
```

Edit `.env` and fill in your API keys:

```
GROQ_API_KEY=your_groq_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

## Run

```powershell
python main.py
```

## Switching LLM providers

In `main.py`, swap the `client` to change the provider used for summarization:

```python
# Groq (default)
from groq import Groq
client = Groq(http_client=httpx.Client(verify=False))

# Anthropic
from anthropic import Anthropic
client = Anthropic(http_client=httpx.Client(verify=False))

# Ollama (local)
import ollama
client = ollama
```

## `get_alert_summary` API

```python
from llmsummarize import get_alert_summary

summary = get_alert_summary(client, message)

# Override the model
summary = get_alert_summary(client, message, model="llama-3.1-8b-instant")
```

| Param     | Type              | Default                     | Description                        |
|-----------|-------------------|-----------------------------|------------------------------------|
| `client`  | Groq / Anthropic / ollama | **required**       | LLM client instance                |
| `message` | `str`             | **required**                | Alert text / prompt                |
| `model`   | `str`             | Provider default (see below)| Override the model name            |

**Default models per provider:**

| Provider  | Default model              |
|-----------|----------------------------|
| Groq      | `llama-3.3-70b-versatile`  |
| Anthropic | `claude-sonnet-4`          |
| Ollama    | `llama3.2`                 |

## Summary output format

The prompt in `config.py` instructs the model to respond with structured JSON:

```json
{
  "what_happened": "...",
  "likely_impact": "...",
  "recommended_action": "...",
  "urgency": "CRITICAL | HIGH | MEDIUM | LOW"
}
```

## Provider status

| Provider  | Status                          |
|-----------|---------------------------------|
| Groq      | ✅ Working                      |
| Anthropic | ⚠️ No credits available         |
| Ollama    | ⚠️ Blocked by proxy             |
