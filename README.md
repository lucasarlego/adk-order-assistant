# ADK order assistant

[Português](README.pt-BR.md)

A customer service agent for a shop that sells coffee gear, built with [Google ADK](https://google.github.io/adk-docs/).
It tells customers where their order is and when they can exchange a product.

**It only says what the shop's data says.** Orders and rules come from two Python functions, never from the model's memory.

## Run it

You need [uv](https://docs.astral.sh/uv/) and a free Gemini key from [Google AI Studio](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/lucasarlego/adk-order-assistant
cd adk-order-assistant
cp .env.example .env          # paste your key in GOOGLE_API_KEY
uv run --env-file .env main.py
```

An empty line exits. The tests use a fake model, so they need no key:

```bash
uv run tests.py
```

ADK also has its own web interface, useful to inspect each step:

```bash
uv run --env-file .env adk web
```

## Try it

| Ask | What happens |
|---|---|
| "Where is my order 1001?" | [`get_order`](agent/tools/orders.py) looks it up |
| "Where is my order 9999?" | the tool returns an error the agent can explain, not an exception |
| "My product arrived broken, can I exchange it?" | [`get_exchange_policy`](agent/tools/exchanges.py) brings the rule for that reason |
| "Where is my order?" | the agent asks for the number |

## How it works

```mermaid
flowchart LR
    C[Customer] --> A[LlmAgent]
    A -->|order number| O[get_order]
    A -->|reason| E[get_exchange_policy]
    O & E --> D[(Shop data)]
    O & E -->|result| A
    A --> C
```

```text
agent/
├── agent.py      start here: puts model, instruction and tools together
├── prompts.py    how the agent should behave
├── tools/        orders and exchanges
├── data.py       fictional data, in place of the shop's system
└── config.py     model, read from the environment
```

## Design decisions

- **Errors are data.** Every tool returns `result: ok` or `result: error` with a message, so the model can recover.
- **Rules live outside the prompt.** Exchange policies are looked up when needed: changing one does not touch the agent.
- **Read only.** No tool cancels or changes an order, and the agent is told not to promise it.
- **Answers in the customer's language.** The data is in English; the agent translates it.

The shop and the orders are fictional. In production, `agent/tools/` would call the real system and check that the order
belongs to who is asking.

## License

[MIT](LICENSE)
