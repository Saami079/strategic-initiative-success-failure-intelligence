DROP TABLE IF EXISTS dim_initiative_type CASCADE;

CREATE TABLE dim_initiative_type (
    initiative_type_id INTEGER PRIMARY KEY,
    initiative_type_name VARCHAR(100),
    default_complexity_id INTEGER
);