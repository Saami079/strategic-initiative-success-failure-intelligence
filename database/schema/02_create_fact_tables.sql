CREATE TABLE fact_initiative_monthly_snapshot (
    snapshot_id INTEGER PRIMARY KEY,
    initiative_id INTEGER,
    month_sequence INTEGER,
    planned_completion_pct NUMERIC,
    actual_completion_pct NUMERIC,
    schedule_variance_pct NUMERIC,
    planned_budget_spend NUMERIC,
    actual_budget_spend NUMERIC,
    active_risk_count INTEGER,
    critical_risk_count INTEGER,
    risk_pressure_score NUMERIC,
    execution_drift_score NUMERIC,
    benefit_realization_pct NUMERIC,
    health_score NUMERIC,
    warning_level VARCHAR(50),
    initiative_status VARCHAR(50),

    FOREIGN KEY (initiative_id) REFERENCES dim_initiative(initiative_id),
    FOREIGN KEY (month_sequence) REFERENCES dim_time(month_id)
);

CREATE TABLE fact_risk_events (
    risk_event_id INTEGER PRIMARY KEY,
    initiative_id INTEGER,
    month_sequence INTEGER,
    risk_type_id INTEGER,
    severity INTEGER,
    probability NUMERIC,
    impact_score NUMERIC,
    mitigation_status VARCHAR(100),

    FOREIGN KEY (initiative_id) REFERENCES dim_initiative(initiative_id),
    FOREIGN KEY (month_sequence) REFERENCES dim_time(month_id),
    FOREIGN KEY (risk_type_id) REFERENCES dim_risk_type(risk_type_id)
);

CREATE TABLE fact_milestones (
    milestone_id INTEGER PRIMARY KEY,
    initiative_id INTEGER,
    milestone_sequence INTEGER,
    milestone_name VARCHAR(200),
    planned_month INTEGER,
    delay_days INTEGER,
    milestone_status VARCHAR(50),

    FOREIGN KEY (initiative_id) REFERENCES dim_initiative(initiative_id)
);

CREATE TABLE fact_initiative_outcome (
    initiative_id INTEGER PRIMARY KEY,
    final_status VARCHAR(50),
    overall_success_score NUMERIC,
    total_actual_spend NUMERIC,
    budget_utilization_pct NUMERIC,
    benefit_realization_pct NUMERIC,

    FOREIGN KEY (initiative_id) REFERENCES dim_initiative(initiative_id)
);