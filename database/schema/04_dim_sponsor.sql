DROP TABLE IF EXISTS dim_sponsor CASCADE;

CREATE TABLE dim_sponsor (
    sponsor_id INTEGER PRIMARY KEY,
    sponsor_name VARCHAR(100),
    executive_level VARCHAR(50)
);