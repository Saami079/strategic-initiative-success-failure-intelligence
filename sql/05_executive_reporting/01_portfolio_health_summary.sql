SELECT

    bp.profile_name,

    COUNT(*) AS failed_initiatives,

    ROUND(
        AVG(
            s.execution_drift_score
        ),
        2
    ) AS avg_drift_score,

    ROUND(
        AVG(
            s.risk_pressure_score
        ),
        2
    ) AS avg_risk_pressure,

    ROUND(
        AVG(
            s.actual_budget_spend
        ),
        2
    ) AS avg_budget_spend

FROM fact_initiative_outcome o

JOIN dim_initiative i
    ON o.initiative_id = i.initiative_id

JOIN dim_behavior_profile bp
    ON i.behavior_profile_id =
       bp.behavior_profile_id

JOIN fact_initiative_monthly_snapshot s
    ON o.initiative_id =
       s.initiative_id

WHERE o.final_status = 'Failed'

GROUP BY
    bp.profile_name

ORDER BY
    failed_initiatives DESC;