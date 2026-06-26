import httpx
import ollama
from dotenv import load_dotenv
from groq import Groq
from anthropic import Anthropic

load_dotenv()
groqClient = Groq(http_client=httpx.Client(verify=False))  # or omit if env var is set
anthropicClient = Anthropic(http_client=httpx.Client(verify=False))

def get_alert_summary(
    client,
    message: str,
    model: str = None,
) -> str:
    """Return a summary using the supplied LLM client.

    Args:
        client:  A Groq, Anthropic, or ollama module instance.
        message: The alert text / prompt to summarize.
        model:   Model name override. Falls back to a sensible default per provider.
    """
    if isinstance(client, Groq):
        resolved_model = model or "llama-3.3-70b-versatile"
        response = client.chat.completions.create(
            model=resolved_model,
            messages=[{"role": "user", "content": message}],
        )
        return response.choices[0].message.content

    if isinstance(client, Anthropic):
        resolved_model = model or "claude-sonnet-4"
        response = client.messages.create(
            model=resolved_model,
            max_tokens=1024,
            messages=[{"role": "user", "content": message}],
        )
        return response.content[0].text

    # Ollama is a module, not a class instance — accept it by duck-typing
    if hasattr(client, "chat") and callable(client.chat):
        resolved_model = model or "llama3.2"
        response = client.chat(
            model=resolved_model,
            messages=[{"role": "user", "content": message}],
        )
        return response.message.content

    raise TypeError(f"Unsupported client type: {type(client)}")

