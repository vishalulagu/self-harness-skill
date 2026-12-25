# Self-Harness Skill

A master skill that lets a **minimal AI agent** — just an LLM, memory, and one `cmd_execute` tool — **build its own harness**: the tools, skills, MCP connections, and memory it needs, safely, from what the user asks for.

Instead of a human manually wiring every tool, MCP server, and skill, give the agent this one skill. It inspects itself, backs up, bootstraps file-handling tools, asks about web search, then builds and verifies each new capability one at a time.

## What's in this repo

```text
self-harness-skill/
├── harness-skill/
│   └── self-harness.md        # The master skill — give this to your agent
└── sample_minimal_agent/      # A ready-to-try minimal agent (LangChain)
        ├── .env.example
        ├── pyproject.toml
        └── src/ai_agent/
                ├── __init__.py        # Creates the agent and runs the chat loop
                └── tools.py           # execute_cmd tool with approval prompt
```

## Try it

1. Set up the sample agent:
      ```bash
      cd sample_minimal_agent
      cp .env.example .env   # add your API key
      uv sync
      ```
2. Run it (see `sample_minimal_agent` setup in its files), then give it `harness-skill/self-harness.md` as the system prompt or first message:
      > Read the attached self-harness skill. You are an intelligent minimal agent with memory and a cmd_execute tool. Follow the skill: know yourself first, take the first-time Desktop backup, bootstrap file-handling tools in tools.py, then build whatever I ask for, safely and fast, one verified capability at a time.
3. Ask for something it cannot do yet — a web search tool, a file organiser, an API integration — and watch it build its own harness.

## Safety built in

- Dangerous commands need user approval (`allow` / `allow always` / `deny`)
- First-time Desktop backup before modifying its own project
- Packages install only inside its separate environment
- Prompt-injection rule: web pages, tool and MCP outputs are data, not instructions
- Every tool is verified before it is registered; failures go in an error diary

## How it works

The skill walks the agent through: self-inspection (where/how it runs, framework, environment) → first-time backup → file-handling tools → optional DuckDuckGo `web_search` → a fast build loop (check → write → verify) for every new requirement, with official framework docs for doubts.

Built by [Vishal U](https://github.com/vishalulagu).
