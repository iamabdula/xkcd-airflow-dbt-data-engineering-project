```markdown
# XKCD Airflow + dbt Data Engineering Project

##  Overview
This project builds a data pipeline that fetches the latest **XKCD comics: https://xkcd.com/json.html**, stores them in a database, and transforms the data using **dbt**. It’s orchestrated with **Apache Airflow**, demonstrating an end-to-end modern data engineering workflow.

##  Tech Stack
- **Python 3.10+**
- **Apache Airflow** (workflow orchestration)
- **dbt Core** (data transformation)
- **PostgreSQL** (data warehouse)
- **Docker & Docker Compose**
- **HTTPX** (API requests)
- **Pandas** (data manipulation)
- **SQLAlchemy** (ORM)

## ⚙️ Workflow
1. **Extract** – Fetch latest XKCD comic metadata via the XKCD public API.  
2. **Load** – Store results into PostgreSQL using Airflow tasks.  
3. **Transform** – Run dbt models to clean and aggregate data.  
4. **Visualize** – Expose transformed tables for BI or dashboard tools.

## 🏗️ Project Structure
```

xkcd_airflow_dbt_data_engineering_project/
│
├── dags/                      # Airflow DAGs
│   └── xkcd_pipeline.py
├── dbt/                       # dbt project
│   ├── models/
│   ├── seeds/
│   └── dbt_project.yml
├── src/                       # Python ETL scripts
│   ├── ingestion/
│   ├── utils/
│   └── loader.py
├── docker-compose.yml          # Airflow + Postgres setup
├── requirements.txt
└── README.md

````

##  How to Run
```bash
# 1. Clone the repo
git clone git@github.com:iamabdula/xkcd-airflow-dbt-data-engineering-project.git
cd xkcd-airflow-dbt-data-engineering-project

# 2. Start services
docker-compose up -d

# 3. Access Airflow UI
open http://localhost:8080
# user: airflow / pass: airflow

# 4. Trigger the DAG
Run `xkcd_pipeline` to fetch, load, and transform data.
````

## 🧩 dbt Transformation

Run dbt models manually:

```bash
cd dbt
dbt run
dbt test
```

## 🧠 Future Enhancements

* Add S3 data lake sink
* Add Airbyte/Fivetran source connectors
* Integrate Superset/Metabase dashboards

## 🧑‍💻 Author

**Abdullah Bin Masood**
abmasood321@gmail.com

---

