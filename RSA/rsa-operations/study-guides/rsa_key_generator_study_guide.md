# Study Guide: Textbook RSA Key Parameters

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [rsa_key_generator.py](rsa_key_generator.py)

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

By the end, you should be able to explain textbook rsa key parameters, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

RSA links two exponents through modular inversion using secret prime factors.

---

## 3. Notation and pronunciation

`n=pq; φ(n)=(p−1)(q−1); ed≡1 mod φ(n)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

With p=53, q=61, n=3233 and φ=3120. Since gcd(17,3120)=1, the inverse is 2753. λ=lcm(52,60)=780.

---

## 5. Recognizing the problem

Use when a lab supplies primes and a public exponent and asks for textbook key parameters.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/rsa-operations/rsa_key_generator.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
53
61
17
```

Expected interpretation: n: 3233; Totient: 3120; Carmichael: 780; d: 2753

Observed output from the packaged script:

```text
RSA KEY GENERATOR | GhostParticle404
Enter p: Enter q: Enter e: n: 3233
Totient: 3120
Carmichael: 780
d: 2753
```

---

## 8. Inside the Python implementation

The [source code](rsa_key_generator.py) uses these imports:

```python
from sympy import isprime
from math import gcd,lcm
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Construct textbook RSA parameters from supplied primes. Educational use only. Author: GhostParticle404."""
from sympy import isprime
from math import gcd,lcm

def main():
    print("RSA KEY GENERATOR | GhostParticle404")
    try:
        p = int(input("Enter p: "))
        q = int(input("Enter q: "))
        e = int(input("Enter e: "))
        if p == q or min(p,q) <= 2 or not all(isprime(x) for x in (p,q)): raise ValueError("Use distinct odd primes")
        n = p*q
        phi = (p-1)*(q-1)
        if not 1 < e < phi or gcd(e,phi) != 1: raise ValueError("Invalid public exponent")
        print("n:", n)
        print("Totient:", phi)
        print("Carmichael:", lcm(p-1,q-1))
        print("d:", pow(e,-1,phi))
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

Verify 17×2753 mod 3120=1.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Requires supplied distinct odd primes; does not generate random primes, export keys or implement secure padding.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
