WITH monthly_risk AS (

    SELECT

        initiative_id,

        month_sequence,

        risk_pressure_score,

        LAG(
            risk_pressure_score
        ) OVER(

            PARTITION BY
            initiative_id

            ORDER BY
            month_sequence

        ) AS previous_risk

    FROM
        fact_initiative_monthly_snapshot
)

SELECT *

FROM monthly_risk

WHERE
    risk_pressure_score >
    previous_risk;