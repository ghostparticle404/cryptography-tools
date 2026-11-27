# Study Guide: Shared Prime Detection

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [shared_prime_detector.py](shared_prime_detector.py)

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

By the end, you should be able to explain shared prime detection, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Two moduli generated with a reused prime share a nontrivial divisor.

---

## 3. Notation and pronunciation

`n1=pq; n2=pr; gcd(n1,n2)=p when q,r are distinct primes`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For 143=11×13 and 187=11×17, Euclid's algorithm returns 11. Dividing each modulus by 11 gives its cofactor.

---

## 5. Recognizing the problem

Use when an authorized lab supplies two moduli and suggests repeated prime selection.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/factorization/shared_prime_detector.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
143
187
```

Expected interpretation: GCD: 11; Shared factor and cofactors: 11 13 17

Observed output from the packaged script:

```text
First modulus: Second modulus: GCD: 11
Shared factor and cofactors: 11 13 17
```

---

## 8. Inside the Python implementation

The [source code](shared_prime_detector.py) uses these imports:

```python
from math import gcd
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Compare two moduli for a nontrivial common divisor | GhostParticle404. Educational use."""
from math import gcd

def main():
    a,b=int(input('First modulus: ')),int(input('Second modulus: '))
    if min(a,b)<2: raise ValueError('Moduli must exceed one')
    g=gcd(a,b)
    print('GCD:',g)
    if 1<g<min(a,b): print('Shared factor and cofactors:',g,a//g,b//g)
    else: print('No proper shared factor of both moduli established')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Verify both products independently.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Only compares two inputs; requires a proper divisor of both; does not prove the divisor prime or scan external keys.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
