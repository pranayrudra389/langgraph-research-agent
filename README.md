# LangGraph Research Agent

An example LangGraph agent that delegates to OpenAI for reasoning and Tavily for web search. The agent wires a minimal research loop: the model can request tool calls, LangGraph orchestrates execution, and the final answer is streamed back to the console.

## Features
- LangChain 1.0 + LangGraph 1.0 compatible agent scaffold.
- Tavily search tool via the maintained `langchain-tavily` package.
- Environment-driven OpenAI model selection (`OPENAI_MODEL`, defaults to `gpt-4`).
- Graceful handling of outbound network failures in sandboxed environments.

## Requirements
- Python 3.10 or newer.
- OpenAI API key with access to the selected chat model.
- Tavily API key (free tier works for quick tests).

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

Create a `.env` file alongside `app.py` (the repo already includes an example) and provide:
```
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
# optional: override the default model
OPENAI_MODEL=gpt-4o-mini
```

## Running the Agent
```bash
python3 app.py
```

The script bootstraps the agent, asks “Who is the president of the United States?”, and prints the model’s final message. Feel free to edit the `messages` list in `app.py` to experiment with other prompts.

If you run inside a sandbox without network access, you will see `OpenAI or Tavily connection error: Connection error.`—this is expected. Re-run from an environment that allows outbound requests to use the full agent loop.

## Customization
- **Prompt**: Adjust the system prompt in `prompt.py`.
- **Model**: Change `OPENAI_MODEL` or modify `model.py` for other providers supported by LangChain.
- **Tools**: Add new LangChain tools to the list passed into `Agent(model, tools, ...)`.
- **Graph Logic**: Extend `agent.py` to add intermediate reasoning nodes or custom tool selection logic.

## Troubleshooting
- Ensure both API keys are present in the environment before running; missing keys raise validation errors from `langchain-openai` or `langchain-tavily`.
- Some third-party packages (e.g., `ccxt`) may pin older `aiohttp` versions. If you rely on them, upgrade or reinstall after installing `requirements.txt`.
- To update dependencies in the future, bump versions in `requirements.txt` and rerun `pip install -r requirements.txt`.
