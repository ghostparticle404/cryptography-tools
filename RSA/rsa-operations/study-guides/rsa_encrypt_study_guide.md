# Study Guide: Textbook RSA Encryption

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [rsa_encrypt.py](rsa_encrypt.py)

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

By the end, you should be able to explain textbook rsa encryption, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

The public operation maps an integer message to a ciphertext residue.

---

## 3. Notation and pronunciation

`c=m^e mod n`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

With m=65, e=17 and n=3233, modular exponentiation gives 2790. Repeating the same input gives the same ciphertext, illustrating determinism.

---

## 5. Recognizing the problem

Use to reproduce an educational encryption example or verify a recovered message.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

```bash
python RSA/rsa-operations/rsa_encrypt.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
65
17
3233
```

Expected interpretation: Ciphertext: 2790

Observed output from the packaged script:

```text
RSA ENCRYPT | GhostParticle404
Enter m: Enter e: Enter n: Ciphertext: 2790
```

---

## 8. Inside the Python implementation

The [source code](rsa_encrypt.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
#!/usr/bin/env python3
"""Encrypt an integer with textbook RSA. Educational use only. Author: GhostParticle404."""


def main():
    print("RSA ENCRYPT | GhostParticle404")
    try:
        m = int(input("Enter m: "))
        e = int(input("Enter e: "))
        n = int(input("Enter n: "))
        if n < 2 or e < 1 or not 0 <= m < n: raise ValueError("Invalid RSA inputs")
        print("Ciphertext:", pow(m,e,n))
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

Why must m be below n? → The operation acts on residues modulo n.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

No OAEP, no text encoding, no key validity proof; never use for real confidentiality.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../../practice-with-these-tools/README.md) · [RSA mathematical foundations](../rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
