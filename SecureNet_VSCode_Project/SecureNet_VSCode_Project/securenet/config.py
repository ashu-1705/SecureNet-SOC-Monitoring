from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

def project_path(value):
    p = Path(value)
    return p if p.is_absolute() else ROOT / p

@dataclass(frozen=True)
class Settings:
    db_type: str = os.getenv("DB_TYPE", "sqlite").lower()
    sqlite_path: Path = project_path(os.getenv("SQLITE_PATH", "data/securenet.db"))
    mysql_host: str = os.getenv("MYSQL_HOST", "localhost")
    mysql_port: int = int(os.getenv("MYSQL_PORT", "3306"))
    mysql_user: str = os.getenv("MYSQL_USER", "root")
    mysql_password: str = os.getenv("MYSQL_PASSWORD", "")
    mysql_database: str = os.getenv("MYSQL_DATABASE", "securenet")
    threshold: int = max(1, int(os.getenv("FAILED_LOGIN_THRESHOLD", "5")))
    window_minutes: int = max(1, int(os.getenv("DETECTION_WINDOW_MINUTES", "10")))
    auth_log_path: Path = project_path(os.getenv("AUTH_LOG_PATH", "data/sample_auth.log"))

settings = Settings()
