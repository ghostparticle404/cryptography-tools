# Study Guide: Pollard's Rho Factorization

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [pollard_rho.py](pollard_rho.py)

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

By the end, you should be able to explain pollard's rho factorization, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

A modular sequence can collide modulo a hidden factor before colliding modulo the full integer.

---

## 3. Notation and pronunciation

`f(x)=(x²+c) mod n; d=gcd(abs(x−y),n)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

The implementation advances one sequence once and another twice, then checks the GCD of their difference with n. A proper divisor splits n; a full collision triggers a restart.

---

## 5. Recognizing the problem

Use on small educational composites when trial division is inconvenient.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/factorization/pollard_rho.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
8051
```

Expected interpretation: Factors 83 and 97 (order may vary)

Observed output from the packaged script:

```text
n: Factors or None: (97, 83)
```

---

## 8. Inside the Python implementation

The [source code](pollard_rho.py) uses these imports:

```python
from math import gcd
from random import Random
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Bounded Pollard rho factor search | GhostParticle404. Educational use."""
from math import gcd
from random import Random

def factor(n,limit=100000):
    if n<4: return None
    if n%2==0: return 2,n//2
    rng=Random(42)
    for _ in range(8):
        x=y=rng.randrange(2,n); c=rng.randrange(1,n)
        for _ in range(limit):
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n
            d=gcd(abs(x-y),n)
            if 1<d<n: return d,n//d
            if d==n: break
    return None

def main():
    print('Factors or None:',factor(int(input('n: '))))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Verify 83×97=8051.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Eight seeded attempts of up to 100000 steps; deterministic seed for repeatability, not cryptographic randomness; no guaranteed success or primality.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
