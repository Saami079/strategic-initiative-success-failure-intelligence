CREATE OR REPLACE VIEW vw_department_performance AS

SELECT

    d.department_name,

    COUNT(*) AS initiative_count,

    ROUND(
        AVG(
            o.overall_success_score
        ),
        2
    ) AS avg_success_score

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

JOIN dim_department d
ON i.department_id = d.department_id

GROUP BY
    d.department_name;