import json
from pathlib import Path

import httpx
from groq import Groq
from dotenv import load_dotenv

from config import SUMMARIZE_PROMPT_TEMPLATE
from llmsummarize import get_alert_summary

load_dotenv()


def build_prompt(alarm_json: dict) -> str:
    """Combine the static summarization template with one alarm payload."""
    pretty_alarm = json.dumps(alarm_json, indent=2)
    return f"{SUMMARIZE_PROMPT_TEMPLATE}\n{pretty_alarm}"


def main() -> None:
    # Choose your client here — swap for anthropicClient or ollama as needed
    client = Groq(http_client=httpx.Client(verify=False))

    sample_path = Path("sampleAlarm.json")
    with sample_path.open("r", encoding="utf-8") as f:
        alarms = json.load(f)

    for alarm in alarms:
        prompt = build_prompt(alarm)
        summary = get_alert_summary(client, prompt)
        print(summary)


if __name__ == "__main__":
    main()

