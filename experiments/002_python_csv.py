
import csv
import time

FILE_PATH = "data/raw/PS_20174392719_1491204439457_log.csv"

start_time = time.perf_counter()

count = 0

with open(FILE_PATH, "r", newline="") as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        count += 1

end_time = time.perf_counter()

print("Columns:", header)
print("Total transactions:", count)
print(f"Execution time: {end_time - start_time:.4f} seconds")
