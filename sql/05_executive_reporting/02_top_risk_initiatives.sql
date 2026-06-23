WITH latest_snapshot AS (

    SELECT *

    FROM (

        SELECT

            initiative_id,

            risk_pressure_score,

            health_score,

            ROW_NUMBER() OVER(

                PARTITION BY initiative_id

                ORDER BY month_sequence DESC

            ) AS rn

        FROM fact_initiative_monthly_snapshot

    ) x

    WHERE rn = 1
)

SELECT

    i.initiative_name,

    l.risk_pressure_score,

    l.health_score

FROM latest_snapshot l

JOIN dim_initiative i
ON l.initiative_id = i.initiative_id

ORDER BY
    risk_pressure_score DESC,
    health_score ASC

LIMIT 15;