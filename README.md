# agent-ia

A small AI agent for the terminal, using Groq's free tier. Needs Python 3.9+.

## Setup

1. Create a free key at https://console.groq.com/keys
2. Install:

       cd agent-ia
       python -m venv .venv
       source .venv/bin/activate      # Windows: .venv\Scripts\activate
       pip install -r requirements.txt

3. Run:

       python agent.py YOUR_API_KEY

A key typed on the command line is saved in your shell history.
To avoid that, run `python agent.py` and paste it at the hidden prompt.

## Notes

- File contents and command output are sent to Groq. Keep secrets out of the folder.
- Shell commands are not limited to the folder. Read each one before approving.
- Free limits are low. If you get a rate limit error, wait a minute or type `reset`.
- Another model: set the AGENT_MODEL environment variable.
