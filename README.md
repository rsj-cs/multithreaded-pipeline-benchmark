# Multi-Threaded Data Processing Pipeline Benchmark

## Overview
A Python benchmarking tool that compares sequential vs multi-threaded 
data processing pipelines. Demonstrates the performance gains achieved 
through concurrent processing — directly relevant to distributed systems 
and real-time AI inference research.

## What It Does
Simulates processing a batch of data records two ways:
- **Sequential:** Records processed one by one
- **Multi-Threaded:** Records processed concurrently using Python threads

Then produces a benchmark report showing the speed difference.

## Results
Running on 20 records with 5 threads:

| Metric | Sequential | Multi-Threaded |
|--------|-----------|----------------|
| Total Time | 1.992 seconds | 0.145 seconds |
| Throughput | 10.0 records/sec | 137.6 records/sec |
| Speedup | — | 13.70x faster |

## How to Run
```bash
python benchmark.py
```

## Technologies Used
- Python 3
- threading (concurrent execution)
- time (performance measurement)
- statistics (latency analysis)
- random (simulated workload)

## Research Relevance
This project directly relates to research in:
- Distributed data pipeline optimization
- Concurrency control in high-throughput systems
- Performance benchmarking methodology for scalable systems
