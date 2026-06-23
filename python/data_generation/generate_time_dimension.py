from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

dates = pd.date_range(
    start="2022-01-01",
    end="2027-12-01",
    freq="MS"
)

rows = []

for idx, dt in enumerate(dates, start=1):

    rows.append({
        "month_id": idx,
        "month_number": dt.month,
        "month_name": dt.strftime("%B"),
        "quarter": ((dt.month - 1) // 3) + 1,
        "year": dt.year,
        "fiscal_year": f"FY{dt.year}"
    })

df = pd.DataFrame(rows)

df.to_csv(
    OUTPUT_DIR / "dim_time.csv",
    index=False
)

print("dim_time.csv generated")