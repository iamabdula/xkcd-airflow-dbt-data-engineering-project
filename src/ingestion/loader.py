from datetime import date
from sqlalchemy import insert
from sqlalchemy.exc import IntegrityError
from src.utils.db import get_engine
from src.ingestion.schema import metadata, xkcd_raw
from src.utils.logger import get_logger

log = get_logger(__name__)

def init_db():
    engine = get_engine()
    metadata.create_all(engine)
    log.info("Raw table created or verified.")
    return engine

def load_comic(data: dict):
    engine = get_engine()
    try:
        created_dt = date(int(data["year"]), int(data["month"]), int(data["day"]))
        log.info(f"Using engine URL: {engine.url}")

    except ValueError:
        created_dt = None

    row = {
        "comic_num": data["num"],
        "title": data["title"],
        "safe_title": data["safe_title"],
        "year": int(data["year"]),
        "month": int(data["month"]),
        "day": int(data["day"]),
        "img_url": data["img"],
        "alt_text": data["alt"],
        "transcript": data.get("transcript"),
        "created_at": created_dt,
    }

    with engine.begin() as conn:
        try:
            conn.execute(insert(xkcd_raw).values(row))
            log.info(f"Inserted comic {data['num']}")
        except IntegrityError:
            log.warning(f"Comic {data['num']} already exists, skipped.")
