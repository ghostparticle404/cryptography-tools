# Factorization Benchmark Study Guide

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [factorization_benchmark.py](./factorization_benchmark.py)

## Table of Contents

1. [Learning Objectives](#1-learning-objectives)
2. [What Is Benchmarking?](#2-what-is-benchmarking)
3. [Notation and Pronunciation](#3-notation-and-pronunciation)
4. [Computational Complexity](#4-computational-complexity)
5. [Factorization Algorithms](#5-factorization-algorithms)
6. [Inside the Python Benchmark](#6-inside-the-python-benchmark)
7. [Worked Example](#7-worked-example)
8. [Statistics and Timing](#8-statistics-and-timing)
9. [Designing a Fair Experiment](#9-designing-a-fair-experiment)
10. [Interpreting Results](#10-interpreting-results)
11. [CTF Applications](#11-ctf-applications)
12. [Limitations and Common Mistakes](#12-limitations-and-common-mistakes)
13. [Further Reading](#13-further-reading)

## 1. Learning Objectives

Understand elapsed time, input size, algorithmic complexity, factor structure, repeatability, descriptive statistics and the difference between a successful factor search and a security conclusion.

## 2. What Is Benchmarking?

Benchmarking is measuring performance under specified conditions. Imagine timing three people solving the same puzzle. A fair comparison gives them the same puzzle, records whether each solves it, and measures the time taken. One puzzle does not establish who is fastest at every puzzle.

In this repository, the puzzle is integer factorization: given n, find nontrivial integers p and q such that n = pq. A benchmark measures the search rather than simply reporting the answer.

## 3. Notation and Pronunciation

| Symbol | Read aloud | Meaning |
|---|---|---|
| n | en | Integer to factor |
| p, q | pee, cue | Factors (prime when specified) |
| √n | square root of n | Square root |
| log₂ n | log base two of n | Binary logarithm |
| O(f(k)) | big O of f of k | Asymptotic upper bound |
| Δt | delta t | Elapsed time |
| μs | microseconds | Millionths of a second |
| ms | milliseconds | Thousandths of a second |
| Σ | sigma, or sum | Summation |
| x̄ | x bar | Arithmetic mean |
| gcd(a,b) | G-C-D of a and b | Greatest common divisor |
| ≡ | is congruent to | Modular congruence |

Euler is pronounced OY-ler; Fermat approximately fer-MAH; rho is pronounced ROH. Pronunciations vary by language and region.

## 4. Computational Complexity

Complexity describes how resource requirements grow as inputs grow. Time complexity concerns computational work; space complexity concerns memory. Neither is identical to a stopwatch reading.

For an integer n, the input length in bits is:

$$k=\lfloor\log_2 n\rfloor+1$$

In Python, use `n.bit_length()` for positive n. The integer 10403 requires 14 bits. Doubling the bit length does not merely double the numerical value.

### Big O notation

| Growth | Name | Example intuition |
|---|---|---|
| O(1) | Constant | Fixed number of operations |
| O(log k) | Logarithmic | Repeated halving |
| O(k) | Linear | One pass over k items |
| O(k²) | Quadratic | All pairs of k items |
| O(2ᵏ) | Exponential | Enumerating k-bit strings |

Big O is an asymptotic upper bound, not an exact running time or necessarily a tight bound. Integer arithmetic itself becomes more expensive as operands grow.

Trial division can require testing candidates up to the square root of n. Counting candidate divisions gives an upper bound of O(√n), or O(2^(k/2)) in terms of bit length k. This is exponential in input length, before accounting for arithmetic cost. The three bounded algorithms in this toolkit are not trial division; this example illustrates why input representation matters.

## 5. Factorization Algorithms

### Fermat factorization

For odd n, search for a difference of squares:

$$n=a^2-b^2=(a-b)(a+b)$$

Start at the ceiling of the square root of n. If a² − n is a perfect square, the candidate factors are a − b and a + b. Otherwise increment a. For odd prime factors p and q, the target a is (p+q)/2. Close factors make that target close to the starting point. The implementation permits 100,000 iterations and handles even n separately.

### Pollard's rho

Generate a modular sequence using a function such as f(x) = (x²+c) mod n. Two iterates may coincide modulo an unknown factor before coinciding modulo n. Taking gcd of their difference and n can reveal a nontrivial divisor. The implementation uses a slow and fast iterator, eight attempts and a fixed random seed of 42. Under common random-map heuristics the expected number of iterations to find a prime factor p is on the order of √p, not a guaranteed bound.

### Pollard's p − 1

Fermat's little theorem implies that for a prime p and a base a not divisible by p, a^(p−1) is congruent to 1 modulo p. If p−1 divides a chosen exponent M, gcd(a^M−1,n) may reveal p. Smoothness means that an integer's prime factors are small. This implementation repeatedly raises the current residue to successive integers j from 2 through 1000, effectively accumulating factorial exponents, and checks the GCD at each step for four bases. It can fail if the exponent does not cover the needed factors or if the GCD becomes n.

### Choosing an algorithm

| Input characteristic | Relevant approach |
|---|---|
| Close odd factors | Fermat |
| Relatively small unknown factor | Pollard's rho |
| Suitable smooth p − 1 | Pollard's p − 1 |
| No known favorable structure | Compare bounded searches; do not assume success |

See the [factorization collection](../RSA/factorization/README.md) for individual study guides.

## 6. Inside the Python Benchmark

The current script adds the repository's `RSA/factorization` directory to Python's module search path, imports the three algorithms, and loops over four fixed moduli. The timing pattern is:

```python
start = time.perf_counter()
result = module.factor(n)
elapsed = time.perf_counter() - start
```

`perf_counter()` provides a monotonic performance clock suitable for elapsed-time measurements. Its absolute value is not a calendar timestamp. Subtracting two readings gives elapsed seconds, including time when the process may be waiting or descheduled.

The benchmark times the factor function, not the imports or the subsequent printing. It displays elapsed seconds to six decimal places. It runs once per algorithm/input pair and does not compute summary statistics.

Run from the repository root:

```bash
python benchmarks/factorization_benchmark.py
```

## 7. Worked Example

Consider n = 10403. Fermat begins with a = 102 because 101² = 10201 and 102² = 10404. Then:

$$b^2=102^2-10403=1$$

Therefore b = 1, p = 101 and q = 103. The first candidate succeeds. Verify independently:

```python
assert 101 * 103 == 10403
```

A development run of the supplied benchmark produced:

| Algorithm | Returned factors | Elapsed seconds |
|---|---|---:|
| Fermat | 101, 103 | 0.000001 |
| Pollard's rho | 103, 101 | 0.000012 |
| Pollard's p − 1 | 101, 103 | 0.000003 |

These are single-run observations, not statistically reliable rankings. The factor pairs are mathematically equivalent regardless of order.

## 8. Statistics and Timing

Suppose five illustrative successful trials take 2, 3, 3, 4 and 18 microseconds. These are hypothetical data, not measured benchmark results.

The arithmetic mean is the sum divided by the count: 30/5 = 6 microseconds. The median is the middle sorted value: 3 microseconds. The minimum is 2, maximum 18 and range 16 microseconds. The large observation increases the mean more than the median.

```python
from statistics import mean, median, stdev
samples = [2, 3, 3, 4, 18]
print(mean(samples), median(samples), min(samples), max(samples))
print(stdev(samples))
```

Sample standard deviation measures spread around the mean and requires at least two observations. Report the number of trials and units with every statistic.

### Success rate

If an algorithm returns verified nontrivial factors in 8 of 10 trials, its observed success rate is 80%. Report successful-run timing separately from failures; do not treat a failed run as zero time. If there are no successes, successful-run median is undefined.

### Speedup

For comparable successful trials, speedup of B over A is time(A)/time(B). If A takes 20 microseconds and B takes 5, B is four times as fast in that comparison. Do not divide by a rounded zero or compare different inputs as if they were identical.

## 9. Designing a Fair Experiment

A research question might be: Does Fermat perform better on moduli with close factors? Form a hypothesis before measuring. Use identical inputs, software versions, hardware and workload conditions. Record search limits and seed. Repeat trials, consider alternating algorithm order in a future benchmark, and report variability. The existing script uses a fixed order and fixed seed; repetitions measure timing variation, not independent randomized search success.

For a follow-up dataset, compare 101 × 103 = 10403 with 11 × 947 = 10417. Both have similar magnitude but very different factor gaps. This second modulus is a proposed additional test, not part of the current benchmark. Adding it requires editing the dataset tuple in a local copy of the script. Preserve the original baseline and record changes.

Use the [benchmark report template](./README.md#7-benchmarking-report-template) to document your experiment. No practice exercises are embedded in this guide; the repository maintains a separate [practice library](../practice-with-these-tools/README.md).

## 10. Interpreting Results

A valid factor pair has product n and both factors greater than 1. A factor pair need not consist of primes. Use the [Prime Checker](../number-theory/prime_checker.py) or [Prime Factorization](../number-theory/prime_factorization.py) to investigate further. `None` means the search did not return a factor within its configured behavior. It is not proof of primality or security.

The current benchmark does not perform automatic verification or collect memory statistics. A fair report distinguishes observed results from theoretical explanations and avoids extrapolating from four small inputs to modern RSA key sizes.

## 11. CTF Applications

In authorized educational challenges, benchmarking helps develop intuition about which mathematical approach fits the available information. Close factors suggest Fermat; a small factor suggests rho; a suitable p−1 structure suggests Pollard's p−1. When both prime factors are already known, use RSA Breaker Mode 2 rather than performing a factor search. See [RSA Breaker](../RSA/rsa-breaker/README.md).

## 12. Limitations and Common Mistakes

| Mistake | Better approach |
|---|---|
| Equating one fast run with universal superiority | Compare multiple inputs and repeated trials |
| Confusing seconds and microseconds | Record units explicitly |
| Treating iteration limits as equal time budgets | Report each algorithm's actual configuration |
| Treating fixed-seed repetitions as independent random trials | Distinguish timing variation from search randomness |
| Inferring Big O from four observations | Use theoretical analysis and broader controlled experiments |
| Assuming every returned factor is prime | Verify multiplication and primality separately |
| Treating None as proof of security | Report an unsuccessful bounded search |
| Claiming small examples represent RSA-2048 | State dataset sizes and limits |

These tools are educational, not production cryptographic security assessments. Only investigate authorized data.

## 13. Further Reading

- [Python performance counter](https://docs.python.org/3/library/time.html#time.perf_counter)
- [Python statistics module](https://docs.python.org/3/library/statistics.html)
- [Python timeit module](https://docs.python.org/3/library/timeit.html)
- [RSA Mathematics Study Guide](../RSA/rsa-breaker/rsa_breaker_study_guide.md)
- [Benchmark README and report template](./README.md)

[Return to Cryptography Tools](../README.md)

© 2026 GhostParticle404
