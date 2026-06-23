DROP TABLE IF EXISTS dim_complexity CASCADE;

CREATE TABLE dim_complexity (
    complexity_id INTEGER PRIMARY KEY,
    complexity_name VARCHAR(50)
);