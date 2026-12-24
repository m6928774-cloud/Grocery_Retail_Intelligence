
from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parents[2]
ORDERS_FILE = PROJECT_DIR / "data" / "raw" / "orders.csv"

connection = duckdb.connect()

query = f"""
WITH customer_orders AS (
    SELECT
        user_id,
        COUNT(order_id) AS total_orders
    FROM read_csv_auto('{ORDERS_FILE.as_posix()}')
    GROUP BY user_id
),
grouped_customers AS (
    SELECT
        CASE
            WHEN total_orders BETWEEN 1 AND 5 THEN '1-5 orders'
            WHEN total_orders BETWEEN 6 AND 10 THEN '6-10 orders'
            WHEN total_orders BETWEEN 11 AND 20 THEN '11-20 orders'
            ELSE 'More than 20 orders'
        END AS order_group,
        COUNT(*) AS customer_count
    FROM customer_orders
    GROUP BY order_group
)
SELECT
    order_group,
    customer_count,
    ROUND(
        customer_count * 100.0 / SUM(customer_count) OVER (),
        2
    ) AS customer_percentage
FROM grouped_customers
ORDER BY
    CASE order_group
        WHEN '1-5 orders' THEN 1
        WHEN '6-10 orders' THEN 2
        WHEN '11-20 orders' THEN 3
        ELSE 4
    END

"""

result = connection.execute(query).df()

print("CUSTOMER SEGMENT PERCENTAGE ANALYSIS")
print("-" * 50)
print(result.to_string(index=False))

connection.close()
