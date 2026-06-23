DROP TABLE IF EXISTS dim_priority CASCADE;

CREATE TABLE dim_priority (
    priority_id INTEGER PRIMARY KEY,
    priority_name VARCHAR(50)
);