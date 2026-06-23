from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]

GENERATED_DIR = PROJECT_ROOT / "data" / "generated"

rng = np.random.default_rng(42)

snapshots = pd.read_csv(
    GENERATED_DIR / "fact_initiative_monthly_snapshot.csv"
)

initiatives = pd.read_csv(
    GENERATED_DIR / "dim_initiative.csv"
)

latest = snapshots.sort_values(
    ["initiative_id", "month_sequence"]
).groupby(
    "initiative_id"
).tail(1)

rows = []

for _, row in latest.iterrows():

    initiative_id = int(
        row["initiative_id"]
    )

    health = float(
        row["health_score"]
    )

    budget_spend = float(
        row["actual_budget_spend"]
    )

    benefit = float(
        row["benefit_realization_pct"]
    )

    duration = int(
        initiatives.loc[
            initiatives["initiative_id"]
            == initiative_id,
            "planned_duration_months"
        ].iloc[0]
    )

    # --------------------------------------
    # OUTCOME CLASSIFICATION
    # --------------------------------------

    if health >= 85:

        final_status = "Highly Successful"

        success_score = rng.uniform(
            85,
            100
        )

    elif health >= 70:

        final_status = "Successful"

        success_score = rng.uniform(
            70,
            84
        )

    elif health >= 50:

        final_status = "Partially Successful"

        success_score = rng.uniform(
            55,
            69
        )

    elif health >= 30:

        final_status = "At Risk"

        success_score = rng.uniform(
            40,
            54
        )

    else:

        final_status = "Failed"

        success_score = rng.uniform(
            0,
            39
        )

    rows.append({

        "initiative_id":
            initiative_id,

        "final_status":
            final_status,

        "actual_duration_months":
            duration,

        "actual_total_spend":
            round(
                budget_spend,
                2
            ),

        "benefit_realization_pct":
            round(
                benefit,
                2
            ),

        "overall_success_score":
            round(
                success_score,
                2
            )
    })

outcomes_df = pd.DataFrame(rows)

outcomes_df.to_csv(
    GENERATED_DIR /
    "fact_initiative_outcome.csv",
    index=False
)

print(
    f"Generated {len(outcomes_df)} outcomes"
)

print(
    outcomes_df["final_status"]
    .value_counts()
)