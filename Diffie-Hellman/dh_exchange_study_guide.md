# Study Guide: Diffie–Hellman Key Exchange

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [dh_exchange.py](dh_exchange.py)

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

By the end, you should be able to explain diffie–hellman key exchange, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Two parties can compute the same modular power using their own secret and the other party's public value.

---

## 3. Notation and pronunciation

`A=g^a mod p; B=g^b mod p; S=g^(ab) mod p`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For p=23,g=5,a=6,b=15, public values are 8 and 19. Raising 19 to 6 or 8 to 15 modulo 23 gives 2 because exponent multiplication commutes.

---

## 5. Recognizing the problem

Use to understand a key exchange when both toy secret exponents are provided.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python Diffie-Hellman/dh_exchange.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
23
5
6
15
```

Expected interpretation: Public values: 8 19; Shared values: 2 2

Observed output from the packaged script:

```text
Prime p: Base g: Alice secret: Bob secret: Public values: 8 19
Shared values: 2 2
```

---

## 8. Inside the Python implementation

The [source code](dh_exchange.py) uses these imports:

```python
from sympy import isprime
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Toy Diffie-Hellman exchange with supplied private exponents | GhostParticle404. Educational use."""
from sympy import isprime

def main():
    p,g,a,b=[int(input(s+': ')) for s in ('Prime p','Base g','Alice secret','Bob secret')]
    if not isprime(p) or not 1<g<p or min(a,b)<1: raise ValueError('Invalid toy parameters')
    A,B=pow(g,a,p),pow(g,b,p)
    print('Public values:',A,B)
    print('Shared values:',pow(B,a,p),pow(A,b,p))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Check both shared values agree.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Does not recover unknown secrets, authenticate peers, validate subgroup order or derive session keys.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
