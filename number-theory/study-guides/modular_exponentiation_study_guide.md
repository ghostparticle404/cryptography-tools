# Study Guide: Modular Exponentiation

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [modular_exponentiation.py](modular_exponentiation.py)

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

By the end, you should be able to explain modular exponentiation, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Compute a power while keeping intermediate residues small.

---

## 3. Notation and pronunciation

`b^e mod n; b to the power e modulo n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Repeated squaring uses the binary digits of the exponent. For 3^5 mod 7, 3²≡2, 3⁴≡4, and 3⁵≡12≡5.

---

## 5. Recognizing the problem

Use for public-key operations or any challenge involving large powers and remainders.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/modular_exponentiation.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
3
5
7
```

Expected interpretation: Result: 5

Observed output from the packaged script:

```text
MODULAR EXPONENTIATION | GhostParticle404
Enter base: Enter exponent: Enter modulus: Result: 5
```

---

## 8. Inside the Python implementation

The [source code](modular_exponentiation.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Compute modular power. Educational use only. Author: GhostParticle404."""


def main():
    print("MODULAR EXPONENTIATION | GhostParticle404")
    try:
        base = int(input("Enter base: "))
        exponent = int(input("Enter exponent: "))
        modulus = int(input("Enter modulus: "))
        if modulus < 1 or exponent < 0: raise ValueError("Use positive modulus and nonnegative exponent")
        print("Result:", pow(base,exponent,modulus))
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

Check 3^5=243 and 243 mod 7=5.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Requires nonnegative exponent and positive modulus; it does not solve discrete logarithms.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
