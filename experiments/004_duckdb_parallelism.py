
import duckdb
import time
import statistics
import os

FILE_PATH = "data/raw/PS_20174392719_1491204439457_log.csv"

QUERY = """
SELECT COUNT(*)
FROM read_csv_auto(?)
"""

print("Logical CPU count:", os.cpu_count())

for threads in [1, 2, 4, 8]:

    connection = duckdb.connect(
        database=":memory:",
        config={"threads": threads}
    )

    measurements = []

    for run in range(5):

        start = time.perf_counter()

        result = connection.execute(
            QUERY, [FILE_PATH]
        ).fetchone()

        elapsed = time.perf_counter() - start

        measurements.append(elapsed)

        print(
            f"Threads: {threads} | "
            f"Run: {run + 1} | "
            f"Time: {elapsed:.4f}s | "
            f"Count: {result[0]}"
        )

    print(
        f"Threads: {threads} | "
        f"Median: {statistics.median(measurements):.4f}s"
    )

    print("-" * 60)

    connection.close()

