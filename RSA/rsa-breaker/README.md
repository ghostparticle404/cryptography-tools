# RSA Breaker

**Author:** GhostParticle404  
**Version:** 1.1  
**Language:** Python 3  
**Level:** Beginner to Intermediate  
**Category:** RSA Cryptography and Number Theory

## Table of Contents

1. [Overview](#1-overview)
2. [Features](#2-features)
3. [Mathematical Foundations](#3-mathematical-foundations)
4. [Requirements](#4-requirements)
5. [Installation](#5-installation)
6. [Running the Tool](#6-running-the-tool)
7. [Mode 1: Known Modulus](#7-mode-1-known-modulus)
8. [Mode 2: Known Prime Factors](#8-mode-2-known-prime-factors)
9. [Understanding the Results](#9-understanding-the-results)
10. [How the Program Works](#10-how-the-program-works)
11. [Choosing the Correct Mode](#11-choosing-the-correct-mode)
12. [Limitations](#12-limitations)
13. [Troubleshooting](#13-troubleshooting)
14. [Practice with This Tool](#14-practice-with-this-tool)
15. [Related Tools](#15-related-tools)
16. [Version History](#16-version-history)
17. [References](#17-references)
18. [Ethical Use](#18-ethical-use)

---

## 1. Overview

RSA Breaker is an educational Python command-line tool
for RSA modulus factorization and mathematical analysis.

The program supports two input modes:

- Analyze a known RSA modulus (n).
- Analyze two known prime factors (p and q).

Depending on the available information, the program
either attempts integer factorization or calculates
the modulus directly from the supplied prime factors.

Both modes calculate Euler's totient function and
Carmichael's function.

Despite its name, RSA Breaker is not a universal
RSA cracking utility.

## 2. Features

- Interactive menu with two analysis modes.
- RSA modulus factorization.
- Analysis of known prime factors.
- Arbitrary-precision integer arithmetic.
- Decimal digit count.
- Binary bit-length calculation.
- Prime-factor validation.
- Distinct-prime verification.
- Modulus verification.
- Euler's totient calculation.
- Carmichael's function calculation.
- Factorization performance measurement.
- Invalid input handling.
- Manual cancellation using Ctrl+C.
- Repeated calculations without restarting the program.
- Offline operation after dependency installation.

## 3. Mathematical Foundations

RSA uses two distinct prime numbers, p and q.

The public modulus is calculated as:

$$n=p \times q$$

Euler's totient is calculated as:

$$\varphi(n)=(p-1)(q-1)$$

Carmichael's function is calculated as:

$$\lambda(n)=\mathrm{lcm}(p-1,q-1)$$

Multiplying two large primes is computationally
efficient. Recovering those primes from their product
can be extremely difficult.

This difference is central to RSA security.

For a comprehensive explanation of the mathematics,
including notation, pronunciation, worked examples,
and Python implementations, see:

**[The Mathematics Behind RSA](./rsa-breaker/rsa_breaker_study_guide.md)**

## 4. Requirements

- Python 3.9 or later, compatible with the installed dependencies.
- pip.
- SymPy.
- A terminal or command prompt.

The original implementation was developed and tested
on macOS.

## 5. Installation

### Download the Repository

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, download the repository as a ZIP file
from GitHub and extract it.

### Create a Virtual Environment

On macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For detailed instructions, see:

[Python Virtual Environments](../../troubleshooting/Python_Virtual_Environments.md)

### Install Dependencies

To install the dependencies for the complete toolkit:

```bash
python -m pip install -r requirements.txt
```

To install only the dependencies for RSA Breaker:

```bash
python -m pip install -r RSA/rsa-breaker/requirements.txt
```

### Verify Installation

```bash
python -c "import sympy; print(sympy.__version__)"
```

## 6. Running the Tool

From the main cryptography-tools directory, run:

```bash
python RSA/rsa-breaker/rsa_breaker.py
```

The program displays the following menu:

```text
============================================================
RSA BREAKER | GhostParticle404
Version 1.1
============================================================

What information do you have?

[1] RSA modulus (n)
[2] Prime factors (p and q)
[0] Exit

Select an option:
```

Select the option corresponding to the information
available in your mathematical problem or CTF challenge.

## 7. Mode 1: Known Modulus

Use this mode when you know n but do not know p and q.

### Example Input

```text
Select an option: 1

Enter RSA modulus (n): 31243
```

The program attempts to factorize the modulus.

Expected mathematical results:

```text
n = 31243
p = 157
q = 199

Decimal digits: 5
Bit length: 15 bits

p is prime: True
q is prime: True
Distinct primes: True
p * q == n: True

Euler's totient: 30888
Carmichael's function: 5148
```

The program also reports the factorization time.

Execution time varies according to the modulus,
factor structure, and available computing resources.

## 8. Mode 2: Known Prime Factors

Use this mode when both prime factors are available.

### Example Input

```text
Select an option: 2

Enter first prime (p): 157
Enter second prime (q): 199
```

The program validates both prime factors and
calculates the modulus.

Expected mathematical results:

```text
n = 31243
p = 157
q = 199

Decimal digits: 5
Bit length: 15 bits

p is prime: True
q is prime: True
Distinct primes: True
p * q == n: True

Euler's totient: 30888
Carmichael's function: 5148
```

Unlike Mode 1, Mode 2 does not require integer
factorization.

This makes it possible to analyze very large known
prime factors without attempting to factorize their
product.

## 9. Understanding the Results

| Output | Meaning |
|---|---|
| n | RSA public modulus |
| p | Smaller prime factor |
| q | Larger prime factor |
| Decimal digits | Number of decimal digits in n |
| Bit length | Number of binary digits required to represent n |
| Prime verification | Result of SymPy's primality checks |
| Distinct primes | Confirms that p and q are different |
| Modulus verification | Confirms that p multiplied by q equals n |
| Euler's totient | Number of positive integers up to n that are coprime to n |
| Carmichael's function | Smallest universal positive exponent for integers coprime to n |
| Elapsed time | Time spent attempting factorization in Mode 1 |

## 10. How the Program Works

```mermaid
flowchart TD
    A["What information is available?"] --> B["Known modulus n"]
    A --> C["Known primes p and q"]
    B --> D["Attempt integer factorization"]
    D --> E{"Two distinct primes recovered?"}
    E -->|No| F["Report unsuccessful analysis"]
    E -->|Yes| G["Verify factors"]
    C --> H{"Both distinct primes?"}
    H -->|No| I["Reject invalid input"]
    H -->|Yes| J["Calculate modulus"]
    J --> G
    G --> K["Calculate Euler's totient"]
    K --> L["Calculate Carmichael's function"]
    L --> M["Display results"]
```

The primary computational challenge in Mode 1
is integer factorization.

Mode 2 avoids this operation because the prime
factors are already available.

## 11. Choosing the Correct Mode

| Available Information | Recommended Action |
|---|---|
| Only n | Select Mode 1 |
| Both p and q | Select Mode 2 |
| n, e, and ciphertext | Start with Mode 1, then use Modular Inverse and RSA Decryption if factorization succeeds |
| p, q, and e | Use Mode 2 or the RSA Key Generator |
| Two RSA moduli | Consider Shared Prime Detector |
| An RSA modulus with unusually close factors | Consider Fermat Factorization |
| A difficult composite modulus | Investigate other factorization methods |

Selecting the appropriate mathematical approach
is an important cryptographic problem-solving skill.

## 12. Limitations

### Modern RSA

Mode 1 cannot practically factorize properly generated
modern RSA-2048, RSA-3072, or RSA-4096 moduli using
ordinary computing resources.

Mode 2 may analyze large known prime factors because
it does not need to recover them through factorization.

### Factorization Search Limit

The program uses:

```python
factorint(n, limit=1000000)
```

This limits aspects of the factorization search.

It does not establish a guaranteed execution-time limit.

Incomplete factorization results are possible.

### Supported Modulus Structure

The program expects two distinct prime factors.

Repeated primes and multi-prime RSA moduli are not
supported by this implementation.

The tool is an educational mathematical analyzer,
not a production RSA key validator.

### Primality Testing

SymPy's isprime function uses probable-prime testing
for sufficiently large integers rather than producing
a formal primality proof.

### Private Key Recovery

The program does not calculate the private exponent.

A public exponent is also required to calculate a
corresponding private exponent.

### Ciphertext Decryption

RSA Breaker does not decrypt ciphertext.

Use the dedicated RSA Decryption tool for educational
textbook RSA decryption.

### Performance

Factorization difficulty depends on the size and
mathematical properties of the factors.

An unsuccessful factorization attempt does not
prove that a modulus is secure.

### Python Integer Limits

Python supports arbitrary-precision integers, but
recent versions impose configurable limits on decimal
integer string conversions.

Extremely long inputs may require additional
configuration.

## 13. Troubleshooting

### Externally Managed Environment

Some Python installations prevent global package
installation and display:

```text
error: externally-managed-environment
```

Create and activate a
[Python virtual environment](../../troubleshooting/Python_Virtual_Environments.md)
before installing SymPy.

Do not disable system protections merely to install
this project's dependencies.

### ModuleNotFoundError

If SymPy cannot be imported, activate the virtual
environment and run:

```bash
python -m pip install sympy
```

### Program Appears Frozen

Integer factorization may be computationally expensive.

Press Ctrl+C to cancel the operation.

### Could Not Recover Two Distinct Primes

Possible explanations include:

- The modulus is prime.
- The modulus contains repeated prime factors.
- The modulus contains more than two prime factors.
- Factorization was unsuccessful or incomplete.

### Invalid Prime Input

Mode 2 rejects composite numbers, repeated primes,
and integers smaller than 2.

Verify the supplied factors before continuing.

### Invalid Numerical Input

Enter decimal integers without commas, spaces
between digits, or mathematical expressions.

If invalid numerical input ends the session,
restart the program.

### Python File Not Found

Confirm that you are in the main repository directory.

On macOS or Linux:

```bash
pwd
ls RSA/rsa-breaker
```

## 14. Practice with This Tool

Apply the concepts from this tool through guided
mathematical exercises and CTF-style challenges.

[Practice with These Tools](../../practice-with-these-tools/README.md)

Practice selecting the correct input mode, verifying
prime factors, calculating mathematical parameters,
and combining RSA Breaker with other tools.

## 15. Related Tools

| Tool | Purpose |
|---|---|
| [Prime Checker](../../number-theory/prime_checker.py) | Validate prime numbers |
| [Prime Factorization](../../number-theory/prime_factorization.py) | General integer factorization |
| [Modular Inverse](../../number-theory/modular_inverse.py) | Calculate modular inverses |
| [RSA Key Generator](../rsa-operations/rsa_key_generator.py) | Calculate educational RSA key parameters |
| [RSA Encryption](../rsa-operations/rsa_encrypt.py) | Perform textbook RSA encryption |
| [RSA Decryption](../rsa-operations/rsa_decrypt.py) | Perform textbook RSA decryption |
| [Fermat Factorization](../factorization/fermat_factorization.py) | Investigate unusually close factors |
| [Pollard's Rho](../factorization/pollard_rho.py) | Search for nontrivial factors |
| [Pollard's p - 1](../factorization/pollard_p_minus_1.py) | Investigate suitable factor structures |
| [Shared Prime Detector](../factorization/shared_prime_detector.py) | Detect shared factors |

## 16. Version History


### RSA Breaker — Version 1.1

[Explore RSA Breaker](./rsa-breaker/README.md)

An educational RSA modulus factorization and mathematical
analysis tool supporting two input modes.

| Mode | Input | Results |
|---|---|---|
| Factorization | n | p, q, Euler's totient, Carmichael's function |
| Known Prime Analysis | p and q | n, Euler's totient, Carmichael's function |

Additional features include:

- Prime-factor validation.
- Modulus verification.
- Decimal digit count.
- Binary bit-length calculation.
- Factorization performance measurement.
- Interactive analysis menu.

#### Resources

- [Python Tool](./rsa-breaker/rsa_breaker.py)
- [Installation and User Guide](./rsa-breaker/README.md)
- [RSA Study Guide](./rsa-breaker/rsa_breaker_study_guide.md)


### Version 1.0

- Initial modulus factorization implementation.
- Euler's totient calculation.
- Carmichael's function calculation.
- Factorization timing.
- Basic input validation.

## 17. References

- [SymPy Number Theory](https://docs.sympy.org/latest/modules/ntheory.html)
- [Python Mathematical Functions](https://docs.python.org/3/library/math.html)
- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)
- [RFC 8017: RSA Cryptography Specifications](https://www.rfc-editor.org/rfc/rfc8017)
- TryHackMe — Public Key Cryptography Basics

## 18. Ethical Use

This program is intended for educational purposes,
authorized security research, mathematical experimentation,
and CTF challenges.

It is not production-grade cryptographic software.

---

[Return to RSA Cryptography](../README.md)

[Return to Cryptography Tools](../../README.md)

© 2026 GhostParticle404
