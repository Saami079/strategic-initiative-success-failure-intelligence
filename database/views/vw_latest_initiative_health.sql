CREATE OR REPLACE VIEW vw_latest_initiative_health AS

WITH latest_snapshot AS (

    SELECT *

    FROM (

        SELECT

            *,

            ROW_NUMBER() OVER(
                PARTITION BY initiative_id
                ORDER BY month_sequence DESC
            ) AS rn

        FROM fact_initiative_monthly_snapshot

    ) x

    WHERE rn = 1
)

SELECT *

FROM latest_snapshot;