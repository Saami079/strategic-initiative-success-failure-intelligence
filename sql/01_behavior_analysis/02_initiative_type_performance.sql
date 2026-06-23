SELECT

    it.initiative_type_name,

    COUNT(*) AS initiatives,

    ROUND(
        AVG(
            o.overall_success_score
        ),
        2
    ) AS avg_success_score

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

JOIN dim_initiative_type it
ON i.initiative_type_id =
   it.initiative_type_id

GROUP BY
    it.initiative_type_name

ORDER BY
    avg_success_score DESC;