from pathlib import Path
import pandas as pd
import numpy as np

# ==================================================
# CONFIG
# ==================================================

RANDOM_SEED = 42

rng = np.random.default_rng(RANDOM_SEED)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

GENERATED_DIR = PROJECT_ROOT / "data" / "generated"

# ==================================================
# LOAD DATA
# ==================================================

initiatives = pd.read_csv(
    GENERATED_DIR / "dim_initiative.csv"
)

# ==================================================
# HELPERS
# ==================================================

def calculate_status(health):

    if health >= 85:
        return "On Track"

    elif health >= 70:
        return "Watchlist"

    elif health >= 50:
        return "At Risk"

    elif health >= 30:
        return "Critical"

    return "Failure Likely"


def calculate_warning(health):

    if health >= 85:
        return "Green"

    elif health >= 70:
        return "Yellow"

    elif health >= 50:
        return "Orange"

    elif health >= 30:
        return "Red"

    return "Critical"


# ==================================================
# GENERATOR
# ==================================================

rows = []

snapshot_id = 1

for _, initiative in initiatives.iterrows():

    initiative_id = int(
        initiative["initiative_id"]
    )

    behavior_profile = int(
        initiative["behavior_profile_id"]
    )

    duration = int(
        initiative["planned_duration_months"]
    )

    total_budget = float(
        initiative["planned_budget"]
    )

    for month in range(1, duration + 1):

        progress = round(
            (month / duration) * 100,
            2
        )

        # ==========================================
        # PROFILE BEHAVIOR
        # ==========================================

        # Stable Performer
        if behavior_profile == 1:

            actual_progress = progress + rng.uniform(
                -2,
                3
            )

            health = 85 + (month * 0.4)

            risk_count = rng.integers(
                0,
                3
            )

            drift_score = rng.uniform(
                0,
                10
            )

            spend_multiplier = rng.uniform(
                0.95,
                1.05
            )

        # Slow Deterioration
        elif behavior_profile == 2:

            actual_progress = progress - (
                month * 0.8
            )

            health = 92 - (
                month * 2.2
            )

            risk_count = min(
                12,
                2 + month // 3
            )

            drift_score = month * 1.2

            spend_multiplier = rng.uniform(
                1.00,
                1.15
            )

        # Budget Explosion
        elif behavior_profile == 3:

            actual_progress = progress - (
                month * 0.4
            )

            health = 88 - (
                month * 2.4
            )

            risk_count = min(
                15,
                3 + month // 2
            )

            drift_score = month * 1.5

            spend_multiplier = rng.uniform(
                1.20,
                1.80
            )

        # Execution Drift
        elif behavior_profile == 4:

            actual_progress = progress - (
                month * 1.5
            )

            health = 90 - (
                month * 2.8
            )

            risk_count = min(
                15,
                2 + month // 2
            )

            drift_score = month * 2.5

            spend_multiplier = rng.uniform(
                1.05,
                1.25
            )

        # Recovery Story
        elif behavior_profile == 5:

            midpoint = duration / 2

            if month <= midpoint:

                actual_progress = progress - (
                    month * 1.2
                )

                health = 65 - (
                    month * 1
                )

            else:

                actual_progress = progress + (
                    month * 0.8
                )

                health = 45 + (
                    month * 2
                )

            risk_count = max(
                1,
                8 - month // 2
            )

            drift_score = abs(
                midpoint - month
            )

            spend_multiplier = rng.uniform(
                0.95,
                1.10
            )

        # Scope Chaos
        elif behavior_profile == 6:

            actual_progress = progress - (
                month * 1.3
            )

            health = 85 - (
                month * 3
            )

            risk_count = min(
                18,
                4 + month
            )

            drift_score = month * 3

            spend_multiplier = rng.uniform(
                1.10,
                1.40
            )

        # Leadership Instability
        elif behavior_profile == 7:

            actual_progress = (
                progress +
                rng.uniform(-10, 5)
            )

            health = (
                75 +
                rng.uniform(-25, 15)
            )

            risk_count = rng.integers(
                4,
                12
            )

            drift_score = rng.uniform(
                10,
                40
            )

            spend_multiplier = rng.uniform(
                1.00,
                1.35
            )

        # Technology Breakdown
        else:

            actual_progress = progress - (
                month * 2
            )

            health = 90 - (
                month * 3.2
            )

            risk_count = min(
                20,
                5 + month
            )

            drift_score = month * 3.5

            spend_multiplier = rng.uniform(
                1.15,
                1.50
            )

        # ==========================================
        # DERIVED METRICS
        # ==========================================

        actual_progress = max(
            0,
            min(
                100,
                round(actual_progress, 2)
            )
        )

        health = max(
            5,
            min(
                100,
                round(health, 2)
            )
        )

        schedule_variance = round(
            actual_progress - progress,
            2
        )

        planned_budget_spend = round(
            total_budget *
            (month / duration),
            2
        )

        actual_budget_spend = round(
            planned_budget_spend *
            spend_multiplier,
            2
        )

        critical_risks = int(
            max(
                0,
                risk_count // 4
            )
        )

        risk_pressure = min(
            100,
            (
                risk_count * 5
            ) + (
                critical_risks * 10
            )
        )

        benefit_realization = round(
            actual_progress *
            rng.uniform(
                0.85,
                1.25
            ),
            2
        )

        benefit_realization = min(
            130,
            benefit_realization
        )

        status = calculate_status(
            health
        )

        warning = calculate_warning(
            health
        )

        # ==========================================
        # APPEND
        # ==========================================

        rows.append({

            "snapshot_id":
                snapshot_id,

            "initiative_id":
                initiative_id,

            "month_sequence":
                month,

            "planned_completion_pct":
                progress,

            "actual_completion_pct":
                actual_progress,

            "schedule_variance_pct":
                schedule_variance,

            "planned_budget_spend":
                planned_budget_spend,

            "actual_budget_spend":
                actual_budget_spend,

            "active_risk_count":
                risk_count,

            "critical_risk_count":
                critical_risks,

            "risk_pressure_score":
                risk_pressure,

            "execution_drift_score":
                round(
                    drift_score,
                    2
                ),

            "benefit_realization_pct":
                benefit_realization,

            "health_score":
                health,

            "warning_level":
                warning,

            "initiative_status":
                status
        })

        snapshot_id += 1

# ==================================================
# EXPORT
# ==================================================

snapshot_df = pd.DataFrame(rows)

snapshot_df.to_csv(
    GENERATED_DIR /
    "fact_initiative_monthly_snapshot.csv",
    index=False
)

print(
    f"Generated {len(snapshot_df):,} monthly snapshots"
)

print(
    snapshot_df.head()
)