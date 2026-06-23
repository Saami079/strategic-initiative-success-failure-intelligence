CREATE OR REPLACE VIEW vw_failure_summary AS

SELECT

    bp.profile_name,

    COUNT(*) AS failed_count

FROM fact_initiative_outcome o

JOIN dim_initiative i
ON o.initiative_id = i.initiative_id

JOIN dim_behavior_profile bp
ON i.behavior_profile_id =
   bp.behavior_profile_id

WHERE o.final_status = 'Failed'

GROUP BY
    bp.profile_name;