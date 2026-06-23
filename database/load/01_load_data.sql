TRUNCATE TABLE
    fact_initiative_monthly_snapshot,
    fact_risk_events,
    fact_milestones,
    fact_initiative_outcome,
    dim_initiative,
    dim_behavior_profile,
    dim_complexity,
    dim_department,
    dim_initiative_type,
    dim_priority,
    dim_risk_type,
    dim_sponsor,
    dim_time
RESTART IDENTITY CASCADE;

-- =========================
-- DIMENSIONS
-- =========================

COPY dim_time
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_time.csv'
DELIMITER ','
CSV HEADER;

COPY dim_department
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_department.csv'
DELIMITER ','
CSV HEADER;

COPY dim_initiative_type
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_initiative_type.csv'
DELIMITER ','
CSV HEADER;

COPY dim_sponsor
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_sponsor.csv'
DELIMITER ','
CSV HEADER;

COPY dim_risk_type
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_risk_type.csv'
DELIMITER ','
CSV HEADER;

COPY dim_priority
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_priority.csv'
DELIMITER ','
CSV HEADER;

COPY dim_complexity
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_complexity.csv'
DELIMITER ','
CSV HEADER;

COPY dim_behavior_profile
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_behavior_profile.csv'
DELIMITER ','
CSV HEADER;

COPY dim_initiative
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/dim_initiative.csv'
DELIMITER ','
CSV HEADER;

-- =========================
-- FACT TABLES
-- =========================

COPY fact_initiative_monthly_snapshot
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/fact_initiative_monthly_snapshot.csv'
DELIMITER ','
CSV HEADER;

COPY fact_risk_events
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/fact_risk_events.csv'
DELIMITER ','
CSV HEADER;

COPY fact_milestones
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/fact_milestones.csv'
DELIMITER ','
CSV HEADER;

COPY fact_initiative_outcome
FROM 'D:/Data Analysis/Project - Strategic Initiative Success & Failure Intelligence/data/generated/fact_initiative_outcome.csv'
DELIMITER ','
CSV HEADER;