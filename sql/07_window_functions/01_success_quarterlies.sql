SELECT

    initiative_id,

    overall_success_score,

    NTILE(4) OVER(
        ORDER BY overall_success_score
    ) AS success_quartile

FROM fact_initiative_outcome;