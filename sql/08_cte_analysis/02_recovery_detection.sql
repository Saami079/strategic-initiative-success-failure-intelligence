WITH initiative_trend AS (

    SELECT

        initiative_id,

        month_sequence,

        health_score,

        LAG(health_score)
        OVER(
            PARTITION BY initiative_id
            ORDER BY month_sequence
        ) AS previous_health

    FROM fact_initiative_monthly_snapshot
)

SELECT *

FROM initiative_trend

WHERE
    health_score > previous_health;