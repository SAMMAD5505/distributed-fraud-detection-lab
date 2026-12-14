
import duckdb
import time

FILE_PATH = "data/raw/PS_20174392719_1491204439457_log.csv"

start_time = time.perf_counter()

connection = duckdb.connect(database=":memory:")

query = """
SELECT COUNT(*) AS total_transactions
FROM read_csv_auto(?)
"""

result = connection.execute(
    query, [FILE_PATH]
).fetchone()

end_time = time.perf_counter()

print("Total transactions:", result[0])
print(f"Execution time: {end_time - start_time:.4f} seconds")

connection.close()
