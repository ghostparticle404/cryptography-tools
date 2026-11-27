# Study Guide: Prime Factorization

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [prime_factorization.py](prime_factorization.py)

## Table of Contents

1. [Learning objectives](#1-learning-objectives)
2. [Core concept](#2-core-concept)
3. [Notation and pronunciation](#3-notation-and-pronunciation)
4. [Mathematical reasoning](#4-mathematical-reasoning)
5. [Recognizing the problem](#5-recognizing-the-problem)
6. [Setup and execution](#6-setup-and-execution)
7. [Worked example](#7-worked-example)
8. [Inside the Python implementation](#8-inside-the-python-implementation)
9. [Verification and common mistakes](#9-verification-and-common-mistakes)
10. [Limitations](#10-limitations)
11. [Continue learning](#11-continue-learning)

## 1. Learning objectives

By the end, you should be able to explain prime factorization, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Every integer greater than one has a unique prime factorization up to ordering.

---

## 3. Notation and pronunciation

`n = product of p^k; k is multiplicity`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Repeated division removes each prime as many times as it divides n. A dictionary records the prime and its multiplicity. SymPy uses several search methods.

---

## 5. Recognizing the problem

Use for arbitrary composite integers, including repeated factors, rather than assuming two RSA primes.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/prime_factorization.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
360
```

Expected interpretation: Factors: {2: 3, 3: 2, 5: 1}

Observed output from the packaged script:

```text
PRIME FACTORIZATION | GhostParticle404
Enter n: Factors: {2: 3, 3: 2, 5: 1}
Complete (primality tests): True
```

---

## 8. Inside the Python implementation

The [source code](prime_factorization.py) uses these imports:

```python
from sympy import factorint, isprime
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Find prime factors. Educational use only. Author: GhostParticle404."""
from sympy import factorint, isprime

def main():
    print("PRIME FACTORIZATION | GhostParticle404")
    try:
        n = int(input("Enter n: "))
        if n < 2: raise ValueError("Enter n >= 2")
        f = factorint(n, limit=1000000)
        print("Factors:", f)
        print("Complete (primality tests):", all(isprime(p) for p in f))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

---

## 9. Verification and common mistakes

Reconstruct 360 from 2³ × 3² × 5.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

The search limit is not a timeout; a remaining composite may be returned. Check the completeness flag.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
