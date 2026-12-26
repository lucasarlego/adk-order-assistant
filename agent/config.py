"""Settings read from the environment (see .env.example)."""

import os

MODEL = os.getenv("ADK_MODEL", "gemini-3.5-flash")
