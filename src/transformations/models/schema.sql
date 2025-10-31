CREATE TABLE IF NOT EXISTS dim_comic (
    comic_key      SERIAL PRIMARY KEY,
    comic_num      INT UNIQUE,
    title          TEXT,
    safe_title     TEXT,
    publish_date   DATE,N
    img_url        TEXT,
    alt_text       TEXT
);

CREATE TABLE IF NOT EXISTS fact_comic_stats (
    fact_id        SERIAL PRIMARY KEY,
    comic_key      INT REFERENCES dim_comic(comic_key),
    cost_eur       FLOAT,
    views          FLOAT,
    review_score   FLOAT,
    load_uuid      TEXT,
    created_at     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
