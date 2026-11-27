# Study Guide: Single-Byte XOR Analysis

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [single_byte_xor.py](single_byte_xor.py)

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

By the end, you should be able to explain single-byte xor analysis, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

A one-byte key has only 256 possibilities, so every candidate can be evaluated.

---

## 3. Notation and pronunciation

`P_i=C_i⊕k; k ranges from 0 to 255`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

The tool applies each candidate key to all bytes, rewards common English letters and spaces, and penalizes nonprintable bytes. It displays the ten highest-scoring candidates.

---

## 5. Recognizing the problem

Use for toy ciphertext known to use one repeated byte, then inspect candidate readability.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python XOR/single_byte_xor.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
29242d2d2e
```

Expected interpretation: Candidate key 41 hex yields b'hello' (ranking may vary)

Observed output from the packaged script:

```text
Ciphertext hex: 48 b'aleef'
4c b'ehaab'
68 b'ALEEF'
6c b'EHAAB'
0d b'$)  #'
40 b'idmmn'
41 b'hello'
42 b'kfool'
43 b'jgnnm'
44 b'm`iij'
```

---

## 8. Inside the Python implementation

The [source code](single_byte_xor.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Rank all single-byte XOR candidates by printable English heuristic | GhostParticle404. Educational use."""
def main():
    data=bytes.fromhex(input('Ciphertext hex: '))
    def score(b): return sum(3 if x in b' etaoinETAOIN' else 1 if 32<=x<127 else -8 for x in b)
    candidates=[(k,bytes(x^k for x in data)) for k in range(256)]
    for k,b in sorted(candidates,key=lambda t:score(t[1]),reverse=True)[:10]: print(f'{k:02x}',repr(b))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Verify the candidate by XORing hello with 41 hex.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Heuristic is English-biased and unreliable for short or binary messages; not a general cipher breaker.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
