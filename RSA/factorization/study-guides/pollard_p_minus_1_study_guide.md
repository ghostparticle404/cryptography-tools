# Study Guide: Pollard's p Minus One

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [pollard_p_minus_1.py](pollard_p_minus_1.py)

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

By the end, you should be able to explain pollard's p minus one, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Fermat's little theorem makes certain prime factors detectable when p−1 divides a chosen exponent.

---

## 3. Notation and pronunciation

`a^(p−1) ≡ 1 mod p; gcd(a^M−1,n)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

The script repeatedly raises the current residue to j, accumulating a factorial exponent M. If one factor divides a^M−1 but another does not, their GCD with n reveals a proper divisor.

---

## 5. Recognizing the problem

Use for toy composites with a factor whose p−1 has small prime-power divisors.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/factorization/pollard_p_minus_1.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
299
```

Expected interpretation: Factors 13 and 23 (order may vary)

Observed output from the packaged script:

```text
n: Factors or None: (13, 23)
```

---

## 8. Inside the Python implementation

The [source code](pollard_p_minus_1.py) uses these imports:

```python
from math import gcd
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Bounded Pollard p minus one stage-one search | GhostParticle404. Educational use."""
from math import gcd

def factor(n,bound=1000):
    if n<4: return None
    for base in (2,3,5,7):
        a=base%n
        for j in range(2,bound+1):
            a=pow(a,j,n); d=gcd(a-1,n)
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

Verify 13×23=299 and note 13−1=12.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Four bases and bound 1000; a GCD equal to n triggers a restart; returned factors may be composite.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
