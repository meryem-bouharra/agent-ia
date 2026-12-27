"""AI agent in the terminal, using Groq's free API.

Usage: python agent.py YOUR_API_KEY
"""
import getpass
import json
import os
import sys

from openai import OpenAI, OpenAIError

from tools import FUNCTIONS, TOOLS

MODEL = os.environ.get("AGENT_MODEL", "openai/gpt-oss-120b")
SYSTEM = (
    "You are a helpful assistant working in the user's project folder. "
    "Use the tools when you need facts about files. Be concise."
)


def get_api_key():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("GROQ_API_KEY") or getpass.getpass("Groq API key: ")


def call_tool(call):
    print(f"  [tool] {call.function.name} {call.function.arguments}")
    try:
        args = json.loads(call.function.arguments or "{}")
        return FUNCTIONS[call.function.name](**args)
    except Exception as e:  # the model sees the error and can adapt
        return f"Error: {e}"


def run_agent(client, messages, max_steps=10):
    for _ in range(max_steps):
        response = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOLS
        )
        msg = response.choices[0].message
        entry = {"role": "assistant", "content": msg.content or ""}
        if msg.tool_calls:
            entry["tool_calls"] = [c.model_dump() for c in msg.tool_calls]
        messages.append(entry)

        if not msg.tool_calls:
            return msg.content or "(no answer)"

        for call in msg.tool_calls:
            messages.append(
                {"role": "tool", "tool_call_id": call.id, "content": call_tool(call)}
            )
    return "Stopped: step limit reached."


def main():
    client = OpenAI(api_key=get_api_key(), base_url="https://api.groq.com/openai/v1")
    messages = [{"role": "system", "content": SYSTEM}]
    print("Agent ready. Type 'reset' to clear memory, 'quit' to exit.")

    while True:
        try:
            task = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if task == "quit":
            break
        if task == "reset":
            del messages[1:]
            continue
        if not task:
            continue

        checkpoint = len(messages)
        messages.append({"role": "user", "content": task})
        try:
            print("\nAgent:", run_agent(client, messages))
        except OpenAIError as e:
            del messages[checkpoint:]  # drop the failed turn
            print(f"\nAPI error: {e}")


if __name__ == "__main__":
    main()
