# Study Guide: Chinese Remainder Theorem

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [chinese_remainder.py](chinese_remainder.py)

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

By the end, you should be able to explain chinese remainder theorem, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Pairwise coprime moduli allow simultaneous residues to be combined into one unique class modulo their product.

---

## 3. Notation and pronunciation

`x ≡ r_i mod m_i; M = product of m_i`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For residues 2 mod 3 and 3 mod 5, M=15. The partial products are 5 and 3; their inverses are 2 mod 3 and 2 mod 5. Sum 2×5×2+3×3×2=38, then reduce modulo 15.

---

## 5. Recognizing the problem

Use when a puzzle gives multiple congruences for the same unknown.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/chinese_remainder.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
2 3
3 5
```

Expected interpretation: Solution, combined modulus: (8, 15)

Observed output from the packaged script:

```text
Remainders, space separated: Moduli, space separated: Solution, combined modulus: (8, 15)
```

---

## 8. Inside the Python implementation

The [source code](chinese_remainder.py) uses these imports:

```python
from math import gcd,prod
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Solve congruences with pairwise coprime moduli | GhostParticle404. Educational use."""
from math import gcd,prod

def crt(residues, moduli):
    if not moduli or len(residues)!=len(moduli) or any(m<2 for m in moduli): raise ValueError('Invalid inputs')
    if any(gcd(a,b)!=1 for i,a in enumerate(moduli) for b in moduli[i+1:]): raise ValueError('Moduli must be pairwise coprime')
    M=prod(moduli)
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in zip(residues,moduli))%M,M

def main():
    a=list(map(int,input('Remainders, space separated: ').split()))
    m=list(map(int,input('Moduli, space separated: ').split()))
    print('Solution, combined modulus:',crt(a,m))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Check 8 mod 3=2 and 8 mod 5=3.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Only pairwise coprime moduli ≥2; generalized CRT is not implemented.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
