"""The only file that talks to Claude. It returns a real reply or raises an error."""

import os

DEFAULT_MODEL = "claude-haiku-5-5"


def ask_claude(system: str, message: str, client=None) -> str:
    """Send one message and return the reply. Tests pass in a stand-in client."""
    if client is None:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. Copy .env.example to .env and add your key."
            )
        from anthropic import Anthropic

        client = Anthropic()

    reply = client.messages.create(
        model=os.environ.get("CLAUDE_MODEL") or DEFAULT_MODEL,
        max_tokens=1000,
        system=system,
        messages=[{"role": "user", "content": message}],
    )
    text = "".join(block.text for block in reply.content if block.type == "text").strip()
    if not text:
        raise RuntimeError("Claude returned no text.")
    if reply.stop_reason == "max_tokens":
        raise RuntimeError("Claude's reply was cut off. Raise max_tokens and try again.")
    return text
