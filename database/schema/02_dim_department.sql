DROP TABLE IF EXISTS dim_department CASCADE;

CREATE TABLE dim_department (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100),
    delivery_capability_score INTEGER
);