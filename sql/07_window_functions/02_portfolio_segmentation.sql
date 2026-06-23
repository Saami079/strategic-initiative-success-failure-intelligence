SELECT

    initiative_id,

    overall_success_score,

    CASE

        WHEN overall_success_score >= 85
            THEN 'Top Performer'

        WHEN overall_success_score >= 70
            THEN 'Strong Performer'

        WHEN overall_success_score >= 50
            THEN 'Moderate Performer'

        ELSE
            'High Concern'

    END AS portfolio_segment

FROM fact_initiative_outcome;