SELECT

    d.department_name,

    COUNT(*) AS initiatives,

    SUM(
        CASE
            WHEN o.final_status = 'Failed'
            THEN 1
            ELSE 0
        END
    ) AS failures,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN o.final_status = 'Failed'
                THEN 1
                ELSE 0
            END
        ) /
        COUNT(*),
        2
    ) AS failure_rate_pct

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

JOIN dim_department d
ON i.department_id = d.department_id

GROUP BY
    d.department_name

ORDER BY
    failure_rate_pct DESC;