
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlmodel import SQLModel, Session, create_engine


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables BEFORE creating the database engine.
ENV_FILE = BASE_DIR / ".env"
load_dotenv(ENV_FILE, override=False)


# Read PostgreSQL connection URL.
DATABASE_URL = os.getenv("DATABASE_URL")

if DATABASE_URL:
    # Use psycopg 3 driver.
    if DATABASE_URL.startswith("postgresql://"):
        DATABASE_URL = DATABASE_URL.replace(
            "postgresql://",
            "postgresql+psycopg://",
            1,
        )

    engine = create_engine(
        DATABASE_URL,
        echo=False,
        pool_pre_ping=True,
    )

    print("Database configured: PostgreSQL")

else:
    # SQLite fallback for local development.
    DATABASE_DIR = BASE_DIR / ".rag_cache"
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    SQLITE_URL = f"sqlite:///{DATABASE_DIR / 'rag.db'}"

    engine = create_engine(
        SQLITE_URL,
        connect_args={"check_same_thread": False},
        echo=False,
    )

    print("Database configured: SQLite")


def create_db_and_tables():
    """Create all registered database tables."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Provide a database session to FastAPI endpoints."""
    with Session(engine) as session:
        yield session
