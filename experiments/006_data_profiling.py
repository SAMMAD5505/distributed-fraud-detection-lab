
import duckdb
import time

FILE_PATH = (
    "data/raw/"
    "PS_20174392719_1491204439457_log.csv"
)

# Initialize DuckDB
connection = duckdb.connect(
    database=":memory:",
    config={"threads": 8}
)

# Create a logical view
connection.execute(f"""
    CREATE VIEW transactions AS
    SELECT *
    FROM read_csv_auto('{FILE_PATH}')
""")


# Reusable function for executing queries
def run_query(title, query):

    print(f"\n===== {title} =====\n")

    start = time.perf_counter()

    result = connection.execute(query).df()

    elapsed = time.perf_counter() - start

    print(result.to_string(index=False))

    print(f"\nExecution time: {elapsed:.4f}s")


# 1. Schema validation
run_query(
    "01 - DATASET SCHEMA",
    """
    DESCRIBE transactions
    """
)


# 2. Dataset overview
run_query(
    "02 - DATASET OVERVIEW",
    """
    SELECT
        COUNT(*) AS total_transactions,
        SUM(isFraud) AS fraudulent_transactions,
        SUM(isFlaggedFraud) AS flagged_transactions,
        COUNT(DISTINCT nameOrig) AS unique_senders,
        COUNT(DISTINCT nameDest) AS unique_receivers,
        MIN(step) AS first_step,
        MAX(step) AS last_step
    FROM transactions
    """
)


# 3. Missing values
run_query(
    "03 - MISSING VALUES",
    """
    SELECT
        COUNT(*) - COUNT(step) AS missing_step,
        COUNT(*) - COUNT(type) AS missing_type,
        COUNT(*) - COUNT(amount) AS missing_amount,
        COUNT(*) - COUNT(nameOrig) AS missing_sender,
        COUNT(*) - COUNT(oldbalanceOrg) AS missing_old_sender_balance,
        COUNT(*) - COUNT(newbalanceOrig) AS missing_new_sender_balance,
        COUNT(*) - COUNT(nameDest) AS missing_receiver,
        COUNT(*) - COUNT(oldbalanceDest) AS missing_old_receiver_balance,
        COUNT(*) - COUNT(newbalanceDest) AS missing_new_receiver_balance,
        COUNT(*) - COUNT(isFraud) AS missing_fraud_label,
        COUNT(*) - COUNT(isFlaggedFraud) AS missing_flagged_label
    FROM transactions
    """
)


# 4. Transaction amount statistics
run_query(
    "04 - AMOUNT STATISTICS",
    """
    SELECT
        isFraud,
        COUNT(*) AS transactions,
        ROUND(MIN(amount), 2) AS minimum_amount,
        ROUND(MAX(amount), 2) AS maximum_amount,
        ROUND(AVG(amount), 2) AS average_amount,
        ROUND(MEDIAN(amount), 2) AS median_amount,
        ROUND(STDDEV_POP(amount), 2) AS standard_deviation,
        ROUND(SUM(amount), 2) AS total_amount
    FROM transactions
    GROUP BY isFraud
    ORDER BY isFraud
    """
)


# 5. Invalid values
run_query(
    "05 - INVALID VALUES",
    """
    SELECT
        COUNT(*) FILTER (
            WHERE amount < 0
        ) AS negative_amounts,

        COUNT(*) FILTER (
            WHERE amount = 0
        ) AS zero_amounts,

        COUNT(*) FILTER (
            WHERE oldbalanceOrg < 0
            OR newbalanceOrig < 0
        ) AS negative_sender_balances,

        COUNT(*) FILTER (
            WHERE oldbalanceDest < 0
            OR newbalanceDest < 0
        ) AS negative_receiver_balances,

        COUNT(*) FILTER (
            WHERE isFraud NOT IN (0, 1)
        ) AS invalid_fraud_labels,

        COUNT(*) FILTER (
            WHERE isFlaggedFraud NOT IN (0, 1)
        ) AS invalid_flagged_labels

    FROM transactions
    """
)


# 6. Evaluate the existing fraud detection flag
run_query(
    "06 - EXISTING FRAUD DETECTION FLAG",
    """
    SELECT
        isFraud,
        isFlaggedFraud,
        COUNT(*) AS transactions
    FROM transactions
    GROUP BY
        isFraud,
        isFlaggedFraud
    ORDER BY
        isFraud,
        isFlaggedFraud
    """
)


# 7. Investigate sender balance depletion
run_query(
    "07 - SENDER BALANCE DEPLETION",
    """
    SELECT
        isFraud,

        COUNT(*) AS transactions,

        COUNT(*) FILTER (
            WHERE oldbalanceOrg > 0
            AND newbalanceOrig = 0
        ) AS emptied_accounts,

        ROUND(
            100.0 * COUNT(*) FILTER (
                WHERE oldbalanceOrg > 0
                AND newbalanceOrig = 0
            ) / COUNT(*),
            4
        ) AS emptied_percentage

    FROM transactions
    GROUP BY isFraud
    ORDER BY isFraud
    """
)


connection.close()

print("\n===== PROFILING COMPLETED =====")
