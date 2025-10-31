from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from src.utils.config import settings
from src.utils.logger import get_logger
from pathlib import Path

log = get_logger(__name__)
BASE_DIR = Path("/Users/abdullahbinmasood/Documents/appl/aworx/dev/JET/xkcd_pipeline")
DB_PATH = BASE_DIR / "local.db"

def get_engine():
    log.info(f"Getting DB engine from: {DB_PATH}")
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)

def execute_query(query: str, params=None):
    engine = get_engine()
    try:
        with engine.begin() as conn:
            conn.execute(text(query), params or {})
            log.info("Executed: %s", query)
    except SQLAlchemyError as e:
        log.error(f"DB error: {e}")
        raise
