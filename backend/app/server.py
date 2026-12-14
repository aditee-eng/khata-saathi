"""uv run uvicorn app.server:app"""

from app import env  # noqa: F401  (reads khata-saathi/.env once, real environment wins)
from app.main import create_app

app = create_app()
