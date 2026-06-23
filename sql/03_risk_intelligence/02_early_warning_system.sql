SELECT

    initiative_id,

    month_sequence,

    risk_pressure_score,

    health_score,

    warning_level,

    LAG(health_score)
    OVER(
        PARTITION BY initiative_id
        ORDER BY month_sequence
    ) AS previous_health

FROM fact_initiative_monthly_snapshot;