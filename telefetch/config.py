from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def project_path(value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else PROJECT_ROOT / path


@dataclass(frozen=True)
class Settings:
    api_id: int
    api_hash: str
    session_string: str
    download_concurrency: int = 2
    upload_concurrency: int = 1
    stats_ttl_seconds: int = 30
    temp_dir: Path = Path("temp")
    database_path: Path = Path("data/jobs.json")
    log_level: str = "INFO"

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        missing = [key for key in ("API_ID", "API_HASH", "SESSION_STRING") if not os.getenv(key)]
        if missing:
            raise SystemExit(f"Missing required configuration: {', '.join(missing)}")
        try:
            api_id = int(os.environ["API_ID"])
        except ValueError as exc:
            raise SystemExit("API_ID must be an integer") from exc
        return cls(
            api_id=api_id,
            api_hash=os.environ["API_HASH"],
            session_string=os.environ["SESSION_STRING"],
            download_concurrency=max(1, int(os.getenv("DOWNLOAD_CONCURRENCY", "2"))),
            upload_concurrency=max(1, int(os.getenv("UPLOAD_CONCURRENCY", "1"))),
            stats_ttl_seconds=max(5, int(os.getenv("STATS_TTL_SECONDS", "30"))),
            temp_dir=project_path(os.getenv("TEMP_DIR", "temp")),
            database_path=project_path(os.getenv("DATABASE_PATH", "data/jobs.json")),
            log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        )
