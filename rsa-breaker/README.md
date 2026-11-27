# RSA Breaker

**Author:** GhostParticle404  
**Version:** 1.0  
**Language:** Python 3  
**Category:** Cryptography / Number Theory  
**Initial test date:** November 27, 2026

## Table of Contents

1. [Overview](#1-overview)
2. [Features](#2-features)
3. [Understanding RSA](#3-understanding-rsa)
4. [Requirements](#4-requirements)
5. [Installation](#5-installation)
6. [Running the Tool](#6-running-the-tool)
7. [Worked Example](#7-worked-example)
8. [Understanding the Results](#8-understanding-the-results)
9. [How the Script Works](#9-how-the-script-works)
10. [Practice Examples](#10-practice-examples)
11. [Limitations](#11-limitations)
12. [Troubleshooting](#12-troubleshooting)
13. [Running the Tool Again](#13-running-the-tool-again)
14. [Mathematical Documentation](#14-mathematical-documentation)
15. [References](#15-references)
16. [Ethical Use](#16-ethical-use)

---

## 1. Overview

RSA Breaker is an educational Python command-line tool
that attempts to recover the prime factors of an RSA
public modulus.

The program requires only one input: **The RSA modulus (n).**

If factorization succeeds, the program recovers the two
prime factors and calculates mathematical values relevant
to RSA cryptography.

The program does not require a public exponent, private
exponent, ciphertext, or internet connection during
execution.

Despite its name, RSA Breaker is a modulus factorization
and analysis tool, not a universal RSA cracking utility.

## 2. Features

- Single numerical input.
- Arbitrary-precision integer arithmetic.
- Decimal digit count.
- Binary bit-length calculation.
- Integer factorization using SymPy.
- Prime-factor validation.
- Modulus verification.
- Euler's totient calculation.
- Carmichael's function calculation.
- Factorization performance measurement.
- Invalid input handling.
- Manual cancellation using Ctrl+C.
- Offline operation after installation.

## 3. Understanding RSA

RSA stands for Rivest-Shamir-Adleman.

It is an asymmetric cryptographic algorithm based on
mathematically related public and private keys.

In conventional two-prime RSA, two large distinct prime
numbers are selected:

    p = first prime
    q = second prime

Their product becomes the public modulus:

    n = p × q

Multiplying two large prime numbers is computationally
efficient.

Recovering those original prime numbers from their
product can be extremely difficult.

RSA Breaker investigates this mathematical problem.

## 4. Requirements

- Python 3.9 or later, compatible with the installed SymPy version.
- pip.
- SymPy.
- A terminal or command prompt.
- Git, if cloning the repository.

The tool is designed to work on macOS, Linux, and Windows.

The initial implementation was tested on macOS.

## 5. Installation

### Step 1: Check Python

Open a terminal and run:

```bash
python3 --version
```

Windows users may need to use:

```powershell
python --version
```

If Python is not installed, visit:

https://www.python.org/downloads/

### Step 2: Download the repository

Clone the repository:

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, use the Download ZIP option on GitHub
and extract the downloaded archive.

### Step 3: Create a virtual environment

A virtual environment isolates the project's Python
dependencies from the operating system's Python installation.

This is particularly important on systems where Python
is managed by a package manager such as Homebrew.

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

An activated environment will normally display: (.venv) at the beginning of the terminal prompt.

### Step 4: Install dependencies

```bash
python -m pip install -r rsa-breaker/requirements.txt
```

Alternatively:

```bash
python -m pip install sympy
```

SymPy is an open-source Python library for symbolic
mathematics and number theory.

https://www.sympy.org/

### Step 5: Verify installation

```bash
python -c "import sympy; print(sympy.__version__)"
```

A version number confirms that SymPy can be imported.

## 6. Running the Tool

From the main cryptography-tools directory:

```bash
python rsa-breaker/rsa_breaker.py
```

The program will ask:

    Enter RSA modulus (n):

Enter a positive decimal integer and press Enter.

No other input is required.

## 7. Worked Example

The following test was successfully performed on
November 27, 2026, using the RSA example from
TryHackMe's Public Key Cryptography Basics room.

Input: n = 31243

Actual terminal output:

```text
============================================================
RSA BREAKER | GhostParticle404
============================================================

Enter RSA modulus (n): 31243
[+] Decimal digits: 5
[+] Bit length: 15

[*] Attempting factorization...

[+] Factors: {157: 1, 199: 1}
[+] Elapsed time: 0.000039 seconds

============================================================
RESULTS
============================================================
[+] n = 31243
[+] p = 157
[+] q = 199
[+] p * q == n: True
[+] Euler's totient: 30888
[+] Carmichael's function: 5148

[+] Factorization complete.
```

Execution time varies depending on the computer,
input, and installed software.

## 8. Understanding the Results

| Output | Meaning |
|---|---|
| n | Original public modulus |
| p | First recovered prime factor |
| q | Second recovered prime factor |
| Decimal digits | Number of decimal digits in n |
| Bit length | Number of binary digits required to represent n |
| Factors | Factors returned by SymPy |
| Verification | Confirms that p multiplied by q equals n |
| Euler's totient | Number of positive integers up to n that are coprime to n |
| Carmichael's function | Smallest universal positive exponent for integers coprime to n |
| Elapsed time | Time spent attempting factorization |

## 9. How the Script Works

The program performs the following operations:

1. Requests the modulus from the user.
2. Converts the input into a Python integer.
3. Rejects integers smaller than 2.
4. Calculates the decimal length.
5. Calculates the binary bit length.
6. Attempts integer factorization.
7. Measures elapsed factorization time.
8. Checks that two distinct prime factors were recovered.
9. Assigns the recovered factors to p and q.
10. Verifies that their product equals n.
11. Calculates Euler's totient.
12. Calculates Carmichael's function.
13. Displays the results.

The primary computational challenge is step 6.

The remaining calculations are relatively inexpensive
once the prime factors are known.

## 10. Practice Examples

The following small moduli can be used for experimentation.

| Modulus | Expected p | Expected q |
|---:|---:|---:|
| 143 | 11 | 13 |
| 221 | 13 | 17 |
| 3233 | 53 | 61 |
| 10403 | 101 | 103 |
| 31243 | 157 | 199 |
| 1022117 | 1009 | 1013 |
| 1000036000099 | 1000003 | 1000033 |

### Input Validation Exercises

Try the following inputs:

| Input | Purpose |
|---|---|
| 17 | Prime number |
| 49 | Repeated prime factor |
| 60 | More than two prime factors |
| 1 | Invalid modulus |
| -5 | Negative integer |
| hello | Non-numerical input |

These are suggested test cases. They are not all
documented as completed tests in the initial release.

## 11. Limitations

### Modern RSA

This program cannot practically factorize properly
generated modern RSA-2048, RSA-3072, or RSA-4096 moduli
using ordinary computing resources.

Python's ability to represent enormous integers does
not mean that those integers can be efficiently factorized.

### Factorization Search Limit

The script uses:

```python
factorint(n, limit=1000000)
```

This limits aspects of SymPy's factorization search.

It is not a guaranteed execution-time limit.

The program may take considerable time or return
incomplete factorization results.

### Supported Modulus Structure

The program expects two distinct prime factors.

It does not perform complete RSA analysis for repeated
prime factors or multi-prime RSA moduli.

### Private Key Recovery

The modulus alone does not uniquely identify the
public exponent or the corresponding private exponent.

The program does not recover a complete private key.

### Ciphertext Decryption

The program does not accept or decrypt ciphertext.

Its purpose is mathematical analysis of the modulus.

### External Library Dependency

Integer factorization is performed by SymPy.

This program does not introduce a new factorization
algorithm or independently implement SymPy's algorithms.

### Primality Testing

The program uses SymPy's isprime function.

For sufficiently large integers, SymPy uses probable-prime
testing rather than producing a formal primality proof.

### Python Integer Conversion

Python supports arbitrary-precision integer arithmetic.

However, recent Python versions impose a configurable
limit on decimal integer string conversions.

Extremely long numerical inputs may therefore require
additional configuration.

### Performance

Factorization difficulty depends on:

- Modulus size.
- Prime-factor size.
- Mathematical structure of the factors.
- Factorization algorithms.
- Available computing resources.

A large integer with a small prime factor may be easier
to factorize than a smaller integer containing two
similarly sized prime factors.

An unsuccessful factorization attempt does not prove
that a modulus is cryptographically secure.

## 12. Troubleshooting

### Externally Managed Environment

Some Python installations prevent global package
installation and display: error: externally-managed-environment

Create and activate a [Python virtual environment](../troubleshooting/Python_Virtual_Environments.md) before installing SymPy.

Do not disable system protections merely to install
this project's dependency.

### ModuleNotFoundError

If Python cannot find SymPy:

```bash
python -m pip install sympy
```

Confirm that the virtual environment is active.

### Program Appears Frozen

Factorization may be computationally expensive.

Press Ctrl+C to cancel the operation.

### Could Not Recover Two Distinct Primes

Possible explanations include:

- The modulus is prime.
- The modulus contains repeated prime factors.
- The modulus contains more than two prime factors.
- The factorization search was unsuccessful.
- The returned factorization is incomplete.

### Python File Not Found

Confirm that you are in the cryptography-tools directory.

On macOS or Linux:

```bash
pwd
ls rsa-breaker
```

## 13. Running the Tool Again

SymPy does not need to be reinstalled every time.

Navigate to your local repository directory.

On macOS or Linux:

```bash
source .venv/bin/activate
python rsa-breaker/rsa_breaker.py
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python rsa-breaker/rsa_breaker.py
```

When finished:

```bash
deactivate
```

## 14. Mathematical Documentation

For a detailed explanation of the mathematical
principles behind this program, see:

[The Mathematics Behind RSA](./RSA_Mathematics.md)

Topics include prime numbers, integer factorization,
modular arithmetic, Euler's totient, Carmichael's
function, modular inverses, RSA key generation,
encryption, and decryption.

## 15. References

- TryHackMe — Public Key Cryptography Basics
- SymPy Number Theory Documentation:
  https://docs.sympy.org/latest/modules/ntheory.html
- Python Virtual Environments:
  https://docs.python.org/3/library/venv.html
- Python Integer Types:
  https://docs.python.org/3/library/stdtypes.html
- RFC 8017 — PKCS #1:
  https://www.rfc-editor.org/rfc/rfc8017

## 16. Ethical Use

This program is intended for educational purposes,
authorized security research, and CTF challenges.

It is not production-grade cryptographic software.

---

**Author:** GhostParticle404

© 2026 GhostParticle404
