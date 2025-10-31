select
    comic_num,
    title,
    safe_title,
    date(year || '-' || month || '-' || day) as publish_date,
    img_url,
    alt_text
from {{ ref('stg_xkcd_raw') }}
