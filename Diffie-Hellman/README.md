
# Diffie-Hellman Key Exchange

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3  
**Category:** Public-Key Cryptography

An educational Python tool exploring the mathematical
foundations of Diffie-Hellman key exchange, modular
exponentiation, and shared secret generation.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Available Tools](#2-available-tools)
3. [Study Guide](#3-study-guide)
4. [Mathematical Foundations](#4-mathematical-foundations)
5. [Requirements](#5-requirements)
6. [Installation](#6-installation)
7. [Running the Tool](#7-running-the-tool)
8. [Worked Example](#8-worked-example)
9. [Understanding the Results](#9-understanding-the-results)
10. [CTF Applications](#10-ctf-applications)
11. [Practice with This Tool](#11-practice-with-this-tool)
12. [Related Tools](#12-related-tools)
13. [Limitations](#13-limitations)
14. [Troubleshooting](#14-troubleshooting)
15. [References](#15-references)
16. [Ethical Use](#16-ethical-use)

---

## 1. Overview

Diffie-Hellman is a cryptographic key exchange method
introduced by Whitfield Diffie and Martin Hellman in 1976.

It allows two parties to establish a shared secret
over a public communication channel without directly
transmitting that secret.

Unlike RSA encryption, Diffie-Hellman is primarily
a key agreement mechanism.

The accompanying Python tool demonstrates the mathematical
operations behind a simplified Diffie-Hellman exchange.

---

## 2. Available Tools

| Tool | Description |
|---|---|
| [Diffie-Hellman Exchange](./dh_exchange.py) | Calculate public values and a shared secret using supplied mathematical parameters and private exponents. |

### Required Inputs

| Variable | Description |
|---|---|
| p | Prime modulus |
| g | Public base or generator |
| a | Alice's private exponent |
| b | Bob's private exponent |

### Mathematical Results

- Alice's public value.
- Bob's public value.
- Shared secret calculated by Alice.
- Shared secret calculated by Bob.

The two shared secret calculations should produce
the same result.

---

## 3. Study Guide

**[Diffie-Hellman Key Exchange Study Guide](./dh_exchange_study_guide.md)**

Read the companion study guide to understand the
mathematical concepts behind the tool.

Topics relevant to this tool include:

- Prime numbers.
- Modular arithmetic.
- Modular exponentiation.
- Public and private values.
- Shared secret generation.
- The discrete logarithm problem.
- Cryptographic security assumptions.
- Limitations of simplified key exchange implementations.

No advanced cryptographic background is required.

---

## 4. Mathematical Foundations

Diffie-Hellman uses modular exponentiation to allow
two parties to independently calculate the same
shared secret.

### Public Parameters

Both parties agree on:

- A prime modulus p.
- A public base g.

### Private Exponents

Alice selects a private exponent a.

Bob selects a private exponent b.

These private values must remain secret in a real
key exchange.

### Alice's Public Value

$$A=g^a\bmod p$$

### Bob's Public Value

$$B=g^b\bmod p$$

Alice and Bob exchange their public values.

### Alice's Shared Secret

$$s_A=B^a\bmod p$$

### Bob's Shared Secret

$$s_B=A^b\bmod p$$

Both calculations produce the same mathematical result:

$$s_A=s_B=g^{ab}\bmod p$$

### Key Exchange Workflow

```mermaid
flowchart TD
    P["Public parameters: p and g"]
    P --> A["Alice selects private exponent a"]
    P --> B["Bob selects private exponent b"]
    A --> C["Alice calculates public value A"]
    B --> D["Bob calculates public value B"]
    C --> F["Bob receives A"]
    D --> E["Alice receives B"]
    A --> E
    B --> F
    E --> G["Alice calculates shared secret"]
    F --> H["Bob calculates shared secret"]
    G --> I["Matching shared secret"]
    H --> I
```

The shared secret is calculated independently rather
than transmitted directly.

---

## 5. Requirements

- Python 3.
- A terminal or command prompt.
- A local copy of the repository.

The repository uses a shared Python virtual environment
and centralized dependency configuration.

---

## 6. Installation

### Step 1: Download the Repository

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, download the repository as a ZIP file
from GitHub and extract it.

### Step 2: Create a Virtual Environment

#### macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For detailed instructions, see:

[Python Virtual Environments: A Beginner's Guide](../troubleshooting/Python_Virtual_Environments.md)

### Step 3: Install Dependencies

From the main repository directory:

```bash
python -m pip install -r requirements.txt
```

This installs the external dependencies required
by the complete cryptography toolkit.

If you have already configured the repository's
virtual environment, you do not need to recreate it.

---

## 7. Running the Tool

From the main cryptography-tools directory,
with the virtual environment activated, run:

```bash
python Diffie-Hellman/dh_exchange.py
```

Provide the requested mathematical parameters
and private exponents.

Use small numerical values while learning the
mathematical relationships.

---

## 8. Worked Example

Consider the following educational parameters:

| Variable | Value |
|---|---:|
| Prime modulus (p) | 23 |
| Public base (g) | 5 |
| Alice's private exponent (a) | 6 |
| Bob's private exponent (b) | 15 |

### Step 1: Calculate Alice's Public Value

$$A=5^6\bmod23$$

$$A=8$$

### Step 2: Calculate Bob's Public Value

$$B=5^{15}\bmod23$$

$$B=19$$

### Step 3: Calculate Alice's Shared Secret

$$s_A=19^6\bmod23$$

$$s_A=2$$

### Step 4: Calculate Bob's Shared Secret

$$s_B=8^{15}\bmod23$$

$$s_B=2$$

### Expected Mathematical Results

| Parameter | Result |
|---|---:|
| Alice's public value | 8 |
| Bob's public value | 19 |
| Alice's shared secret | 2 |
| Bob's shared secret | 2 |

Both parties independently calculate the same
shared secret.

### Independent Python Verification

```python
p = 23
g = 5
a = 6
b = 15

A = pow(g, a, p)
B = pow(g, b, p)

alice_secret = pow(B, a, p)
bob_secret = pow(A, b, p)

print("Alice's public value:", A)
print("Bob's public value:", B)
print("Alice's shared secret:", alice_secret)
print("Bob's shared secret:", bob_secret)
print("Secrets match:", alice_secret == bob_secret)
```

Expected output:

```text
Alice's public value: 8
Bob's public value: 19
Alice's shared secret: 2
Bob's shared secret: 2
Secrets match: True
```

---

## 9. Understanding the Results

| Variable | Meaning | Classification |
|---|---|---|
| p | Prime modulus | Public |
| g | Public base | Public |
| a | Alice's private exponent | Secret |
| b | Bob's private exponent | Secret |
| A | Alice's public value | Public |
| B | Bob's public value | Public |
| s | Shared secret | Secret |

The educational tool requests both private exponents
because it simulates both sides of the exchange.

In a real implementation, Alice and Bob would
each possess only their own private exponent.

### Why Does Diffie-Hellman Work?

Modular exponentiation allows both parties to
arrive at an equivalent mathematical expression.

$$B^a\bmod p=(g^b)^a\bmod p$$

$$A^b\bmod p=(g^a)^b\bmod p$$

Because multiplication of the exponents is commutative:

$$ab=ba$$

Both parties obtain the same shared secret.

### The Discrete Logarithm Problem

Calculating a public value from a known private
exponent is computationally efficient.

Recovering the private exponent from the public
value can be computationally difficult when secure
parameters are used.

This mathematical problem is known as the
discrete logarithm problem.

---

## 10. CTF Applications

Diffie-Hellman mathematics frequently appears
in cryptography challenges.

| Challenge characteristic | Relevant operation |
|---|---|
| Prime modulus, base, and private exponent provided | Modular exponentiation |
| Both private exponents provided | Complete Diffie-Hellman exchange |
| Peer public value and your private exponent provided | Shared secret calculation |
| Small public parameters | Investigation of weak parameter selection |
| Public value and unknown private exponent | Discrete logarithm problem |
| Shared secret used in another cryptographic operation | Further key derivation or challenge-specific analysis |

The accompanying Diffie-Hellman tool is particularly
useful when the private exponents are already known.

If only one private exponent and the other party's
public value are available, use the Modular
Exponentiation tool to calculate the shared secret.

The Diffie-Hellman tool does not independently
recover unknown private exponents.

---

## 11. Practice with This Tool

Apply the concepts through the repository's
guided practice exercises and CTF-style challenges.

### Recommended Practice Modules

- [Module 01: Prime Numbers](../practice-with-these-tools/01_Prime_Numbers.md)
- [Module 04: Modular Arithmetic](../practice-with-these-tools/04_Modular_Arithmetic.md)
- [Module 07: Modular Exponentiation](../practice-with-these-tools/07_Modular_Exponentiation.md)
- [Module 12: Advanced CTF Challenges](../practice-with-these-tools/12_Advanced_CTF_Challenges.md)

[Explore All Practice Modules](../practice-with-these-tools/README.md)

---

## 12. Related Tools

| Tool | Purpose |
|---|---|
| [Prime Checker](../number-theory/prime_checker.py) | Investigate whether an integer is prime. |
| [Modulo Calculator](../number-theory/modulo_calculator.py) | Calculate modular remainders. |
| [Modular Exponentiation](../number-theory/modular_exponentiation.py) | Calculate public values and shared secrets. |
| [GCD Calculator](../number-theory/gcd_calculator.py) | Investigate mathematical relationships between integers. |
| [Modular Inverse](../number-theory/modular_inverse.py) | Calculate modular multiplicative inverses. |
| [AES-GCM](../symmetric-cryptography/aes_gcm.py) | Explore authenticated symmetric encryption as a separate cryptographic operation. |

A raw Diffie-Hellman shared secret should not be
used directly as an AES key.

Real cryptographic protocols use appropriate
key derivation mechanisms.

---

## 13. Limitations

### Educational Implementation

The program demonstrates simplified Diffie-Hellman
mathematics.

It is not a complete secure communications protocol.

### Small Numerical Parameters

The worked examples deliberately use small integers.

These parameters are insecure for real-world
cryptographic applications.

### Authentication

Basic Diffie-Hellman does not authenticate the
communicating parties.

Without authentication, an exchange may be vulnerable
to man-in-the-middle attacks.

### Parameter Validation

The educational implementation does not provide
comprehensive cryptographic parameter validation,
including subgroup-order validation.

### Private Exponents

The program requires supplied private exponents.

It does not implement a general discrete logarithm
solver or automatically recover unknown private values.

### Key Derivation

The program demonstrates shared secret calculation.

It does not implement a complete cryptographic
key derivation or session-key management system.

### Production Security

Do not use this tool to establish real-world
cryptographic session keys or protect sensitive data.

Use established cryptographic libraries and
appropriately authenticated protocols.

---

## 14. Troubleshooting

### Externally Managed Environment

If package installation produces:

```text
error: externally-managed-environment
```

Create and activate a
[Python virtual environment](../troubleshooting/Python_Virtual_Environments.md)
before installing dependencies.

### Python File Not Found

Confirm that you are executing the command from
the main cryptography-tools directory.

On macOS and Linux:

```bash
pwd
ls Diffie-Hellman
```

Confirm that dh_exchange.py appears in the directory.

### Invalid Numerical Input

Enter integers rather than mathematical expressions,
decimal fractions, or numbers containing commas.

### Unexpected Shared Secret

Check that:

- Both calculations use the same prime modulus.
- Both parties use the same public base.
- The private exponents were entered correctly.
- The public values were calculated correctly.
- Modular exponentiation was used.

---

## 15. References

- Diffie, W., & Hellman, M. E. (1976).
  New Directions in Cryptography.
  IEEE Transactions on Information Theory, 22(6), 644–654.

  https://doi.org/10.1109/TIT.1976.1055638

- [RFC 7919: Negotiated Finite Field Diffie-Hellman Ephemeral Parameters for TLS](https://www.rfc-editor.org/rfc/rfc7919)

- [NIST SP 800-56A Rev. 3: Recommendation for Pair-Wise Key-Establishment Schemes Using Discrete Logarithm Cryptography](https://csrc.nist.gov/pubs/sp/800/56/a/r3/final)

- [Python Built-in Functions](https://docs.python.org/3/library/functions.html)

---

## 16. Ethical Use

This tool is intended for:

- Cybersecurity education.
- Mathematical experimentation.
- Authorized security research.
- Capture the Flag challenges.
- Understanding cryptographic security assumptions.

It is not production-grade cryptographic software.

---

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
