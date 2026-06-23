DROP TABLE IF EXISTS dim_risk_type CASCADE;

CREATE TABLE dim_risk_type (
    risk_type_id INTEGER PRIMARY KEY,
    risk_type_name VARCHAR(100)
);