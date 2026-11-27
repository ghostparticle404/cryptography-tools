# Study Guide: Fermat Factorization

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [fermat_factorization.py](fermat_factorization.py)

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

By the end, you should be able to explain fermat factorization, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

An odd composite can be represented as a difference of squares.

---

## 3. Notation and pronunciation

`n=a²−b²=(a−b)(a+b)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For 10403, ceil(sqrt(n))=102. Then 102²−10403=1, a perfect square. The factors are 102−1 and 102+1.

---

## 5. Recognizing the problem

Choose for a toy modulus suspected to have close factors.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/factorization/fermat_factorization.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
10403
```

Expected interpretation: Factors or None: (101, 103)

Observed output from the packaged script:

```text
n: Factors or None: (101, 103)
```

---

## 8. Inside the Python implementation

The [source code](fermat_factorization.py) uses these imports:

```python
from math import isqrt
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Bounded Fermat factor search for close factors | GhostParticle404. Educational use."""
from math import isqrt

def factor(n,limit=100000):
    if n<4: return None
    if n%2==0: return 2,n//2
    a=isqrt(n)
    if a*a<n: a+=1
    for _ in range(limit):
        b=isqrt(a*a-n)
        if b*b==a*a-n:
            p,q=a-b,a+b
            return (p,q) if p>1 else None
        a+=1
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

Multiply 101×103 to verify.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

100000 iterations by default; factors may be composite; even inputs are handled separately.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
