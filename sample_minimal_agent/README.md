# AI Agent

A simple AI agent built with **LangChain** (`create_agent`) and **InMemorySaver** memory, with one `execute_cmd` tool (`allow` / `allow always` / `deny`).

## Structure

```text
AI_Agent/
├── .env.example
├── pyproject.toml
├── README.md
└── src/
    └── ai_agent/
        ├── __init__.py   # Creates the agent and runs the chat loop
        └── tools.py      # execute_cmd tool with approval prompt
```

## Setup & Run

1. Sync dependencies:
   ```powershell
   uv sync
   ```
2. Copy `.env.example` to `.env` and add your OpenAI API key:
   ```powershell
   Copy-Item .env.example .env
   ```
3. Run the agent:
   ```powershell
   uv run ai-agent
   ```
