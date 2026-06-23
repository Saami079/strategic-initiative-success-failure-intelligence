DROP TABLE IF EXISTS dim_initiative CASCADE;

CREATE TABLE dim_initiative (
    initiative_id INTEGER PRIMARY KEY,
    initiative_name VARCHAR(200),

    initiative_type_id INTEGER,
    department_id INTEGER,
    sponsor_id INTEGER,
    priority_id INTEGER,
    complexity_id INTEGER,
    behavior_profile_id INTEGER,

    expected_risk_profile VARCHAR(100),
    expected_benefit_score NUMERIC,
    planned_budget NUMERIC,
    planned_duration_months INTEGER,

    planned_start_date DATE,
    planned_end_date DATE,

    FOREIGN KEY (initiative_type_id)
        REFERENCES dim_initiative_type(initiative_type_id),

    FOREIGN KEY (department_id)
        REFERENCES dim_department(department_id),

    FOREIGN KEY (sponsor_id)
        REFERENCES dim_sponsor(sponsor_id),

    FOREIGN KEY (priority_id)
        REFERENCES dim_priority(priority_id),

    FOREIGN KEY (complexity_id)
        REFERENCES dim_complexity(complexity_id),

    FOREIGN KEY (behavior_profile_id)
        REFERENCES dim_behavior_profile(behavior_profile_id)
);