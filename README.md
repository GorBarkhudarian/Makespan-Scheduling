# Makespan Scheduling

## Makespan Minimization with Sorted Jobs

Heuristics, Approximation Bounds and AI Applications.

## Project Overview

This project investigates the makespan minimization problem
by scheduling independent jobs on identical parallel machines.

The main objective is to minimize the maximum completion
time while improving workload distribution and resource
utilization.

## Implemented Algorithms

- **LPT (Longest Processing Time First):** schedules jobs
  in decreasing order of processing time.
- **LS (List Scheduling):** schedules jobs in their
  original input order.
- **SPT (Shortest Processing Time First):** schedules jobs
  in increasing order of processing time.
- **Branch and Bound:** determines the optimal makespan
  for small problem instances.

## Features

- Sorted job scheduling
- Min-heap-based machine selection
- Exact optimization
- Lower bound calculation
- Approximation ratio analysis
- Execution time measurement
- Machine utilization calculation
- Scheduling correctness validation
- Experimental algorithm comparison

## Mathematical Objective

Minimize the makespan:

$$
C_{\max} = \max_{1 \leq i \leq m} L_i
$$

Where:

- n: number of jobs
- m: number of machines
- L_i: total workload of machine i
- C_max: maximum completion time

## Approximation Guarantees

| Algorithm | Approximation bound |
|-----------|---------------------|
| LS | 2 - 1/m |
| LPT | 4/3 - 1/(3m) |
| SPT | 2 - 1/m |
| Branch and Bound | 1 (optimal) |

## Computational Complexity

| Algorithm | Time complexity |
|-----------|----------------|
| LS | O(m + n log m) |
| LPT | O(m + n log n + n log m) |
| SPT | O(m + n log n + n log m) |
| Branch and Bound | Exponential |

## Installation and Execution

### Requirements

- Python 3.10 or higher
- Visual Studio Code (optional)

The core implementation uses Python standard libraries.

### Run the program

```bash
python Makespan.py
```

## Example

Input:

```python
jobs = [90, 80, 70, 60, 50, 40]
m = 3
```

LPT scheduling result:

| Machine | Assigned jobs | Workload |
|---------|---------------|----------|
| GPU 1 | 90, 40 | 130 |
| GPU 2 | 80, 50 | 130 |
| GPU 3 | 70, 60 | 130 |

Output:

```text
Makespan: 130
Optimal makespan: 130
Approximation ratio: 1.0
Machine utilization: 100%
Valid schedule: True
```

## Experimental Results

| Test case | Machines | LS | LPT | SPT | OPT |
|-----------|----------|----|-----|-----|-----|
| Balanced GPU jobs | 3 | 130 | 130 | 150 | 130 |
| Unbalanced jobs | 2 | 6 | 4 | 6 | 4 |
| LPT worst case | 2 | 7 | 7 | 7 | 6 |
| More machines than jobs | 5 | 5 | 5 | 5 | 5 |
| Single machine | 1 | 13 | 13 | 13 | 13 |

The test data is synthetic and reproducible.

## AI-Oriented Applications

- GPU workload scheduling
- Parallel neural network training
- Hyperparameter optimization
- Distributed machine learning
- Batch inference
- Intelligent resource allocation

## Future Improvements

- Local search optimization
- Heterogeneous machine scheduling
- Dynamic job scheduling
- Reinforcement learning-based scheduling
- Interactive Gantt chart visualization

## References

1. Graham, R. L. (1966).
   Bounds for Certain Multiprocessing Anomalies.

2. Graham, R. L. (1969).
   Bounds on Multiprocessing Timing Anomalies.

## Academic Information

- **University:** Université Française en Arménie (UFAR)
- **Program:** Master 1 – Artificial Intelligence
- **Course:** Advanced Algorithmics
- **Supervisor:** Mamikon Mirzoyan
- **Author:** Gor Barkhudaryan
- **Academic year:** 2026–2027
