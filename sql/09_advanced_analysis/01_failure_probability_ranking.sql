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

    initiative_id,

    health_score,

    risk_pressure_score,

    execution_drift_score,

    ROUND(
        (
            risk_pressure_score * 0.4 +
            execution_drift_score * 0.3 +
            (100 - health_score) * 0.3
        ),
        2
    ) AS failure_probability_score

FROM latest_snapshot

ORDER BY
    failure_probability_score DESC;