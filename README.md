# Distributed Fraud Detection Lab

## Project Overview

An experimental data engineering and distributed computing project focused on building a scalable financial fraud detection pipeline.

The project investigates the fundamental principles behind modern data processing systems through measurable, reproducible experiments, progressing from sequential file scanning to parallel computation, distributed processing, machine learning, and real-time fraud detection.

## Project Objectives

- Understand the internal architecture of modern data processing engines.
- Investigate CPU utilization, memory consumption, and execution performance.
- Explore parallelism, partitioning, aggregation, and distributed computation.
- Develop and evaluate financial fraud detection algorithms.
- Compare row-oriented and columnar storage formats.
- Build a real-time fraud detection pipeline using distributed technologies.
- Maintain reproducible experiments and technical documentation.

## Dataset

The project uses the PaySim synthetic financial transaction dataset.

| Property | Value |
|---|---:|
| Total transactions | 6,362,620 |
| Dataset size | 493.5 MB |
| Columns | 11 |
| Transaction types | 5 |
| Fraudulent transactions | 8,213 |
| Legitimate transactions | 6,354,407 |
| Fraud rate | 0.1291% |
| Unique senders | 6,353,307 |
| Unique receivers | 2,722,362 |

The raw dataset is excluded from version control due to its size. Obtain the PaySim dataset separately and place the CSV file in `data/raw/`.

Expected filename:

`PS_20174392719_1491204439457_log.csv`

## Technology Stack

### Implemented

- Python 3.12
- DuckDB
- SQL
- Pandas
- Matplotlib
- Git
- VS Code
- Unix command-line utilities

### Planned

- Apache Hadoop
- Apache Spark
- Apache Kafka
- Apache Parquet
- PostgreSQL
- Machine Learning
- Docker
- Monitoring and visualization

## Experimental Roadmap

| ID | Experiment | Status |
|---|---|---|
| EXP-001 | Sequential file scanning | Completed |
| EXP-002 | Python CSV processing | Completed |
| EXP-003 | DuckDB execution engine | Completed |
| EXP-004 | Parallelism and scalability | Completed |
| EXP-005 | Physical execution plans and fraud analysis | Completed |
| EXP-006 | Comprehensive data profiling | Completed |
| EXP-007 | Rule-based fraud detection | Planned |
| EXP-008 | Storage and query optimization | Planned |
| EXP-009 | Hadoop MapReduce | Planned |
| EXP-010 | Apache Spark distributed processing | Planned |
| EXP-011 | Machine learning fraud detection | Planned |
| EXP-012 | Real-time Kafka fraud detection pipeline | Planned |

## Performance Benchmark Results

| Experiment | Execution time | Peak RSS |
|---|---:|---:|
| Unix sequential scan | 0.53 s | 2.28 MiB |
| Python CSV processing | 5.09 s | 10.22 MiB |
| DuckDB transaction count | 0.73 s | 332.50 MiB |
| DuckDB parallel count — 8 threads | 0.2040 s | Not measured |
| DuckDB fraud aggregation | 0.463 s | Not measured |
| Comprehensive data profiling | 3.38 s | 870.25 MiB |

These measurements were collected on a local machine with eight logical CPUs.

The experiments use different workloads and timing boundaries. Results are exploratory and should not be interpreted as controlled comparisons between equivalent implementations.

## Parallel Computing Results

The same DuckDB counting query was executed five times for each configured thread count.

| Threads | Median execution time | Speedup | Efficiency |
|---:|---:|---:|---:|
| 1 | 0.9145 s | 1.00x | 100% |
| 2 | 0.4847 s | 1.89x | 94.34% |
| 4 | 0.2716 s | 3.37x | 84.18% |
| 8 | 0.2040 s | 4.48x | 56.04% |

The eight-thread configuration reduced median execution time by approximately 77.69% compared with the single-thread configuration.

## Fraud Analysis

| Transaction type | Total transactions | Fraud cases | Fraud rate |
|---|---:|---:|---:|
| CASH_OUT | 2,237,500 | 4,116 | 0.1840% |
| TRANSFER | 532,909 | 4,097 | 0.7688% |
| CASH_IN | 1,399,284 | 0 | 0% |
| PAYMENT | 2,151,495 | 0 | 0% |
| DEBIT | 41,432 | 0 | 0% |

### Key Findings

- All labeled fraudulent transactions belong to TRANSFER or CASH_OUT.
- Fraudulent transactions have an approximately 8.24x higher average transaction amount.
- Approximately 97.55% of fraudulent transactions completely deplete a previously positive sender balance.
- Approximately 23.80% of legitimate transactions exhibit the same balance depletion pattern.
- The existing fraud flag detects only 16 of 8,213 fraudulent transactions.
- No NULL values were observed across the eleven dataset columns.
- Sixteen zero-amount transactions were identified.
- The dataset exhibits extreme class imbalance.

## Preliminary Fraud Detection Baselines

| Metric | Existing flag | Transaction type rule | Balance depletion rule |
|---|---:|---:|---:|
| True positives | 16 | 8,213 | 8,012 |
| False positives | 0 | 2,762,196 | 1,512,569 |
| False negatives | 8,197 | 0 | 201 |
| Recall | 0.1948% | 100% | 97.5527% |
| Precision | 100% | 0.2965% | 0.5269% |

These preliminary rule metrics were derived from exploratory dataset counts. Independent validation and systematic rule evaluation are planned for subsequent experiments.

## Repository Structure

```text
distributed-fraud-detection-lab/
├── data/
│   ├── raw/
│   └── processed/
├── experiments/
│   ├── 001_file_scanning.md
│   ├── 002_python_csv.py
│   ├── 003_duckdb_scan.py
│   ├── 004_duckdb_parallelism.py
│   ├── 005_duckdb_execution_plan.py
│   └── 006_data_profiling.py
├── notebooks/
├── research/
├── sql/
├── tests/
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Prepare dataset directories

```bash
mkdir -p data/raw data/processed
```

Place the PaySim CSV file inside `data/raw/`.

### 4. Execute experiments

```bash
python experiments/002_python_csv.py
python experiments/003_duckdb_scan.py
python experiments/004_duckdb_parallelism.py
python experiments/005_duckdb_execution_plan.py
python experiments/006_data_profiling.py
```

### 5. Measure resource consumption on macOS

```bash
/usr/bin/time -l python experiments/006_data_profiling.py
```

## Research Methodology

Each experiment follows a structured methodology:

1. Define the computational or business problem.
2. Establish an experimental hypothesis.
3. Implement the experiment.
4. Measure execution performance.
5. Analyze computational behavior.
6. Document findings and limitations.
7. Identify opportunities for further investigation.

## Current Limitations

- The dataset is synthetic and may not represent real-world financial behavior.
- All completed experiments execute on a single machine.
- Operating system caching effects have not been isolated.
- Benchmark timing boundaries are not fully standardized.
- Preliminary fraud rules have not been independently validated.
- Full duplicate detection remains pending.
- Post-transaction balance features may introduce information leakage in pre-authorization fraud prediction.
- Dataset licensing and redistribution requirements must be reviewed before public release.

## Project Status

Active development — six foundational experiments completed.

Next milestone: EXP-007 — Systematic rule-based fraud detection and evaluation.

## Author

Abdul Sammad

Data Engineering | Distributed Systems | Big Data | Computer Science Research