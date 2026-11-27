# Study Guide: Exclusive OR and Repeating Keys

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [xor_bytes.py](xor_bytes.py)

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

By the end, you should be able to explain exclusive or and repeating keys, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

XOR produces 1 when two bits differ and 0 when they agree.

---

## 3. Notation and pronunciation

`a ⊕ b; read a XOR b; (a⊕b)⊕b=a`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Hex 41 is binary 01000001; XOR with 01 gives 01000000 (40 hex). Applying the same key again restores the original. The script repeats key bytes as needed.

---

## 5. Recognizing the problem

Use when a lab supplies hexadecimal data and a known XOR key.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python XOR/xor_bytes.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
4142
01
```

Expected interpretation: Hex: 4043

Observed output from the packaged script:

```text
Data hex: Key hex: Hex: 4043
Bytes: b'@C'
```

---

## 8. Inside the Python implementation

The [source code](xor_bytes.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Repeating-key XOR on hexadecimal bytes | GhostParticle404. Educational use."""
def main():
    data=bytes.fromhex(input('Data hex: ')); key=bytes.fromhex(input('Key hex: '))
    if not key: raise ValueError('Empty key')
    out=bytes(x^key[i%len(key)] for i,x in enumerate(data))
    print('Hex:',out.hex()); print('Bytes:',repr(out))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Run 4043 with key 01 to recover 4142.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Repeating-key XOR is not secure encryption; key must be nonempty; inputs are hex, not literal text.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
