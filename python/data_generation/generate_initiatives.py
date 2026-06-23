from pathlib import Path
from datetime import timedelta
import pandas as pd
import numpy as np

# --------------------------------------------------
# CONFIG
# --------------------------------------------------

INITIATIVE_COUNT = 250

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)

# --------------------------------------------------
# REFERENCE DATA
# --------------------------------------------------

initiative_names = [
    "Enterprise Customer Experience Transformation",
    "Global Procurement Efficiency Initiative",
    "Cloud Infrastructure Modernization",
    "Digital Service Delivery Program",
    "Revenue Growth Acceleration Initiative",
    "Strategic Vendor Consolidation Program",
    "Workforce Productivity Transformation",
    "Supply Network Optimization Program",
    "AI Assisted Operations Initiative",
    "Next Generation Analytics Platform",
    "Cybersecurity Resilience Program",
    "Data Governance Modernization",
    "Market Expansion Strategy",
    "Customer Retention Enhancement Program",
    "Enterprise Automation Initiative",
    "Product Innovation Acceleration",
    "Operational Excellence Program",
    "Digital Claims Transformation",
    "Business Process Reengineering Initiative",
    "Intelligent Service Management Platform",
    "Strategic Cost Optimization Program",
    "Enterprise Risk Transformation",
    "Customer Journey Modernization",
    "Technology Refresh Initiative",
    "Global Operations Transformation",
    "Digital Workforce Enablement",
    "Integrated Planning Platform",
    "Service Excellence Initiative",
    "Strategic Portfolio Optimization",
    "Revenue Intelligence Platform"
]

# --------------------------------------------------
# DISTRIBUTIONS
# --------------------------------------------------

complexity_choices = [1, 2, 3, 4]
complexity_probs = [0.20, 0.35, 0.30, 0.15]

priority_choices = [1, 2, 3]
priority_probs = [0.20, 0.55, 0.25]

behavior_choices = [1, 2, 3, 4, 5, 6, 7, 8]
behavior_probs = [0.20, 0.15, 0.10, 0.20, 0.10, 0.10, 0.05, 0.10]

# --------------------------------------------------
# HELPERS
# --------------------------------------------------

def generate_budget(complexity_id):
    if complexity_id == 1:
        return rng.integers(50000, 250000)

    if complexity_id == 2:
        return rng.integers(250000, 1000000)

    if complexity_id == 3:
        return rng.integers(1000000, 5000000)

    return rng.integers(5000000, 25000000)


def generate_duration(complexity_id):
    if complexity_id == 1:
        return rng.integers(6, 13)

    if complexity_id == 2:
        return rng.integers(12, 19)

    if complexity_id == 3:
        return rng.integers(18, 25)

    return rng.integers(24, 37)


def generate_risk_profile(complexity_id):

    mapping = {
        1: "Low Risk",
        2: "Moderate Risk",
        3: "High Risk",
        4: "Critical Risk"
    }

    return mapping[complexity_id]

# --------------------------------------------------
# BUILD DATASET
# --------------------------------------------------

rows = []

for initiative_id in range(1, INITIATIVE_COUNT + 1):

    complexity_id = rng.choice(
        complexity_choices,
        p=complexity_probs
    )

    priority_id = rng.choice(
        priority_choices,
        p=priority_probs
    )

    behavior_profile_id = rng.choice(
        behavior_choices,
        p=behavior_probs
    )

    budget = generate_budget(complexity_id)

    duration = generate_duration(complexity_id)

    start_date = pd.Timestamp("2022-01-01") + pd.to_timedelta(
        rng.integers(0, 1460),
        unit="D"
    )

    end_date = start_date + pd.DateOffset(months=int(duration))

    initiative_name = (
        rng.choice(initiative_names)
        + f" {initiative_id}"
    )

    rows.append({
        "initiative_id": initiative_id,
        "initiative_name": initiative_name,
        "initiative_type_id": rng.integers(1, 11),
        "department_id": rng.integers(1, 9),
        "sponsor_id": rng.integers(1, 26),
        "priority_id": int(priority_id),
        "complexity_id": int(complexity_id),
        "behavior_profile_id": int(behavior_profile_id),
        "expected_risk_profile": generate_risk_profile(complexity_id),
        "expected_benefit_score": round(
            rng.uniform(60, 100),
            2
        ),
        "planned_budget": float(budget),
        "planned_duration_months": int(duration),
        "planned_start_date": start_date.date(),
        "planned_end_date": end_date.date()
    })

df = pd.DataFrame(rows)

# --------------------------------------------------
# VALIDATION
# --------------------------------------------------

assert df["initiative_id"].nunique() == len(df)
assert (df["planned_budget"] > 0).all()
assert (df["planned_duration_months"] > 0).all()

# --------------------------------------------------
# EXPORT
# --------------------------------------------------

output_file = OUTPUT_DIR / "dim_initiative.csv"

df.to_csv(
    output_file,
    index=False
)

print(f"Generated {len(df)} initiatives")
print(output_file) 