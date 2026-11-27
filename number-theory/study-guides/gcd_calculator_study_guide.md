# Study Guide: Greatest Common Divisor

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [gcd_calculator.py](gcd_calculator.py)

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

By the end, you should be able to explain greatest common divisor, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The GCD is the largest positive common divisor of two integers, except gcd(0,0)=0 by convention.

---

## 3. Notation and pronunciation

`gcd(a,b) = gcd(b,a mod b)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Euclid's algorithm preserves common divisors when a is replaced by its remainder. For 48 and 18, remainders are 12, 6, 0, so the last nonzero remainder is 6.

---

## 5. Recognizing the problem

Check whether an inverse exists or whether two educational RSA moduli share a divisor.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/gcd_calculator.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
48
18
```

Expected interpretation: GCD: 6; Coprime: False

Observed output from the packaged script:

```text
GCD CALCULATOR | GhostParticle404
Enter a: Enter b: GCD: 6
Coprime: False
```

---

## 8. Inside the Python implementation

The [source code](gcd_calculator.py) uses these imports:

```python
from math import gcd
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Find common divisors and test coprimality. Educational use only. Author: GhostParticle404."""
from math import gcd

def main():
    print("GCD CALCULATOR | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        g = gcd(a,b)
        print("GCD:", g)
        print("Coprime:", g == 1)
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

Why are 8 and 15 coprime? → GCD is 1.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

A common divisor is not necessarily prime; gcd=1 does not prove either input prime.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
