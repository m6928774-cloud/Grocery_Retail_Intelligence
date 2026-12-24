

from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"

connection = duckdb.connect()

files = [
    "orders.csv",
    "order_products__prior.csv",
    "order_products__train.csv",
    "products.csv",
    "aisles.csv",
    "departments.csv"
]

print("INSTACART DATASET VERIFICATION")
print("-" * 40)

for file in files:
    file_path = (RAW_DATA_DIR / file).as_posix()

    count = connection.execute(
        f"SELECT COUNT(*) FROM read_csv_auto('{file_path}')"
    ).fetchone()[0]

    print(f"{file}: {count:,} rows")

connection.close()
