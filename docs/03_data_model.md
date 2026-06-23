# Data Model

## Architecture

The solution uses a dimensional star schema optimized for analytical workloads.

---

## Fact Tables

### fact_initiative_monthly_snapshot

Stores monthly performance metrics for each initiative.

Key metrics:

* Health score
* Risk pressure score
* Execution drift score
* Budget consumption
* Completion percentage

### fact_risk_events

Stores initiative risk occurrences.

Key metrics:

* Severity
* Probability
* Impact score
* Mitigation status

### fact_milestones

Stores milestone execution information.

Key metrics:

* Delay days
* Planned month
* Milestone status

### fact_initiative_outcome

Stores final initiative outcomes.

Key metrics:

* Final status
* Overall success score
* Total spend
* Benefit realization percentage

---

## Dimension Tables

* dim_initiative
* dim_department
* dim_initiative_type
* dim_sponsor
* dim_priority
* dim_complexity
* dim_behavior_profile
* dim_risk_type
* dim_time

---

## Relationships

```text
dim_department  ──────┤
dim_initiative_type ──┤
dim_sponsor ──────────┤
dim_priority ─────────┤
dim_complexity ───────┤
dim_behavior_profile ─┤
                      ├── dim_initiative        
dim_risk_type ────────┘     |
                            ├── fact_initiative_monthly_snapshot
                            ├── fact_risk_events
                            ├── fact_milestones
                            └── fact_initiative_outcome

```

---

## Grain

| Table                            | Grain                             |
| -------------------------------- | --------------------------------- |
| fact_initiative_monthly_snapshot | One row per initiative per month  |
| fact_risk_events                 | One row per initiative risk event |
| fact_milestones                  | One row per initiative milestone  |
| fact_initiative_outcome          | One row per initiative            |
