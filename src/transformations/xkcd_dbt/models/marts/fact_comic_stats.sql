with source as (
    select
        comic_num,
        random() * 10000 as views,
        length(title) * 5.0 as cost_eur,
        1.0 + (random() * 9.0) as review_score
    from {{ ref('stg_xkcd_raw') }}
)
select
    s.comic_num,
    d.comic_num as comic_key,
    s.cost_eur,
    s.views,
    s.review_score,
    current_timestamp as created_at
from source s
join {{ ref('dim_comic') }} d
  on s.comic_num = d.comic_num
