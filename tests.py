"""Runs the agent with a fake model: no key and no quota."""

import asyncio
import unittest

from google.adk.models import BaseLlm, LlmResponse
from google.adk.runners import InMemoryRunner
from google.genai import types
from pydantic import PrivateAttr

from agent import build_agent
from agent.tools import get_exchange_policy, get_order


class FakeModel(BaseLlm):
    """Follows a script and keeps each request it received."""

    model: str = "fake"
    _script: list = PrivateAttr(default_factory=list)
    _received: list = PrivateAttr(default_factory=list)

    async def generate_content_async(self, llm_request, stream=False):
        self._received.append(llm_request.model_copy(deep=False, update={"contents": list(llm_request.contents)}))
        part = self._script.pop(0) if self._script else types.Part(text="done")
        yield LlmResponse(content=types.Content(role="model", parts=[part]))


def ask(question: str, *script) -> list:
    model = FakeModel()
    model._script = list(script)
    agent = build_agent()
    agent.model = model
    asyncio.run(InMemoryRunner(agent=agent, app_name="agent").run_debug(question, quiet=True))
    return model._received


def use(tool: str, **arguments) -> types.Part:
    return types.Part(function_call=types.FunctionCall(name=tool, args=arguments))


def result(request) -> dict:
    return request.contents[-1].parts[0].function_response.response


class Tools(unittest.TestCase):
    def test_known_order(self):
        self.assertEqual(get_order("1001")["status"], "shipped")

    def test_unknown_order_is_an_error_not_an_exception(self):
        self.assertEqual(get_order("9999"), {"result": "error", "message": "Order 9999 not found."})

    def test_policy_depends_on_the_reason(self):
        self.assertIn("7 days", get_exchange_policy("change_of_mind")["policy"])
        self.assertIn("90 days", get_exchange_policy("defect")["policy"])

    def test_unknown_reason_lists_the_accepted_ones(self):
        self.assertIn("change_of_mind, defect", get_exchange_policy("gift")["message"])


class Agent(unittest.TestCase):
    def test_model_reads_the_order_before_answering(self):
        requests = ask("Where is my order 1001?", use("get_order", number="1001"))
        self.assertEqual(len(requests), 2)
        self.assertEqual(result(requests[-1])["expected_delivery"], "Friday")

    def test_model_can_explain_a_missing_order(self):
        requests = ask("Where is my order 9999?", use("get_order", number="9999"))
        self.assertEqual(result(requests[-1])["result"], "error")

    def test_model_knows_only_the_two_read_only_tools(self):
        self.assertEqual(set(ask("hi")[0].tools_dict), {"get_order", "get_exchange_policy"})


if __name__ == "__main__":
    unittest.main()
