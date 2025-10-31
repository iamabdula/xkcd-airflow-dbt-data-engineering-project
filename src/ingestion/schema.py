from sqlalchemy import MetaData, Table, Column, Integer, String, Date, Text, UniqueConstraint

metadata = MetaData()

xkcd_raw = Table(
    "xkcd_raw",
    metadata,
    Column("comic_num", Integer, primary_key=True),
    Column("title", String),
    Column("safe_title", String),
    Column("year", Integer),
    Column("month", Integer),
    Column("day", Integer),
    Column("img_url", String),
    Column("alt_text", Text),
    Column("transcript", Text),
    Column("created_at", Date),
    UniqueConstraint("comic_num", name="uq_comic_num")  # ensures idempotency
)
