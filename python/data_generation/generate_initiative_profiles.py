from pathlib import Path
import pandas as pd

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# PROFILE DEFINITIONS
# --------------------------------------------------

profiles = [

    {
        "behavior_profile_id": 1,
        "profile_name": "Stable Performer",
        "health_trend": "Improving",
        "risk_trend": "Stable",
        "budget_trend": "Stable",
        "delay_trend": "Stable"
    },

    {
        "behavior_profile_id": 2,
        "profile_name": "Slow Deterioration",
        "health_trend": "Declining",
        "risk_trend": "Increasing",
        "budget_trend": "Stable",
        "delay_trend": "Increasing"
    },

    {
        "behavior_profile_id": 3,
        "profile_name": "Budget Explosion",
        "health_trend": "Declining",
        "risk_trend": "Increasing",
        "budget_trend": "Escalating",
        "delay_trend": "Increasing"
    },

    {
        "behavior_profile_id": 4,
        "profile_name": "Execution Drift",
        "health_trend": "Declining",
        "risk_trend": "Stable",
        "budget_trend": "Stable",
        "delay_trend": "Escalating"
    },

    {
        "behavior_profile_id": 5,
        "profile_name": "Recovery Story",
        "health_trend": "Recovering",
        "risk_trend": "Declining",
        "budget_trend": "Stable",
        "delay_trend": "Improving"
    },

    {
        "behavior_profile_id": 6,
        "profile_name": "Scope Chaos",
        "health_trend": "Declining",
        "risk_trend": "Increasing",
        "budget_trend": "Increasing",
        "delay_trend": "Increasing"
    },

    {
        "behavior_profile_id": 7,
        "profile_name": "Leadership Instability",
        "health_trend": "Volatile",
        "risk_trend": "Increasing",
        "budget_trend": "Increasing",
        "delay_trend": "Increasing"
    },

    {
        "behavior_profile_id": 8,
        "profile_name": "Technology Breakdown",
        "health_trend": "Declining",
        "risk_trend": "Escalating",
        "budget_trend": "Increasing",
        "delay_trend": "Escalating"
    }
]

# --------------------------------------------------
# DATAFRAME
# --------------------------------------------------

df = pd.DataFrame(profiles)

# --------------------------------------------------
# EXPORT
# --------------------------------------------------

output_file = OUTPUT_DIR / "initiative_profiles.csv"

df.to_csv(
    output_file,
    index=False
)

print(f"Generated {len(df)} profiles")
print(output_file)