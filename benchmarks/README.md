# Factorization Benchmarks

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Category:** Algorithm Performance and Experimental Computer Science

Compare three bounded integer factorization algorithms using identical inputs. Learn to measure performance, verify results, and select algorithms based on evidence rather than assumptions.

## Table of Contents

1. [Overview](#1-overview)
2. [Study Guide](#2-study-guide)
3. [Setup and Execution](#3-setup-and-execution)
4. [Benchmark Dataset](#4-benchmark-dataset)
5. [Understanding Results](#5-understanding-results)
6. [Experimental Method](#6-experimental-method)
7. [Benchmarking Report Template](#7-benchmarking-report-template)
8. [Limitations](#8-limitations)
9. [Related Resources](#9-related-resources)

## 1. Overview

[Factorization Benchmark](./factorization_benchmark.py) imports the three factorization implementations from `RSA/factorization/` and measures each function call using Python's `time.perf_counter()`.

| Algorithm | Default search configuration | Particularly useful when |
|---|---|---|
| Fermat | 100,000 candidate iterations | Factors are close together |
| Pollard's rho | Up to 8 attempts, each with 100,000 iterations; seed 42 | A relatively small factor exists |
| Pollard's p − 1 | Bases 2, 3, 5, 7; bound 1,000 | A prime factor has a suitably smooth p − 1 |

These limits are not equivalent amounts of computational work or wall-clock time.

## 2. Study Guide

[Factorization Benchmark Study Guide](./factorization_benchmark_study_guide.md) explains computational complexity, timing, statistics, fair comparisons and reproducibility.

## 3. Setup and Execution

Download or clone the complete repository. From its root, create a virtual environment if needed:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, use `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1` instead. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

The benchmark and its three imported algorithms use only the Python standard library; installing the master requirements is useful for the rest of the toolkit but not necessary for this benchmark alone.

```bash
python benchmarks/factorization_benchmark.py
```

The script runs automatically; no interactive input is required. Keep the RSA factorization directory in its expected location.

## 4. Benchmark Dataset

| Modulus | Expected prime factors | Bit length |
|---:|---|---:|
| 299 | 13 × 23 | 9 |
| 8051 | 83 × 97 | 13 |
| 10403 | 101 × 103 | 14 |
| 1000036000099 | 1000003 × 1000033 | 40 |

The current script runs each algorithm once per modulus, producing 12 observations. It does not accept custom inputs interactively.

## 5. Understanding Results

Each line contains the modulus, algorithm name, returned factor pair (or `None`), and elapsed seconds. Example from a development run:

```text
10403 fermat_factorization (101, 103) 0.000001s
10403 pollard_rho (103, 101) 0.000012s
10403 pollard_p_minus_1 (101, 103) 0.000003s
```

Factor order does not matter. Verify that both factors are greater than 1 and their product equals the modulus. A returned factor may itself be composite. `None` means the configured search did not return a factor, not that the number is prime or secure.

One second equals 1,000 milliseconds or 1,000,000 microseconds. The displayed time is rounded to six decimal places; a displayed zero need not mean zero work.

## 6. Experimental Method

1. Record the hardware, operating system, Python version and repository commit.
2. Run the unchanged benchmark once as a warm-up.
3. Repeat at least 10 times under similar conditions, recording all results.
4. Verify returned factors independently and count successful runs.
5. Compare median elapsed time among successful runs for each algorithm and input. Report failures separately.
6. Explain how factor size, distance and p − 1 structure may influence results.
7. Document limitations and propose a follow-up experiment.

The script does not automate repetitions, calculate statistics, verify factors or export CSV. These are manual investigation steps. To save a run in a text file, use `python benchmarks/factorization_benchmark.py > benchmark_run_01.txt`.

## 7. Benchmarking Report Template

Copy the following template into your own Markdown notes. Use one raw-results row per algorithm, modulus and trial.

```markdown
# Factorization Benchmark Report

## Research question and hypothesis
Question:
Hypothesis:
Reasoning:

## Environment
Date/time:
Researcher:
Repository commit:
CPU / RAM:
Operating system:
Python version:
Background workload / power mode:

## Experimental design
Algorithms and search limits:
Dataset and known factors:
Number of repetitions:
Warm-up procedure:
Timing method and units:
Success criterion: 1 < factor < n and factor pair multiplies to n
Controlled variables:

## Raw observations
| Trial | n | Algorithm | Returned factors | Verified? | Elapsed seconds | Notes |
|---|---|---|---|---|---|---|
| 1 | | | | | | |

## Summary (one row per modulus and algorithm)
| n | Algorithm | Successes / trials | Median successful time (s) | Min (s) | Max (s) |
|---|---|---|---|---|---|
| | | | | | |

## Analysis
Which algorithm was fastest for each input?
Which algorithms failed, if any?
How might the factor structure explain the observations?
Was the hypothesis supported?

## Limitations and uncertainty
Timing resolution:
Background workload:
Search limits and random seed:
Dataset representativeness:

## Conclusion and next experiment
Conclusion:
Proposed follow-up:
```

## 8. Limitations

The benchmark measures elapsed time, not memory use or asymptotic complexity. Its fixed seed makes rho's search reproducible for a given implementation and input, but does not explore variability across seeds. Small timing differences may be noise. The four small examples do not represent RSA-2048 security. A failed search is not proof of security. Use only authorized educational data.

## 9. Related Resources

- [RSA Factorization](../RSA/factorization/README.md)
- [Fermat Study Guide](../RSA/factorization/study-guides/fermat_factorization_study_guide.md)
- [Pollard's Rho Study Guide](../RSA/factorization/study-guides/pollard_rho_study_guide.md)
- [Pollard's p − 1 Study Guide](../RSA/factorization/study-guides/pollard_p_minus_1_study_guide.md)
- [Practice with These Tools](../practice-with-these-tools/README.md)
- [Python timing documentation](https://docs.python.org/3/library/time.html#time.perf_counter)

[Return to Cryptography Tools](../README.md)

© 2026 GhostParticle404
