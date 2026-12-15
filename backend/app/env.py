"""KEY=value lines from khata-saathi/.env, for the server and for the scripts.

Anything already set in the real environment wins. An empty value is not a value, and a line
starting with # is a comment, so a template .env is safe to ship and safe to leave half-filled.
"""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_env(path: Path | None = None) -> None:
    """Read the file once. Missing file is not an error: the app must run without a key."""
    path = path or ROOT / ".env"
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            key, eq, value = line.strip().partition("=")
            if eq and value and not key.startswith("#"):
                os.environ.setdefault(key.strip(), value.strip().strip("'\""))


# Deliberately not called here: importing the module must never read the real .env (tests import
# it, and a key re-injected mid-test turns mocked readers into live calls). Callers invoke it.
