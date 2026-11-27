# Study Guide: Integer Roots

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [integer_root.py](integer_root.py)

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

By the end, you should be able to explain integer roots, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The floor kth root is the largest integer r with r^k≤n.

---

## 3. Notation and pronunciation

`r = floor(n^(1/k)); exact if r^k=n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Integer arithmetic avoids floating-point rounding. For 30 and degree 3, 3³=27≤30<64=4³, so the floor root is 3.

---

## 5. Recognizing the problem

Use to distinguish exact powers from approximate roots in mathematical puzzles.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/integer_root.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
30
3
```

Expected interpretation: Root, exact: (3, False)

Observed output from the packaged script:

```text
Nonnegative integer: Root degree: Root, exact: (3, False)
```

---

## 8. Inside the Python implementation

The [source code](integer_root.py) uses these imports:

```python
from sympy import integer_nthroot
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Find floor integer root and exactness | GhostParticle404. Educational use."""
from sympy import integer_nthroot

def main():
    n,k=int(input('Nonnegative integer: ')),int(input('Root degree: '))
    if n<0 or k<1: raise ValueError('Require n >= 0 and degree >= 1')
    print('Root, exact:',integer_nthroot(n,k))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

What is the exact cube root of 125? → 5.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Nonnegative n and positive degree only; an exact root does not establish the origin of a value.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
