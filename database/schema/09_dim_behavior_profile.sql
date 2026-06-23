DROP TABLE IF EXISTS dim_behavior_profile CASCADE;

CREATE TABLE dim_behavior_profile (
    behavior_profile_id INTEGER PRIMARY KEY,
    profile_name VARCHAR(100)
);