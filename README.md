# Strategic Initiative Success & Failure Intelligence

### Executive Intelligence System for Understanding Why Strategic Initiatives Succeed or Fail

## Overview

Strategic initiatives often fail not because of poor planning, but because of execution drift, compounding risks, leadership instability, behavioral friction, and capital inefficiency.

This project is an executive intelligence system designed to diagnose why strategic initiatives fail, detect early warning signals, identify intervention priorities, and optimize capital allocation.

Unlike traditional KPI dashboards, this system is built as a decision engine across four intelligence layers:

* Executive Overview
* Failure Intelligence
* Risk Intelligence
* Portfolio Optimization

The goal is to help leadership answer:

* What is happening?
* Why is it happening?
* What will fail next?
* Where should we invest next?

---

## Project Architecture

### Tech Stack

* **Python** — Synthetic enterprise data generation
* **PostgreSQL** — Data warehouse & relational modeling
* **SQL** — Views, aggregations, business logic
* **Power BI** — Executive dashboard system
* **DAX** — KPIs, risk scoring, optimization logic

---

## Data Model

### Dimensions

* DIM_BehaviorProfile
* DIM_Complexity
* DIM_Department
* DIM_Initiative
* DIM_InitiativeType
* DIM_Priority
* DIM_RiskType
* DIM_Sponsor
* DIM_Time

### Facts

* FCT_InitiativeMonthlySnapshot
* FCT_InitiativeOutcome
* FCT_Milestones
* FCT_RiskEvents

### Views

* VW_DepartmentPerformance
* VW_FailureSummary
* VW_LatestInitiativeHealth

---

## Dashboard Structure


### Page 1 — Executive Overview

Provides portfolio-wide visibility into:

* Total initiatives
* Success rate
* Failure rate
* Average success score
* Total capital deployed
* Portfolio health distribution
* Risk concentration
* Sponsor performance

Screenshot:

![Executive Overview](assets/screenshots/01_executive_overview.png)
---

### Page 2 — Failure Intelligence

Root cause analysis layer:

* Failure cost analysis
* Failure density
* Department failure ranking
* Failure root cause tree
* Behavioral failure matrix
* Sponsor failure exposure
* Failure pressure timeline

Screenshot:

![Failure Intelligence](assets/screenshots/02_failure_intelligence.png)


---

### Page 3 — Risk Intelligence

Live intervention system:

* Collapse watchlist
* Critical risk concentration
* Department pressure radar
* Risk escalation timeline
* Behavioral early warning matrix
* Immediate intervention queue

Screenshot:

![Risk Intelligence](assets/screenshots/03_risk_intelligence.png)


---

### Page 4 — Portfolio Optimization

Capital allocation intelligence:

* Capital deployed
* Benefit realization
* Capital efficiency
* Waste spend
* Outcome efficiency ranking
* Capital waste distribution
* Portfolio decision matrix

Screenshot:

![Portfolio Optimization](assets/screenshots/04_portfolio_optimization.png)

---

## Key Business Questions Solved

### Failure Intelligence

* Why do initiatives fail?
* Which departments fail most?
* Which sponsors repeatedly fail?
* What risk types compound most?

### Risk Intelligence

* Which initiatives are approaching collapse?
* Where is pressure compounding fastest?
* Which behavior patterns show early warning?

### Optimization Intelligence

* Where is capital being wasted?
* Which outcomes generate highest returns?
* Which initiatives deserve scaling?
* Where should leadership intervene?

---

## Repository Structure

```bash
Strategic-Initiative-Success-Failure-Intelligence/
│
├── assets/
│   └── screenshots/
│
├── data/
│   └── generated/
│
├── database/
│   ├── schema/
│   ├── views/
│   └── load_data.sql
│
├── docs/
│   
├── powerbi/
│   └── strategic_initiative_dashboard.pbix
│   
├── python/
│   └── data_generation/
│
├── sql/
│  
├── README.md
└── requirements.txt
```

---

## What This Project Demonstrates

* Strategic business intelligence
* Failure diagnostics
* Risk analytics
* Portfolio optimization
* Capital efficiency modeling
* DAX engineering
* SQL analytical modeling
* Executive dashboard storytelling
* Decision intelligence systems thinking

---

## Author

Saami Anware