
import duckdb

FILE_PATH = "data/raw/PS_20174392719_1491204439457_log.csv"

# Initialize DuckDB with 8 execution threads
connection = duckdb.connect(
    database=":memory:",
    config={"threads": 8}
)

# Business query
query = """
SELECT
    type,
    COUNT(*) AS total_transactions,
    SUM(isFraud) AS fraudulent_transactions,
    ROUND(
        100.0 * SUM(isFraud) / COUNT(*),
        4
    ) AS fraud_percentage
FROM read_csv_auto(?)
GROUP BY type
ORDER BY fraudulent_transactions DESC
"""

# 1. Physical execution plan
print("\n===== PHYSICAL EXECUTION PLAN =====\n")

for row in connection.execute(
    "EXPLAIN " + query, [FILE_PATH]
).fetchall():
    print(row[1])


# 2. Actual execution profile
print("\n===== EXECUTION PROFILE =====\n")

for row in connection.execute(
    "EXPLAIN ANALYZE " + query, [FILE_PATH]
).fetchall():
    print(row[1])


# 3. Business results
print("\n===== BUSINESS RESULTS =====\n")

results = connection.execute(
    query, [FILE_PATH]
).df()

print(results.to_string(index=False))


# 4. Close database connection
connection.close()
