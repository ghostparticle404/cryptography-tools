# Study Guide: Extended Euclidean Algorithm

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [extended_euclidean.py](extended_euclidean.py)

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

By the end, you should be able to explain extended euclidean algorithm, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The extended algorithm finds the GCD and coefficients expressing it as a linear combination.

---

## 3. Notation and pronunciation

`ax+by=gcd(a,b); Bézout coefficients (bay-ZOO)`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Euclid gives 30=1×18+12 and 18=1×12+6. Substitute backward: 6=18−12=2×18−30, so x=−1 and y=2.

---

## 5. Recognizing the problem

Use when you need an explanation of a modular inverse or a linear Diophantine identity.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python number-theory/extended_euclidean.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
30
18
```

Expected interpretation: gcd=6, x=-1, y=2; verification=6

Observed output from the packaged script:

```text
a: b: gcd=6, x=-1, y=2; verification=6
```

---

## 8. Inside the Python implementation

The [source code](extended_euclidean.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Find gcd and Bezout coefficients | GhostParticle404. Educational use."""
def egcd(a,b):
    if b == 0: return abs(a), (1 if a >= 0 else -1), 0
    g,x,y = egcd(b,a%b)
    return g,y,x-(a//b)*y

def main():
    a,b = int(input('a: ')),int(input('b: '))
    g,x,y=egcd(a,b)
    print(f'gcd={g}, x={x}, y={y}; verification={a*x+b*y}')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Verify −30+36=6.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Coefficients are not unique; recursive implementation may hit recursion limits on extreme inputs.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
