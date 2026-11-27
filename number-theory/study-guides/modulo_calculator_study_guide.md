# Study Guide: Modular Arithmetic

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [modulo_calculator.py](modulo_calculator.py)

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

By the end, you should be able to explain modular arithmetic, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Modulo returns the remainder after division by a positive modulus.

---

## 3. Notation and pronunciation

`a = qn + r, 0 ≤ r < n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For 47 divided by 6, quotient 7 leaves 5. Values differing by multiples of 6 belong to the same congruence class.

---

## 5. Recognizing the problem

Use when a challenge asks for a remainder, wraparound, or a residue.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/modulo_calculator.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
47
6
```

Expected interpretation: Remainder: 5

Observed output from the packaged script:

```text
MODULO CALCULATOR | GhostParticle404
Enter a: Enter n: Remainder: 5
```

---

## 8. Inside the Python implementation

The [source code](modulo_calculator.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Find remainder. Educational use only. Author: GhostParticle404."""


def main():
    print("MODULO CALCULATOR | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        n = int(input("Enter n: "))
        if n < 1: raise ValueError("Modulus must be positive")
        print("Remainder:", a % n)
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

What is -1 mod 26? → 25.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Requires positive modulus; Python returns a nonnegative remainder even for negative a.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
