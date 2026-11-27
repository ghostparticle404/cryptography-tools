# Cryptography Tools

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3  
**Focus:** Cryptography, Number Theory, Cybersecurity, and CTF Challenges

A growing collection of Python-based cryptography tools
exploring the mathematical foundations of cryptographic
algorithms, their security assumptions, and their weaknesses.

This project combines practical programming, applied number
theory, cybersecurity research, and beginner-friendly
technical education.

The repository includes source code, installation instructions,
worked examples, mathematical study guides, documented
limitations, troubleshooting resources, and practical challenges.

---

## Table of Contents

1. [Available Tools](#1-available-tools)
2. [Complete Tool Index](#2-complete-tool-index)
3. [Mathematical Study Guides](#3-mathematical-study-guides)
4. [Practice with These Tools](#4-practice-with-these-tools)
5. [Recommended Learning Pathway](#5-recommended-learning-pathway)
6. [Getting Started](#6-getting-started)
7. [Troubleshooting and Technical Guides](#7-troubleshooting-and-technical-guides)
8. [Repository Structure](#8-repository-structure)
9. [Learning Objectives](#9-learning-objectives)
10. [Intended Audience](#10-intended-audience)
11. [Project Philosophy](#11-project-philosophy)
12. [Development Environment](#12-development-environment)
13. [Educational Context](#13-educational-context)
14. [Development Roadmap](#14-development-roadmap)
15. [Ethical Use](#15-ethical-use)
16. [Disclaimer](#16-disclaimer)
17. [Author](#17-author)

---

## 1. Available Tools

The repository is organized into categories based on
cryptographic algorithms and their supporting mathematical
operations.

| Category | Description |
|---|---|
| [RSA Cryptography](./RSA/README.md) | RSA modulus factorization, key generation, encryption, and decryption. |
| [Number Theory](./number-theory/README.md) | Mathematical operations that form the foundations of cryptography. |
| [Diffie–Hellman](./Diffie-Hellman/README.md) | Educational key exchange. |
| [XOR](./XOR/README.md) | Bytewise XOR and single-byte candidate analysis. |
| [Classical Ciphers](./classical-ciphers/README.md) | Caesar, ROT13, Atbash and Vigenère. |
| [Symmetric Cryptography](./symmetric-cryptography/README.md) | Authenticated AES-GCM demonstration. |
| [Hashing](./hashing/README.md) | Text and file digest generation and comparison. |
| [Encoding](./encoding/README.md) | Text, hexadecimal, Base64, binary and integer conversion. |
| [Benchmarks](./benchmarks/README.md) | Compare bounded factorization algorithms. |
| [Automated Tests](./tests/README.md) | Selected mathematical correctness tests. |
| [Practice with These Tools](./practice-with-these-tools/README.md) | Guided exercises and CTF-style challenges. |
| [Troubleshooting](./troubleshooting/) | Beginner-friendly technical setup and troubleshooting guides. |

---

## 2. Complete Tool Index

The repository contains 27 Python tools, plus a factorization benchmark and an automated test suite.

### RSA Cryptography

[View RSA Cryptography Documentation](./RSA/README.md)

| Tool | Purpose | Required Inputs |
|---|---|---|
| [RSA Breaker](./RSA/rsa-breaker/rsa_breaker.py) | Recover prime factors and analyze an RSA modulus. | n |
| [RSA Key Generator](./RSA/rsa-operations/rsa_key_generator.py) | Calculate educational RSA key parameters. | p, q, e |
| [RSA Encryption](./RSA/rsa-operations/rsa_encrypt.py) | Encrypt an integer using textbook RSA. | m, e, n |
| [RSA Decryption](./RSA/rsa-operations/rsa_decrypt.py) | Recover a plaintext integer using textbook RSA. | c, d, n |
| [Fermat Factorization](./RSA/factorization/fermat_factorization.py) | Search for close factors. | n |
| [Pollard’s Rho](./RSA/factorization/pollard_rho.py) | Bounded search for a nontrivial factor. | n |
| [Pollard’s p − 1](./RSA/factorization/pollard_p_minus_1.py) | Search for factors with suitable p − 1 structure. | n |
| [Shared-Prime Detector](./RSA/factorization/shared_prime_detector.py) | Find a common divisor of two moduli. | n1, n2 |

#### Installation and User Guides

- [RSA Breaker](./RSA/rsa-breaker/README.md)
- [RSA Operations](./RSA/rsa-operations/README.md)
- [Factorization Algorithms](./RSA/factorization/README.md)

### Number Theory

[View Number Theory Documentation](./number-theory/README.md)

| Tool | Purpose | Required Inputs |
|---|---|---|
| [Prime Checker](./number-theory/prime_checker.py) | Determine whether an integer is prime. | n |
| [Prime Factorization](./number-theory/prime_factorization.py) | Decompose an integer into prime factors. | n |
| [GCD Calculator](./number-theory/gcd_calculator.py) | Calculate the greatest common divisor and identify coprime integers. | a, b |
| [LCM Calculator](./number-theory/lcm_calculator.py) | Calculate the least common multiple. | a, b |
| [Modulo Calculator](./number-theory/modulo_calculator.py) | Calculate a modular remainder. | a, n |
| [Euler's Totient Calculator](./number-theory/totient_calculator.py) | Calculate Euler's totient function. | n |
| [Carmichael Calculator](./number-theory/carmichael_calculator.py) | Calculate Carmichael's function. | n |
| [Modular Inverse](./number-theory/modular_inverse.py) | Calculate a modular multiplicative inverse. | a, n |
| [Modular Exponentiation](./number-theory/modular_exponentiation.py) | Calculate powers under a specified modulus. | base, exponent, modulus |
| [Extended Euclidean Algorithm](./number-theory/extended_euclidean.py) | Find GCD and Bézout coefficients. | a, b |
| [Chinese Remainder Theorem](./number-theory/chinese_remainder.py) | Solve congruences with pairwise coprime moduli. | remainders, moduli |
| [Integer Root](./number-theory/integer_root.py) | Find a floor integer root and test exactness. | n, degree |

[Advanced Number Theory Guide](./number-theory/Advanced_Tools.md)

### Additional Cryptographic Tools

| Tool | Purpose | Required Inputs |
|---|---|---|
| [Diffie–Hellman Exchange](./Diffie-Hellman/dh_exchange.py) | Demonstrate a shared secret. | p, g, private exponents |
| [Repeating-Key XOR](./XOR/xor_bytes.py) | Apply XOR to bytes. | hex data, hex key |
| [Single-Byte XOR](./XOR/single_byte_xor.py) | Rank candidate plaintexts. | hex ciphertext |
| [Classical Cipher](./classical-ciphers/classical_cipher.py) | Transform ASCII letters. | cipher, text, key/shift as applicable |
| [AES-GCM](./symmetric-cryptography/aes_gcm.py) | Authenticated encryption and decryption demo. | mode, key and message or ciphertext parameters |
| [Hash Calculator](./hashing/hash_calculator.py) | Generate or compare digests. | algorithm, text or file, optional digest |
| [Encoding Converter](./encoding/converter.py) | Convert between representations. | input format, value |

### Which Tool Should I Use?

Selecting the correct tool is an important part of
cryptographic problem-solving.

| If you need to... | Use |
|---|---|
| Determine whether a number is prime | Prime Checker |
| Recover the factors of a composite integer | Prime Factorization |
| Recover the two prime factors of an RSA modulus | RSA Breaker |
| Determine whether two numbers are coprime | GCD Calculator |
| Investigate whether two RSA moduli share a factor | GCD Calculator |
| Find the smallest common multiple | LCM Calculator |
| Calculate a remainder | Modulo Calculator |
| Calculate Euler's totient | Totient Calculator |
| Calculate Carmichael's function | Carmichael Calculator |
| Recover a modular multiplicative inverse | Modular Inverse |
| Calculate a large power modulo an integer | Modular Exponentiation |
| Construct educational RSA key parameters | RSA Key Generator |
| Encrypt a plaintext integer | RSA Encryption |
| Decrypt an RSA ciphertext integer | RSA Decryption |
| Find factors that are unusually close | Fermat Factorization |
| Search for a small nontrivial factor | Pollard’s Rho |
| Investigate a factor with smooth p − 1 | Pollard’s p − 1 |
| Compare two moduli for a common divisor | Shared-Prime Detector |
| Solve simultaneous congruences | Chinese Remainder Theorem |
| Find Bézout coefficients | Extended Euclidean Algorithm |
| Test whether a number is an exact power | Integer Root |
| Demonstrate a shared secret | Diffie–Hellman Exchange |
| Reverse known-key XOR | Repeating-Key XOR |
| Investigate unknown single-byte XOR | Single-Byte XOR |
| Decode a classical cipher | Classical Cipher |
| Demonstrate authenticated encryption | AES-GCM |
| Compare a file or text digest | Hash Calculator |
| Convert encoded data | Encoding Converter |

Some cryptography challenges require several tools
rather than a single calculation.

---

## 3. Mathematical Study Guides

Understanding the mathematics behind cryptography is
just as important as learning to use cryptographic tools.

### The Mathematics Behind RSA

[Read the RSA Mathematics Study Guide](./RSA/rsa-breaker/RSA_Mathematics.md)

The guide introduces the mathematical foundations of RSA,
starting with elementary number theory and progressing
toward public-key cryptography and cryptographic security.

Topics include:

- Mathematical symbols, notation, and pronunciation
- Prime and composite numbers
- Integer factorization
- Greatest common divisors
- Coprime numbers
- Modular arithmetic
- Euler's totient function
- Least common multiples
- Carmichael's function
- Modular multiplicative inverses
- RSA key generation
- RSA encryption and decryption
- Mathematical foundations of RSA correctness
- Computational complexity
- Factorization algorithms
- Modern RSA security
- Quantum computing
- Mathematical operations in Python

No advanced mathematical background is assumed.

---

## 4. Practice with These Tools

[Explore the Practice Labs](./practice-with-these-tools/README.md)

Develop cryptographic problem-solving skills through
guided exercises, mathematical investigations, and
CTF-style challenges.

The practice library is organized independently of
the individual tools so that learners can combine
different mathematical techniques.

### Practice Topics

| Module | Topic |
|---:|---|
| 01 | Prime Numbers |
| 02 | Prime Factorization |
| 03 | Greatest Common Divisor and Least Common Multiple |
| 04 | Modular Arithmetic |
| 05 | Euler's Totient and Carmichael's Function |
| 06 | Modular Multiplicative Inverses |
| 07 | Modular Exponentiation |
| 08 | RSA Key Generation |
| 09 | RSA Encryption and Decryption |
| 10 | RSA Breaking |
| 11 | Mixed CTF Challenges |
| 12 | [Advanced CTF Challenges](./practice-with-these-tools/12_Advanced_CTF_Challenges.md) |

### Problem-Solving Approach

Each challenge encourages learners to consider:

1. What information has been provided?
2. What information is missing?
3. What mathematical relationship connects the two?
4. Which tool can help solve the problem?
5. Does the problem require multiple tools?
6. How can the result be verified?
7. What are the limitations of the selected approach?

Tool recommendations, hints, and solutions allow
learners to attempt problems independently before
revealing the answers.

### Combining Tools

A weak RSA challenge may require several
mathematical operations.

For example, recovering a plaintext integer from
a weak textbook RSA implementation may involve:

```mermaid
flowchart TD
    A["Analyze the challenge"] --> B["Identify available information"]
    B --> C["RSA Breaker"]
    C --> D["Recover prime factors"]
    D --> E["Calculate Euler's totient"]
    E --> F["Modular Inverse"]
    F --> G["Recover private exponent"]
    G --> H["RSA Decryption"]
    H --> I["Recover plaintext integer"]
    I --> J["Verify the result"]
```

The objective is not simply to execute scripts.

The objective is to understand how individual
mathematical operations contribute to solving
a larger cryptographic problem.

---

## 5. Recommended Learning Pathway

New to cryptography? Follow this suggested sequence.

### Stage 1: Mathematical Foundations

Learn the basic language and mathematical
operations used in cryptography.

- Mathematical notation and pronunciation
- Prime numbers
- Composite numbers
- Prime factorization
- Greatest common divisors
- Least common multiples

Recommended resource:

[Number Theory Tools](./number-theory/README.md)

### Stage 2: Modular Arithmetic

Explore the mathematical operations used in
public-key cryptography.

- Modular arithmetic
- Euler's totient function
- Carmichael's function
- Modular multiplicative inverses
- Modular exponentiation

Recommended resource:

[The Mathematics Behind RSA](./RSA/rsa-breaker/RSA_Mathematics.md)

### Stage 3: RSA Cryptography

Learn how RSA combines number theory and
modular arithmetic.

- Public and private keys
- RSA key generation
- RSA encryption
- RSA decryption
- RSA modulus factorization

Recommended resource:

[RSA Cryptography](./RSA/README.md)

### Stage 4: Broader Cryptography

Explore [Diffie–Hellman](./Diffie-Hellman/README.md), [XOR](./XOR/README.md), [classical ciphers](./classical-ciphers/README.md), [AES-GCM](./symmetric-cryptography/README.md), [hashing](./hashing/README.md), and [encoding](./encoding/README.md). Distinguish encryption, hashing, encoding, and key exchange before combining tools.

### Stage 5: Practical Application

Apply mathematical knowledge to practical
cryptographic problems.

- Select appropriate tools.
- Analyze numerical inputs.
- Interpret results.
- Verify calculations.
- Combine multiple tools.
- Solve CTF-style challenges.

Recommended resource:

[Practice with These Tools](./practice-with-these-tools/README.md)

### Learning Pathway Overview

```mermaid
flowchart TD
    A["Mathematical Foundations"] --> B["Number Theory"]
    B --> C["Modular Arithmetic"]
    C --> D["RSA Mathematics"]
    D --> E["RSA Operations"]
    D --> F["RSA Breaker"]
    E --> K["Broader Cryptography"]
    F --> K
    K --> G["Guided Practice"]
    G --> H["Mixed CTF Challenges"]
```

---

## 6. Getting Started

### Requirements

- Python 3.9 or later, compatible with the required packages
- pip
- SymPy and cryptography (installed using requirements.txt)
- A terminal or command prompt
- Git, if cloning the repository

### Step 1: Download the Repository

Clone the repository:

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, select **Code > Download ZIP**
on GitHub and extract the archive.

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

[Python Virtual Environments: A Beginner's Guide](./troubleshooting/Python_Virtual_Environments.md)

### Step 3: Install Dependencies

With the virtual environment activated, run the following
command from the main cryptography-tools directory:

```bash
python -m pip install -r requirements.txt
```

This installs the external Python libraries required
by the cryptography toolkit.

| Dependency | Purpose |
|---|---|
| SymPy | Number theory and mathematical operations |
| cryptography | Symmetric encryption and cryptographic operations |

Python standard library modules do not require
separate installation.

Individual tool categories may also include their own
requirements.txt files for users who only wish to
install dependencies for a specific collection of tools.

### Step 4: Run a Tool

Execute commands from the main
cryptography-tools directory.

#### RSA Breaker

```bash
python RSA/rsa-breaker/rsa_breaker.py
```

#### Prime Checker

```bash
python number-theory/prime_checker.py
```

#### Modular Inverse

```bash
python number-theory/modular_inverse.py
```

#### RSA Key Generator

```bash
python RSA/rsa-operations/rsa_key_generator.py
```

#### RSA Encryption

```bash
python RSA/rsa-operations/rsa_encrypt.py
```

#### RSA Decryption

```bash
python RSA/rsa-operations/rsa_decrypt.py
```

Each tool requests its required inputs through
an interactive terminal interface.

Consult the corresponding user guide for
detailed examples and limitations.

#### Additional examples

```bash
python number-theory/chinese_remainder.py
python RSA/factorization/fermat_factorization.py
python Diffie-Hellman/dh_exchange.py
python XOR/xor_bytes.py
python classical-ciphers/classical_cipher.py
python symmetric-cryptography/aes_gcm.py
python hashing/hash_calculator.py
python encoding/converter.py
```

Run one command at a time and follow the prompts. Use only sample data and test keys.

### Step 5: Start Practicing

[Explore the Practice Labs](./practice-with-these-tools/README.md)

---

## 7. Troubleshooting and Technical Guides

These guides provide beginner-friendly explanations
of common technical challenges encountered when
installing, configuring, and running Python-based
cryptography tools.

| Guide | Description |
|---|---|
| [Python Virtual Environments](./troubleshooting/Python_Virtual_Environments.md) | Learn how to create, activate, manage, and troubleshoot isolated Python environments, including resolving externally managed environment errors. |

These resources are designed to support all tools
in this repository and can also be applied to
other Python projects.

---

## 8. Repository Structure

```text
cryptography-tools/
├── README.md
├── .gitignore
├── requirements.txt
├── RSA/
│   ├── README.md
│   ├── rsa-breaker/
│   ├── rsa-operations/
│   └── factorization/
├── number-theory/
├── Diffie-Hellman/
├── XOR/
├── classical-ciphers/
├── symmetric-cryptography/
├── hashing/
├── encoding/
├── practice-with-these-tools/
├── troubleshooting/
├── benchmarks/
└── tests/
```

Each cryptographic category contains its own
documentation and supporting tools.

The practice library and troubleshooting guides
are shared resources across the repository.

---

## 9. Learning Objectives

- Understand the mathematical foundations of cryptography.
- Explore cryptographic security assumptions.
- Investigate weaknesses in cryptographic implementations.
- Develop practical Python programming skills.
- Connect theoretical mathematics with cybersecurity.
- Interpret mathematical and cryptographic results.
- Identify appropriate tools for different problems.
- Combine tools to solve complex challenges.
- Make technical concepts accessible to beginners.
- Develop reproducible educational security tools.

---

## 10. Intended Audience

- Cybersecurity students
- Python beginners
- Cryptography enthusiasts
- Capture the Flag (CTF) participants
- TryHackMe and Hack The Box learners
- Security researchers
- Technical educators
- Anyone interested in applied mathematics

---

## 11. Project Philosophy

Using a security tool is not the same as understanding
how it works.

This repository aims to bridge that gap by documenting
not only how to execute each tool, but also the mathematical
principles, computational processes, and security assumptions
behind its operation.

The tools are intentionally designed as small, independent
programs that perform specific mathematical or cryptographic
operations.

This approach encourages learners to understand individual
operations before combining them into more complex workflows.

The objective is to develop independent problem-solving
skills rather than dependence on automated tools.

---

## 12. Development Environment

The initial tool was developed and tested using:

- macOS
- Python 3
- SymPy
- Python virtual environments
- Git and GitHub

The tools use standard Python functionality and
external mathematical libraries where appropriate.

They are intended to be compatible with macOS,
Linux, and Windows environments that meet the
software requirements.

Cross-platform compatibility has not been
exhaustively tested.

### Performance Benchmarking

[Benchmark documentation](./benchmarks/README.md)

From the repository root:

```bash
python benchmarks/factorization_benchmark.py
```

Compare bounded Fermat, Pollard rho and Pollard p − 1 searches on sample integers. Results vary with input structure and hardware. These are not modern RSA key-breaking benchmarks.

### Automated Testing

[Test documentation](./tests/README.md)

```bash
python -m unittest discover -s tests -v
```

The suite checks selected mathematical functions and cipher round trips. Passing tests do not establish complete correctness or cryptographic security.

---

## 13. Educational Context

This project originated during practical cybersecurity
training, including the Public Key Cryptography Basics
room on TryHackMe.

It began with a simple question:

Can Python recover the prime factors of an RSA modulus?

That question developed into an exploration of
integer factorization, number theory, modular
arithmetic, public-key cryptography, and computational
complexity.

The repository continues to grow as new cryptographic
concepts and practical challenges are explored.

---

## 14. Development Roadmap

### Current Areas

- [x] RSA modulus factorization
- [x] RSA key generation
- [x] RSA encryption and decryption
- [x] Prime number analysis
- [x] Integer factorization
- [x] Greatest common divisor
- [x] Least common multiple
- [x] Modular arithmetic
- [x] Euler's totient function
- [x] Carmichael's function
- [x] Modular multiplicative inverses
- [x] Modular exponentiation
- [x] Mathematical study documentation
- [x] Practice challenges
- [x] Python environment troubleshooting

### Additional Implemented Areas

- [x] Extended Euclidean algorithm
- [x] Chinese Remainder Theorem
- [x] Integer root calculations
- [x] Fermat factorization
- [x] Pollard's rho factorization
- [x] Pollard's p - 1 factorization
- [x] Shared-prime detection
- [x] Diffie-Hellman key exchange
- [x] XOR operations
- [x] Classical ciphers
- [x] Symmetric cryptography
- [x] Hash functions
- [x] Cryptographic encoding and conversion
- [x] Advanced CTF challenges
- [x] Performance benchmarking
- [x] Automated testing

### Next Steps

- [ ] Expand automated test coverage and edge-case validation.
- [ ] Audit documentation links and command paths after repository reorganization.
- [ ] Test installation on additional operating systems.
- [ ] Expand CTF practice and benchmark datasets.
- [ ] Record tested dependency versions.

The roadmap may evolve as the project develops.

---

## 15. Ethical Use

All tools in this repository are intended for:

- Educational purposes
- Authorized security research
- Laboratory environments
- Capture the Flag challenges
- Mathematical experimentation

Only analyze cryptographic material that you own or have
explicit permission to investigate.

---

## 16. Disclaimer

These tools are educational implementations and are not
production-grade cryptographic software.

Successful analysis of a weak cryptographic example does
not imply that properly implemented modern cryptographic
systems can be compromised using the same approach.

Integer factorization tools cannot practically factorize
properly generated modern RSA moduli using ordinary
computing resources.

The RSA encryption and decryption tools demonstrate
textbook RSA without secure padding.

They must not be used to protect real-world sensitive data.

An unsuccessful attempt to factorize a modulus does
not prove that the modulus is cryptographically secure.

Additional limitations:

- Factorization searches are bounded and may return composite factors or no result.
- Toy Diffie–Hellman does not authenticate peers or validate subgroup order.
- Classical ciphers and repeating-key XOR are not secure modern encryption.
- Single-byte XOR ranking is heuristic, not proof of the correct plaintext.
- AES-GCM requires secret keys and unique nonces per key; the demonstration prints keys and is not a key-management system.
- MD5 and SHA-1 are legacy algorithms; ordinary fast hashes are not suitable for password storage.
- Encoding is not encryption; integer conversion can lose leading zero bytes.

The tools are provided without guarantees of
correctness, performance, or suitability for
production environments.

---

## 17. Author

**GhostParticle404**

Exploring cybersecurity, cryptography, applied
mathematics, technical education, and practical
security research.

[GitHub Profile](https://github.com/ghostparticle404)

© 2026 GhostParticle404
