import os

from waitress import serve
from app import app

serve(
    app,
    host=os.environ.get("APP_HOST", "127.0.0.1"),
    port=int(os.environ.get("APP_PORT", "5001")),
)
