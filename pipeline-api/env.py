"""Read API keys from the shell or from the git-ignored .env at the repo root (the shell wins)."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT_ENV = Path(__file__).resolve().parent.parent / ".env"


def require_env(name: str) -> str:
    """Return the variable's value, or exit with a hint on how to set it."""
    load_dotenv(ROOT_ENV)
    value = os.environ.get(name)
    if not value:
        sys.exit(f"Error: {name} is not set. Copy .env.example to .env at the repo root and fill it in, "
                 f"or export it in your shell. See docs/getting-started.md.")
    return value
