# agent-ia

A small AI agent for the terminal, written in Python without an agent framework. It runs on Groq's free tier.

## Features

- Lists, reads, searches, writes and edits files in the project folder
- Runs shell commands
- Asks for confirmation before writing, editing or running anything
- Retries when rate limited
- Trims old conversation turns to save tokens

## Setup

Requires Python 3.9+ and a free API key from https://console.groq.com/keys

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python agent.py YOUR_API_KEY
```

Windows (PowerShell):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python agent.py YOUR_API_KEY
```

A key typed on the command line can be saved in your shell history. To avoid that, run `python agent.py` and paste it at the hidden prompt, or set `GROQ_API_KEY`.

Type `reset` to clear memory and `quit` to exit. Set `AGENT_MODEL` to use another model.

## Project structure

```
agent-ia/
├── .github
    ├── workflows
        ├── tests.yml
├── src
    ├── agent.py           # agent loop, retries, history trimming, chat
    ├── tools.py           # tools and their descriptions
├── tests
    ├── test_agent.py
    ├── test_tools.py
    ├── test_retry.py
├── requirements.txt
├── pytest.ini
├── README.md
└── .gitignore
```

## Tools

| Tool | What it does | Asks first |
|---|---|---|
| `list_files` | Lists a folder | No |
| `read_file` | Reads the start of a text file | No |
| `search_files` | Finds exact text across files | No |
| `write_file` | Creates or overwrites a file | Yes |
| `edit_file` | Replaces text that appears exactly once | Yes |
| `run_shell` | Runs a shell command | Yes |

## Design decisions

- **Confirmation:** the model only requests actions. The code and the user decide whether they run.
- **Folder restriction:** file tools refuse paths outside the folder the agent starts in.
- **Short outputs:** tool results are capped to fit free-tier token limits.
- **Trimming by turns:** tool calls are never separated from their results.

## Limitations

- Shell commands are not restricted to the project folder. Read each one before approving.
- File contents and command output are sent to Groq. Keep secrets out of the folder.
- Long files are cut off.
- One very large turn can still exceed the token limit.
- Memory is lost when you quit.