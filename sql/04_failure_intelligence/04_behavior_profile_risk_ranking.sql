SELECT

    o.final_status,

    ROUND(
        AVG(
            actual_total_spend
        ),
        2
    ) AS avg_spend,

    ROUND(
        AVG(
            overall_success_score
        ),
        2
    ) AS avg_success_score

FROM fact_initiative_outcome o

GROUP BY
    final_status

ORDER BY
    avg_spend DESC;