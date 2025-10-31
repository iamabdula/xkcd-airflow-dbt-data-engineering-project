from src.ingestion.fetcher import fetch_comic
from src.ingestion.loader import init_db, load_comic
from src.utils.logger import get_logger

log = get_logger(__name__)

if __name__ == "__main__":
    init_db()
    data = fetch_comic()   # latest comic
    load_comic(data)
    log.info("Ingestion complete.")
