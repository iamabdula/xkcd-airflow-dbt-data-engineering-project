from src.utils.config import settings
from src.utils.db import get_engine
from src.utils.logger import get_logger

log = get_logger(__name__)
log.info(f"DB_URL={settings.db_url}")
engine = get_engine()
log.info("DB engine created successfully")
