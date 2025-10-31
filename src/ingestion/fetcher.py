import certifi, requests, time, sqlite3
import httpx, os, sys

from src.utils.logger import get_logger
log = get_logger(__name__)

def get_latest_local_comic(db_path="local.db"):
    """Return the max comic number already stored, 0 if none."""
    try:
        log.info("Connecting to DB")
        conn = sqlite3.connect(db_path)
        log.info("Connected to SQLite")
        cur = conn.cursor()
        log.info("Connected to SQLite")
        cur.execute("SELECT MAX(comic_num) FROM xkcd_raw;")
        log.info("Connected to SQLite")
        result = cur.fetchone()[0]
        log.info("Connected to SQLite")
        conn.close()
        log.info("Connected to SQLite")
        return result or 0
    except Exception:
        return 0


def get_latest_remote_num():
    cert_path = certifi.where()
    os.environ.setdefault("SSL_CERT_FILE", cert_path)
    os.environ.setdefault("REQUESTS_CA_BUNDLE", cert_path)
    os.environ['no_proxy']='*'

    log.info(f"REQUESTS_CA_BUNDLE={os.environ.get('REQUESTS_CA_BUNDLE')}")
    log.info(f"SSL_CERT_FILE={os.environ.get('SSL_CERT_FILE')}")
    sys.stdout.flush()

    try:
        with httpx.Client(timeout=5.0, verify=cert_path, follow_redirects=True) as client:
            response = client.get("https://xkcd.com/info.0.json")
            response.raise_for_status()
            data = response.json()
            return data.get("num")
    except Exception as e:
        log.error(f"Failed to fetch latest XKCD comic: {e}")
        raise


def fetch_comics_from(last_num, delay=0.2):
    import traceback

    """Fetch missing comics starting after last_num (or from 1 if DB has gaps)."""
    log.info("Fetching missing comics")
    latest_num = get_latest_remote_num()
    log.info("Fetched latest comic: %s", latest_num)
    # latest_num = min(latest_num, 20) # for first 20 records

    start_num = 1 if last_num <= 1 else last_num + 1
    log.info("Fetched latest comic: %s", latest_num)
    if last_num >= latest_num:
        log.info(f"Up-to-date: DB has {last_num}, latest {latest_num}.")
        return []

    log.info(f"Fetching comics {start_num} → {latest_num}")
    comics = []
    for num in range(start_num, latest_num + 1):
        try:
            res = requests.get(f"https://xkcd.com/{num}/info.0.json", timeout=10)
            log.info(f"Comic {num} status {res.status_code}")
            if res.status_code == 200:
                comics.append(res.json())
        except Exception as e:
            log.error(f"Error fetching comic {num}: {e}\n{traceback.format_exc()}")
        # time.sleep(delay)
    log.info(f"Fetched {len(comics)} comics.")
    return comics
