
from pathlib import Path
import duckdb

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"
REPORTS_DIR = PROJECT_DIR / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Dataset paths
ORDERS = (RAW_DATA_DIR / "orders.csv").as_posix()
PRIOR = (RAW_DATA_DIR / "order_products__prior.csv").as_posix()
TRAIN = (RAW_DATA_DIR / "order_products__train.csv").as_posix()
PRODUCTS = (RAW_DATA_DIR / "products.csv").as_posix()
DEPARTMENTS = (RAW_DATA_DIR / "departments.csv").as_posix()

# Connect to DuckDB
con = duckdb.connect()

print("\nPRODUCT PERFORMANCE ANALYSIS")
print("=" * 50)

# Combine prior and train order products
query = f"""
WITH all_order_products AS (
    SELECT order_id, product_id, reordered
    FROM read_csv_auto('{PRIOR}')

    UNION ALL

    SELECT order_id, product_id, reordered
    FROM read_csv_auto('{TRAIN}')
),

product_performance AS (
    SELECT
        product_id,
        COUNT(*) AS total_purchases,
        SUM(reordered) AS reorder_count,
        ROUND(
            100.0 * SUM(reordered) / COUNT(*), 2
        ) AS reorder_percentage
    FROM all_order_products
    GROUP BY product_id
)

SELECT
    p.product_id,
    p.product_name,
    d.department,
    pp.total_purchases,
    pp.reorder_count,
    pp.reorder_percentage
FROM product_performance pp
JOIN read_csv_auto('{PRODUCTS}') p
    ON pp.product_id = p.product_id
JOIN read_csv_auto('{DEPARTMENTS}') d
    ON p.department_id = d.department_id
ORDER BY pp.total_purchases DESC
"""

result = con.execute(query).df()

# Save complete product analysis
output_file = REPORTS_DIR / "product_performance.csv"
result.to_csv(output_file, index=False)

# Display top 20 products
print("\nTOP 20 MOST PURCHASED PRODUCTS")
print("-" * 50)
print(result.head(20).to_string(index=False))

print(f"\nTotal products analysed: {len(result):,}")
print(f"Report saved to: {output_file}")

con.close()
