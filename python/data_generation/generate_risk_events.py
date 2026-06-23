from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]

GENERATED_DIR = PROJECT_ROOT / "data" / "generated"

rng = np.random.default_rng(42)

snapshots = pd.read_csv(
    GENERATED_DIR /
    "fact_initiative_monthly_snapshot.csv"
)

rows = []

risk_event_id = 1

for _, row in snapshots.iterrows():

    initiative_id = row["initiative_id"]

    month_sequence = row["month_sequence"]

    active_risks = int(
        row["active_risk_count"]
    )

    for _ in range(active_risks):

        severity = int(
            rng.integers(1, 6)
        )

        probability = int(
            rng.integers(1, 6)
        )

        impact_score = (
            severity *
            probability
        )

        rows.append({

            "risk_event_id":
                risk_event_id,

            "initiative_id":
                initiative_id,

            "month_sequence":
                month_sequence,

            "risk_type_id":
                int(
                    rng.integers(
                        1,
                        16
                    )
                ),

            "severity":
                severity,

            "probability":
                probability,

            "impact_score":
                impact_score,

            "mitigation_status":
                rng.choice([
                    "Open",
                    "Monitoring",
                    "Mitigated",
                    "Escalated"
                ])
        })

        risk_event_id += 1

risk_df = pd.DataFrame(rows)

risk_df.to_csv(
    GENERATED_DIR /
    "fact_risk_events.csv",
    index=False
)

print(
    f"Generated {len(risk_df):,} risk events"
)