SELECT

    i.initiative_name,

    o.final_status,

    o.overall_success_score,

    o.benefit_realization_pct

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

ORDER BY
    overall_success_score DESC

LIMIT 10;