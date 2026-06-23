CREATE TABLE dim_time (
    month_id INTEGER PRIMARY KEY,
    month_number INTEGER,
    month_name VARCHAR(20),
    quarter INTEGER,
    year INTEGER,
    fiscal_year VARCHAR(20)
);