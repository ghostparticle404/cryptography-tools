# Study Guide: Modular Multiplicative Inverses

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [modular_inverse.py](modular_inverse.py)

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

By the end, you should be able to explain modular multiplicative inverses, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

An inverse is a residue that multiplies with a given integer to produce 1 modulo n.

---

## 3. Notation and pronunciation

`ax ≡ 1 mod n; a^(-1) mod n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Bézout's identity gives ax+ny=1 exactly when gcd(a,n)=1. For 7 and 120, 7×103=721=6×120+1.

---

## 5. Recognizing the problem

Use when a challenge gives a multiplier and modulus and asks to undo multiplication, including textbook RSA exponent calculations.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/modular_inverse.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
7
120
```

Expected interpretation: Inverse: 103; Verification: 1

Observed output from the packaged script:

```text
MODULAR INVERSE | GhostParticle404
Enter a: Enter n: Inverse: 103
Verification: 1
```

---

## 8. Inside the Python implementation

The [source code](modular_inverse.py) uses these imports:

```python
from math import gcd
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Find modular multiplicative inverse. Educational use only. Author: GhostParticle404."""
from math import gcd

def main():
    print("MODULAR INVERSE | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        n = int(input("Enter n: "))
        if n < 2 or gcd(a,n) != 1: raise ValueError("No inverse for these inputs")
        x = pow(a,-1,n)
        print("Inverse:", x)
        print("Verification:", a*x % n)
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

Why does 6 have no inverse modulo 15? → GCD is 3.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

No inverse exists when the GCD is not 1; n must be at least 2.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
