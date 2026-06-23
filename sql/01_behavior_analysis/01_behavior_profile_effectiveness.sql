SELECT
    bp.profile_name,

    COUNT(*) AS total_initiatives,

    SUM(
        CASE
            WHEN o.final_status IN (
                'Highly Successful',
                'Successful'
            )
            THEN 1
            ELSE 0
        END
    ) AS successful_initiatives,

    SUM(
        CASE
            WHEN o.final_status = 'Failed'
            THEN 1
            ELSE 0
        END
    ) AS failed_initiatives,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN o.final_status = 'Failed'
                THEN 1
                ELSE 0
            END
        )
        /
        COUNT(*),
        2
    ) AS failure_rate_pct

FROM fact_initiative_outcome o

JOIN dim_initiative i
    ON o.initiative_id = i.initiative_id

JOIN dim_behavior_profile bp
    ON i.behavior_profile_id =
       bp.behavior_profile_id

GROUP BY
    bp.profile_name

ORDER BY
    failure_rate_pct DESC;