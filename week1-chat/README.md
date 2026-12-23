# week1-chat

## Copilot: Day 1

Sign in to the Copilot CLI with your GitHub account, then run this from the
project directory:

```powershell
uv run --with "microsoft-copilot-sdk>=2,<3" python -m scripts.hello_llm
```

The script builds one user message and passes it to `app.llm.copilot_chat`.
This example uses the stored Copilot login; it does not require an OpenAI key
or a token in `.env`. The other chat examples still use the OpenAI-compatible
client and its existing settings.