import os

from dotenv import load_dotenv

load_dotenv()


def require_env(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Environment variable '{name}' is required.")
    return v


# Vertex AI を利用するための環境変数（ユーザー指定）
GOOGLE_CLOUD_PROJECT = require_env("GOOGLE_CLOUD_PROJECT")
GOOGLE_CLOUD_LOCATION = require_env("GOOGLE_CLOUD_LOCATION")

# API key（Vertex AI backend でも利用可能）
GOOGLE_API_KEY = require_env("GOOGLE_API_KEY")

# 明示的に Vertex backend を使う場合（推奨）
GOOGLE_GENAI_USE_VERTEXAI = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "true").lower() == "true"

# Embedding model（必要に応じて差し替え）
# GitHub discussion の例では "gemini-embedding-001" を使用。:contentReference[oaicite:8]{index=8}
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "gemini-embedding-001")
