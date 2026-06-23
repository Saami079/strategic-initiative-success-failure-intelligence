CREATE TABLE dim_time (
    month_id INTEGER PRIMARY KEY,
    month_number INTEGER,
    month_name VARCHAR(20),
    quarter INTEGER,
    year INTEGER,
    fiscal_year VARCHAR(10)
);

CREATE TABLE dim_department (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100),
    delivery_capability_score INTEGER
);

CREATE TABLE dim_priority (
    priority_id INTEGER PRIMARY KEY,
    priority_name VARCHAR(20)
);

CREATE TABLE dim_complexity (
    complexity_id INTEGER PRIMARY KEY,
    complexity_name VARCHAR(20)
);

CREATE TABLE dim_behavior_profile (
    behavior_profile_id INTEGER PRIMARY KEY,
    profile_name VARCHAR(100)
);

CREATE TABLE dim_risk_type (
    risk_type_id INTEGER PRIMARY KEY,
    risk_type_name VARCHAR(100)
);

CREATE TABLE dim_initiative_type (
    initiative_type_id INTEGER PRIMARY KEY,
    initiative_type_name VARCHAR(100),
    default_complexity_id INTEGER
);

CREATE TABLE dim_sponsor (
    sponsor_id INTEGER PRIMARY KEY,
    sponsor_name VARCHAR(100),
    executive_level VARCHAR(50)
);

CREATE TABLE dim_initiative (

    initiative_id INTEGER PRIMARY KEY,

    initiative_name VARCHAR(255),

    initiative_type_id INTEGER,

    department_id INTEGER,

    sponsor_id INTEGER,

    priority_id INTEGER,

    complexity_id INTEGER,

    behavior_profile_id INTEGER,

    expected_risk_profile VARCHAR(50),

    expected_benefit_score NUMERIC(10,2),

    planned_budget NUMERIC(18,2),

    planned_duration_months INTEGER,

    planned_start_date DATE,

    planned_end_date DATE
);