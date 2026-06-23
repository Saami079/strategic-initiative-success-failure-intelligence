from pathlib import Path
import pandas as pd

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# PRIORITIES
# --------------------------------------------------

priority_df = pd.DataFrame({
    "priority_id": [1, 2, 3],
    "priority_name": ["Low", "Medium", "High"]
})

# --------------------------------------------------
# COMPLEXITIES
# --------------------------------------------------

complexity_df = pd.DataFrame({
    "complexity_id": [1, 2, 3, 4],
    "complexity_name": [
        "Low",
        "Medium",
        "High",
        "Critical"
    ]
})

# --------------------------------------------------
# BEHAVIOR PROFILES
# --------------------------------------------------

behavior_df = pd.DataFrame({
    "behavior_profile_id": [1, 2, 3, 4, 5, 6, 7, 8],
    "profile_name": [
        "Stable Performer",
        "Slow Deterioration",
        "Budget Explosion",
        "Execution Drift",
        "Recovery Story",
        "Scope Chaos",
        "Leadership Instability",
        "Technology Breakdown"
    ]
})

# --------------------------------------------------
# DEPARTMENTS
# --------------------------------------------------

department_df = pd.DataFrame({
    "department_id": [1,2,3,4,5,6,7,8],
    "department_name": [
        "Information Technology",
        "Operations",
        "Strategy",
        "Finance",
        "Marketing",
        "Product Management",
        "Customer Success",
        "Supply Chain"
    ],
    "delivery_capability_score": [
        85,78,82,80,72,76,74,68
    ]
})

# --------------------------------------------------
# INITIATIVE TYPES
# --------------------------------------------------

initiative_type_df = pd.DataFrame({
    "initiative_type_id": [1,2,3,4,5,6,7,8,9,10],
    "initiative_type_name": [
        "Digital Transformation",
        "Operational Excellence",
        "Cost Reduction",
        "Customer Experience",
        "Product Launch",
        "Market Expansion",
        "AI Adoption",
        "Cybersecurity Modernization",
        "Supply Chain Optimization",
        "Sustainability Program"
    ],
    "default_complexity_id": [
        4,3,2,3,3,3,4,4,3,2
    ]
})

# --------------------------------------------------
# RISK TYPES
# --------------------------------------------------

risk_type_df = pd.DataFrame({
    "risk_type_id": list(range(1,16)),
    "risk_type_name": [
        "Resource Shortage",
        "Talent Attrition",
        "Leadership Change",
        "Stakeholder Resistance",
        "Budget Overrun",
        "Benefit Shortfall",
        "Technology Failure",
        "System Integration Issue",
        "Vendor Delay",
        "Vendor Performance Issue",
        "Regulatory Change",
        "Audit Finding",
        "Scope Creep",
        "Milestone Slippage",
        "Market Change"
    ]
})

# --------------------------------------------------
# EXPORT
# --------------------------------------------------

priority_df.to_csv(
    OUTPUT_DIR / "dim_priority.csv",
    index=False
)

complexity_df.to_csv(
    OUTPUT_DIR / "dim_complexity.csv",
    index=False
)

behavior_df.to_csv(
    OUTPUT_DIR / "dim_behavior_profile.csv",
    index=False
)

department_df.to_csv(
    OUTPUT_DIR / "dim_department.csv",
    index=False
)

initiative_type_df.to_csv(
    OUTPUT_DIR / "dim_initiative_type.csv",
    index=False
)

risk_type_df.to_csv(
    OUTPUT_DIR / "dim_risk_type.csv",
    index=False
)

print("Reference dimensions generated successfully.")