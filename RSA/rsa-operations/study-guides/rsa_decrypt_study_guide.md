# Study Guide: Textbook RSA Decryption

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [rsa_decrypt.py](rsa_decrypt.py)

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

By the end, you should be able to explain textbook rsa decryption, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The private operation reverses textbook RSA for valid key parameters.

---

## 3. Notation and pronunciation

`m=c^d mod n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

For c=2790, d=2753 and n=3233, modular exponentiation returns 65. The exponent relation makes the public and private operations inverses.

---

## 5. Recognizing the problem

Use when a lab already supplies a valid private exponent and ciphertext.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/rsa-operations/rsa_decrypt.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
2790
2753
3233
```

Expected interpretation: Plaintext integer: 65

Observed output from the packaged script:

```text
RSA DECRYPT | GhostParticle404
Enter c: Enter d: Enter n: Plaintext integer: 65
```

---

## 8. Inside the Python implementation

The [source code](rsa_decrypt.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Decrypt an integer with textbook RSA. Educational use only. Author: GhostParticle404."""


def main():
    print("RSA DECRYPT | GhostParticle404")
    try:
        c = int(input("Enter c: "))
        d = int(input("Enter d: "))
        n = int(input("Enter n: "))
        if n < 2 or d < 1 or not 0 <= c < n: raise ValueError("Invalid RSA inputs")
        print("Plaintext integer:", pow(c,d,n))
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

Re-encrypt 65 with e=17 to check 2790.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

No padding decoding or text conversion; the tool does not recover d or validate the key pair.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
