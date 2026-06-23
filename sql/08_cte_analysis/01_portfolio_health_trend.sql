WITH monthly_health AS (

    SELECT

        month_sequence,

        ROUND(
            AVG(health_score),
            2
        ) AS avg_health

    FROM fact_initiative_monthly_snapshot

    GROUP BY
        month_sequence
)

SELECT *

FROM monthly_health

ORDER BY
    month_sequence;