from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.utils import timezone

from src.ingestion.fetcher import get_latest_local_comic, fetch_comics_from
from src.utils.logger import get_logger
from src.utils.retry import with_retry

log = get_logger(__name__)

@with_retry(attempts=3, base=2)
def fetch_and_load():
    from src.ingestion.loader import init_db, load_comic
    import uuid

    init_db()
    last_num = get_latest_local_comic()
    new_comics = fetch_comics_from(last_num)
    for comic in new_comics:
        comic["load_uuid"] = str(uuid.uuid4())
        load_comic(comic)
    log.info(f"Inserted {len(new_comics)} new comics. Max comic now = {last_num + len(new_comics)}")



default_args = {
    "owner": "data_engineering",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="xkcd_pipeline_dag",
    description="End-to-end XKCD ELT pipeline",
    start_date=datetime(2025, 10, 30,  1, 30, tzinfo=timezone.utc),  # current time
    schedule_interval="0 */3 * * *",  # every 3 hours
    # schedule_interval="0 9 * * 1,3,5",
    # schedule_interval=None,  # manual run
    catchup=False,
    max_active_runs=1,
    concurrency=1,
    default_args={"retries": 1},
) as dag:

    ingest_task = PythonOperator(
        task_id="fetch_and_load_xkcd",
        python_callable=fetch_and_load,
    )

    dbt_run = BashOperator(
        task_id="dbt_run_models",
        bash_command="cd ~/Documents/appl/aworx/dev/JET/xkcd_pipeline/src/transformations/xkcd_dbt && dbt run",
    )

    dbt_test = BashOperator(
        task_id="dbt_test_models",
        bash_command="cd ~/Documents/appl/aworx/dev/JET/xkcd_pipeline/src/transformations/xkcd_dbt && dbt test",
    )

    ingest_task >> dbt_run >> dbt_test
