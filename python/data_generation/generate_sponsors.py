from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_ROOT / "data" / "generated"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sponsors = [
    (1, "Emma Richardson", "CIO"),
    (2, "Daniel Foster", "COO"),
    (3, "Olivia Hayes", "CFO"),
    (4, "Michael Bennett", "Chief Strategy Officer"),
    (5, "Sophia Morgan", "Chief Product Officer"),
    (6, "James Turner", "CIO"),
    (7, "Charlotte Reed", "COO"),
    (8, "Benjamin Cooper", "CFO"),
    (9, "Amelia Brooks", "Chief Strategy Officer"),
    (10, "William Hughes", "Chief Product Officer"),
    (11, "Evelyn Ward", "CIO"),
    (12, "Alexander Price", "COO"),
    (13, "Harper Kelly", "CFO"),
    (14, "Henry Ross", "Chief Strategy Officer"),
    (15, "Ella Murphy", "Chief Product Officer"),
    (16, "Jack Patterson", "CIO"),
    (17, "Grace Simmons", "COO"),
    (18, "Samuel Jenkins", "CFO"),
    (19, "Lily Watson", "Chief Strategy Officer"),
    (20, "Lucas Bryant", "Chief Product Officer"),
    (21, "Chloe Foster", "CIO"),
    (22, "Mason Howard", "COO"),
    (23, "Zoe Griffin", "CFO"),
    (24, "Logan Powell", "Chief Strategy Officer"),
    (25, "Avery Russell", "Chief Product Officer")
]

df = pd.DataFrame(
    sponsors,
    columns=[
        "sponsor_id",
        "sponsor_name",
        "executive_level"
    ]
)

df.to_csv(
    OUTPUT_DIR / "dim_sponsor.csv",
    index=False
)

print("dim_sponsor.csv generated")