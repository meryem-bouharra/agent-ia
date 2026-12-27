"""The actions the agent can take, and their descriptions for the model."""
import subprocess
from pathlib import Path

ROOT = Path.cwd().resolve()
LIMIT = 6000  # characters; keeps requests within free-tier token limits


def safe_path(path):
    p = (ROOT / path).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError("Path is outside the project folder")
    return p


def confirm(question):
    return input(f"{question} [y/N] ").strip().lower() == "y"


def list_files(path="."):
    names = [p.name + ("/" if p.is_dir() else "") for p in safe_path(path).iterdir()]
    return "\n".join(sorted(names))[:LIMIT] or "(empty)"


def read_file(path):
    return safe_path(path).read_text(encoding="utf-8")[:LIMIT]


def write_file(path, content):
    target = safe_path(path)
    print(f"--- new content of {path} ---\n{content}\n---")
    if not confirm(f"Write {path}?"):
        return "The user declined."
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return "File written."


def run_shell(command):
    if not confirm(f"Run `{command}`?"):
        return "The user declined."
    r = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=60)
    return f"exit {r.returncode}\n{r.stdout}{r.stderr}"[-LIMIT:]


def schema(name, description, required=(), optional=()):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {k: {"type": "string"} for k in (*required, *optional)},
                "required": list(required),
            },
        },
    }


FUNCTIONS = {f.__name__: f for f in (list_files, read_file, write_file, run_shell)}

TOOLS = [
    schema("list_files", "List files in a folder.", optional=["path"]),
    schema("read_file", "Read a text file.", required=["path"]),
    schema("write_file", "Create or overwrite a text file.", required=["path", "content"]),
    schema("run_shell", "Run a shell command.", required=["command"]),
]
