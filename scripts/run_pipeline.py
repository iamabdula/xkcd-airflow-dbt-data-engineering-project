# testing script for working dag-like flow
import subprocess
from datetime import datetime
from src.ingestion.fetcher import fetch_comics_from, get_latest_local_comic
from src.ingestion.loader import init_db, load_comic
from src.utils.logger import get_logger

log = get_logger(__name__)

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {cmd}")

def run_pipeline():
    log.info("=== Starting XKCD pipeline ===")
    init_db()

    try:
        last_num = get_latest_local_comic()
        data = fetch_comics_from(last_num)
        load_comic(data)
        log.info(f"Ingested comic {data['num']}")
    except Exception as e:
        log.error(f"Ingestion failed: {e}")
        return

    try:
        log.info("Running dbt transformations")
        DBT_PATH = "/Users/abdullahbinmasood/Documents/appl/aworx/dev/JET/xkcd_pipeline/src/transformations/xkcd_dbt"

        run_cmd(f"cd {DBT_PATH} && dbt run")
        run_cmd(f"cd {DBT_PATH} && dbt test")
        log.info("dbt run & tests completed successfully.")
    except Exception as e:
        log.error(f"dbt execution failed: {e}")
        return

    log.info(f"Pipeline completed at {datetime.utcnow().isoformat()}")

if __name__ == "__main__":
    run_pipeline()
