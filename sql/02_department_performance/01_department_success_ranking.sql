SELECT

    d.department_name,

    COUNT(*) AS initiative_count,

    ROUND(
        AVG(
            o.overall_success_score
        ),
        2
    ) AS avg_success_score,

    RANK() OVER(
        ORDER BY
        AVG(
            o.overall_success_score
        ) DESC
    ) AS department_rank

FROM fact_initiative_outcome o

JOIN dim_initiative i
    ON o.initiative_id =
       i.initiative_id

JOIN dim_department d
    ON i.department_id =
       d.department_id

GROUP BY
    d.department_name;