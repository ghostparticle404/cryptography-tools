# Diffie–Hellman Key Exchange

**Author:** GhostParticle404 | **Version:** 1.1 | **Level:** Beginner

Calculate individual public keys or shared secrets without supplying unrelated inputs, or demonstrate a complete educational exchange.

## Table of contents

1. [Setup](#1-setup)
2. [Operating modes](#2-operating-modes)
3. [Worked example](#3-worked-example)
4. [Testing](#4-testing)
5. [Limitations and resources](#5-limitations-and-resources)

## 1. Setup

From the repository root, activate your virtual environment and run:

```bash
python -m pip install -r requirements.txt
python Diffie-Hellman/dh_exchange.py
```

See [virtual environments](../troubleshooting/Python_Virtual_Environments.md). The tool requires SymPy for primality checking.

## 2. Operating modes

| Mode | Inputs in order | Output |
|---|---|---|
| 1 | p, g, a | Alice public key A |
| 2 | p, g, b | Bob public key B |
| 3 | p, B, a | Alice shared key |
| 4 | p, A, b | Bob shared key |
| 5 | p, g, a, b | Both public and shared keys |
| 6 | None | Exit |

Each invocation performs one operation. Run the command again for another calculation. Version 1.1 adds a menu before the numerical inputs; older scripted inputs must be updated.

## 3. Worked example

Choose mode 1, then enter 29, 5, 12. The output includes `A = 7`. Mode 2 with 29, 5, 17 gives `B = 9`. Mode 3 with 29, 9, 12 gives 24; mode 4 with 29, 7, 17 also gives 24. Mode 5 verifies the complete exchange.

Read the [companion study guide](dh_exchange_study_guide.md) for formulas and explanations.

## 4. Testing

From the root, run:

```bash
python -m unittest discover -s tests -p 'test_diffie_hellman.py' -v
```

## 5. Limitations and resources

This is a toy calculator, not a secure key exchange implementation. It checks primality and basic input ranges but does not establish generator order, validate subgroup membership, authenticate peers, generate secure parameters, or derive encryption keys. Use only educational inputs. Very large inputs may be slow.

[Python pow documentation](https://docs.python.org/3/library/functions.html#pow) · [Study guide](dh_exchange_study_guide.md) · [Source](dh_exchange.py) · [Repository home](../README.md)

© 2026 GhostParticle404
