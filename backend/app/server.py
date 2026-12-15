"""uv run uvicorn app.server:app"""

from app import env  # reads khata-saathi/.env once at startup, real environment wins
from app.main import create_app

env.load_env()
app = create_app()
