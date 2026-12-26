"""Composition only: puts model, prompt and tools together."""

from google.adk.agents import LlmAgent

from .config import MODEL
from .prompts import INSTRUCTION
from .tools import get_exchange_policy, get_order


def build_agent() -> LlmAgent:
    return LlmAgent(
        name="order_assistant",
        model=MODEL,
        description="Answers questions about orders, deliveries and exchanges.",
        instruction=INSTRUCTION,
        tools=[get_order, get_exchange_policy],
    )


root_agent = build_agent()  # the name `adk web` looks for
