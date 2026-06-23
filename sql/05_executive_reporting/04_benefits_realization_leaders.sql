WITH latest_snapshot AS (

    SELECT *

    FROM (

        SELECT

            initiative_id,

            health_score,

            risk_pressure_score,

            execution_drift_score,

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

    health_score,

    risk_pressure_score,

    execution_drift_score

FROM latest_snapshot l

JOIN dim_initiative i
ON l.initiative_id = i.initiative_id

WHERE

    health_score < 50

    AND

    risk_pressure_score > 60

ORDER BY

    health_score ASC;