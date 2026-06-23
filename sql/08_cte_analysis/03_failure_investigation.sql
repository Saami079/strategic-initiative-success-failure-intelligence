WITH failed_initiatives AS (

    SELECT

        initiative_id

    FROM fact_initiative_outcome

    WHERE final_status = 'Failed'
),

failure_metrics AS (

    SELECT

        s.initiative_id,

        AVG(
            s.risk_pressure_score
        ) AS avg_risk,

        AVG(
            s.execution_drift_score
        ) AS avg_drift,

        AVG(
            s.health_score
        ) AS avg_health

    FROM fact_initiative_monthly_snapshot s

    JOIN failed_initiatives f
        ON s.initiative_id = f.initiative_id

    GROUP BY
        s.initiative_id
)

SELECT *

FROM failure_metrics

ORDER BY
    avg_health ASC;