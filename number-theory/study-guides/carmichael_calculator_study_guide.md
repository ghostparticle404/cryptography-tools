# Study Guide: Carmichael's Function

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [carmichael_calculator.py](carmichael_calculator.py)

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

By the end, you should be able to explain carmichael's function, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The Carmichael function is the smallest positive exponent that sends every invertible residue to 1.

---

## 3. Notation and pronunciation

`λ(n), lambda of n; a^λ(n) ≡ 1 mod n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Combine prime-power exponents with LCM. For odd primes use (p−1)p^(k−1); for 2^k with k≥3 use 2^(k−2). For 24=8×3, both component exponents are 2.

---

## 5. Recognizing the problem

Use to study the RSA private exponent relationship or universal modular periods.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/carmichael_calculator.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
24
```

Expected interpretation: Carmichael: 2

Observed output from the packaged script:

```text
CARMICHAEL CALCULATOR | GhostParticle404
Enter n: Carmichael: 2
```

---

## 8. Inside the Python implementation

The [source code](carmichael_calculator.py) uses these imports:

```python
from sympy import factorint, isprime
from math import lcm
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Compute Carmichael function. Educational use only. Author: GhostParticle404."""
from sympy import factorint, isprime
from math import lcm

def main():
    print("CARMICHAEL CALCULATOR | GhostParticle404")
    try:
        n = int(input("Enter n: "))
        if n < 2: raise ValueError("Enter n >= 2")
        f = factorint(n, limit=1000000)
        if not all(isprime(p) for p in f): raise ValueError("Incomplete factorization")
        values = [2**(k-2) if p == 2 and k >= 3 else (p-1)*p**(k-1) for p,k in f.items()]
        print("Carmichael:", lcm(*map(int,values)))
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

Compare φ(24)=8 and λ(24)=2.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Requires complete factorization; λ(n) is not necessarily the order of every individual element.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
