select
    id,
    comic_num,
    title,
    safe_title,
    cast(year as integer) as year,
    cast(month as integer) as month,
    cast(day as integer) as day,
    img_url,
    alt_text,
    transcript,
    created_at
from xkcd_raw
