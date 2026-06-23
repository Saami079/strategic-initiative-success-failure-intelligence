SELECT

    i.initiative_name,

    o.final_status,

    ROUND(
        o.actual_total_spend,
        2
    ) AS spend,

    o.benefit_realization_pct

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

WHERE
    o.final_status IN (
        'Failed',
        'At Risk'
    )

ORDER BY
    spend DESC
LIMIT 20;