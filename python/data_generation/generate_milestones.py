from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]

GENERATED_DIR = PROJECT_ROOT / "data" / "generated"

rng = np.random.default_rng(42)

initiatives = pd.read_csv(
    GENERATED_DIR / "dim_initiative.csv"
)

rows = []

milestone_id = 1

MILESTONES = [
    "Business Case Approved",
    "Planning Completed",
    "Vendor Selection",
    "Solution Design",
    "Build Complete",
    "Testing Complete",
    "Pilot Launch",
    "Full Deployment",
    "Benefits Review",
    "Project Closure"
]

for _, initiative in initiatives.iterrows():

    initiative_id = initiative["initiative_id"]

    duration = int(
        initiative["planned_duration_months"]
    )

    complexity = int(
        initiative["complexity_id"]
    )

    milestone_count = rng.integers(
        6,
        11
    )

    selected = MILESTONES[:milestone_count]

    for seq, milestone in enumerate(
        selected,
        start=1
    ):

        planned_month = round(
            (seq / milestone_count)
            * duration
        )

        if complexity == 1:
            delay_days = rng.integers(
                -5,
                10
            )

        elif complexity == 2:
            delay_days = rng.integers(
                -5,
                20
            )

        elif complexity == 3:
            delay_days = rng.integers(
                -10,
                45
            )

        else:
            delay_days = rng.integers(
                -10,
                90
            )

        if delay_days <= 0:
            status = "Completed"

        elif delay_days <= 15:
            status = "Slight Delay"

        elif delay_days <= 45:
            status = "Delayed"

        else:
            status = "Critical Delay"

        rows.append({

            "milestone_id":
                milestone_id,

            "initiative_id":
                initiative_id,

            "milestone_sequence":
                seq,

            "milestone_name":
                milestone,

            "planned_month":
                planned_month,

            "delay_days":
                int(delay_days),

            "milestone_status":
                status
        })

        milestone_id += 1

milestone_df = pd.DataFrame(rows)

milestone_df.to_csv(
    GENERATED_DIR /
    "fact_milestones.csv",
    index=False
)

print(
    f"Generated {len(milestone_df):,} milestones"
)