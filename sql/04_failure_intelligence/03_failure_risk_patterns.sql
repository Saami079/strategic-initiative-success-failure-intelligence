SELECT

    rt.risk_type_name,

    COUNT(*) AS occurrences,

    ROUND(
        AVG(re.impact_score),
        2
    ) AS avg_impact

FROM fact_risk_events re

JOIN fact_initiative_outcome o
ON re.initiative_id = o.initiative_id

JOIN dim_risk_type rt
ON re.risk_type_id = rt.risk_type_id

WHERE o.final_status = 'Failed'

GROUP BY
    rt.risk_type_name

ORDER BY
    occurrences DESC,
    avg_impact DESC;