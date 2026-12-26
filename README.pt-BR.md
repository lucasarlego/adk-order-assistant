# Atendente de pedidos com ADK

[English](README.md)

Um agente de atendimento para uma loja de artigos para café, feito com o [Google ADK](https://google.github.io/adk-docs/).
Ele informa onde está o pedido e quando dá para trocar um produto.

**Ele só diz o que está nos dados da loja.** Pedidos e regras vêm de duas funções Python, nunca da memória do modelo.

## Rodar

Você precisa do [uv](https://docs.astral.sh/uv/) e de uma chave gratuita do Gemini, criada no
[Google AI Studio](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/lucasarlego/adk-order-assistant
cd adk-order-assistant
cp .env.example .env          # cole a sua chave em GOOGLE_API_KEY
uv run --env-file .env main.py
```

Enter sem texto encerra. Os testes usam um modelo falso e não precisam de chave:

```bash
uv run tests.py
```

O ADK também tem uma interface web própria, útil para inspecionar cada passo:

```bash
uv run --env-file .env adk web
```

## Experimente

| Pergunte | O que acontece |
|---|---|
| "Onde está o meu pedido 1001?" | [`get_order`](agent/tools/orders.py) consulta o pedido |
| "Onde está o meu pedido 9999?" | a ferramenta devolve um erro que o agente sabe explicar, não uma exceção |
| "Meu produto chegou com defeito, posso trocar?" | [`get_exchange_policy`](agent/tools/exchanges.py) traz a regra daquele motivo |
| "Cadê o meu pedido?" | o agente pede o número |

## Como funciona

```mermaid
flowchart LR
    C[Cliente] --> A[LlmAgent]
    A -->|número do pedido| O[get_order]
    A -->|motivo| E[get_exchange_policy]
    O & E --> D[(Dados da loja)]
    O & E -->|resultado| A
    A --> C
```

```text
agent/
├── agent.py      comece aqui: junta modelo, instrução e ferramentas
├── prompts.py    como o agente deve se comportar
├── tools/        pedidos e trocas
├── data.py       dados fictícios, no lugar do sistema da loja
└── config.py     modelo, lido do ambiente
```

## Decisões de projeto

- **Erro também é dado.** Toda ferramenta devolve `result: ok` ou `result: error` com uma mensagem, e o modelo se recupera.
- **As regras ficam fora do prompt.** A política de troca é consultada quando precisa: mudá-la não mexe no agente.
- **Só leitura.** Nenhuma ferramenta cancela ou altera um pedido, e o agente é instruído a não prometer isso.
- **Resposta no idioma do cliente.** Os dados estão em inglês; o agente traduz.

A loja e os pedidos são fictícios. Em produção, `agent/tools/` chamaria o sistema real e conferiria se o pedido é de quem
pergunta.

## Licença

[MIT](LICENSE)
