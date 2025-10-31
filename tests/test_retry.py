import random

from src.utils.logger import get_logger
from src.utils.retry import with_retry

log = get_logger(__name__)

@with_retry(attempts=3, base=1)
def unstable():
    if random.random() < 0.8:
        raise ValueError("Temporary fail")
    return "Success"

try:
    log.info(unstable())
except Exception as e:
    log.error(f"Final failure after retries: {e}")
