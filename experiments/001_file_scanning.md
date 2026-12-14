# Experiment 001 — Sequential File Scanning

## Objective

Investigate the relationship between dataset size, execution time and process memory consumption during sequential file scanning.

## Dataset

- Dataset: PaySim synthetic financial transactions
- File size: 493,534,783 bytes
- Total lines: 6,362,621
- Expected transaction records: 6,362,620

## Methodology

Execute Unix `wc -l` and collect resource utilization using macOS `/usr/bin/time -l`.

## Results

| Metric | Observed value |
|---|---:|
| Elapsed time | 0.53 seconds |
| User CPU time | 0.45 seconds |
| System CPU time | 0.06 seconds |
| Maximum resident set size | 2,392,064 bytes |
| Peak memory footprint | 2,163,392 bytes |
| Block input operations | 0 |
| Swaps | 0 |

## Findings

Sequential newline counting requires substantially less process memory than the total dataset size.

The measured peak resident memory was approximately 0.485% of the dataset size.

## Limitations

- The dataset was previously accessed, so OS file caching may have influenced performance.
- Newline counting is not equivalent to general CSV parsing.
- The experiment was conducted on a single machine.
- Additional repeated measurements are required for reliable performance comparisons.

## Next Experiment

Compare sequential newline counting with structured CSV parsing using Python.