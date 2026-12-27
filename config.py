""" Configuration file for the assistant module."""

import os
 
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise ValueError("ANTHROPIC_API_KEY is missing. Check your .env file.") 

MODEL_NAME = "claude-haiku-5-5"
MAX_TOKENS = 1024


def create_llm() -> ChatAnthropic:
    """Create the Claude chat model with the project's settings."""
    return ChatAnthropic(model=MODEL_NAME, max_tokens=MAX_TOKENS)

llm = create_llm()
