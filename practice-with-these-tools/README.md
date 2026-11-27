
# Practice with These Tools

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Focus:** Applied Cryptography, Number Theory, and CTF Challenges

From mathematical foundations to practical CTF challenges.

This practice library accompanies the Cryptography Tools
repository and provides opportunities to apply mathematical
knowledge to practical cryptographic problems.

The objective is not simply to execute Python scripts.
The objective is to develop the ability to recognize
mathematical problems, select appropriate tools, interpret
results, verify calculations, and combine multiple tools
to solve increasingly complex challenges.

---

## Table of Contents

1. [Learning Objectives](#1-learning-objectives)
2. [Getting Started](#2-getting-started)
3. [Complete Practice Index](#3-complete-practice-index)
4. [Recommended Learning Pathway](#4-recommended-learning-pathway)
5. [Tool Selection Reference](#5-tool-selection-reference)
6. [Cryptographic Problem-Solving Methodology](#6-cryptographic-problem-solving-methodology)
7. [Understanding the Challenge Structure](#7-understanding-the-challenge-structure)
8. [Combining Multiple Tools](#8-combining-multiple-tools)
9. [Learning Progress Tracker](#9-learning-progress-tracker)
10. [Challenge Investigation Template](#10-challenge-investigation-template)
11. [Common Beginner Mistakes](#11-common-beginner-mistakes)
12. [Supporting Resources](#12-supporting-resources)
13. [Limitations and Ethical Use](#13-limitations-and-ethical-use)

---

## 1. Learning Objectives

After completing these practice modules, learners
should be able to:

- Recognize common cryptographic and mathematical problems.
- Identify known and unknown mathematical variables.
- Select appropriate cryptography tools.
- Interpret mathematical notation.
- Perform fundamental number theory operations.
- Understand modular arithmetic.
- Analyze weak RSA implementations.
- Calculate educational RSA key parameters.
- Perform textbook RSA encryption and decryption.
- Investigate weaknesses in prime-factor selection.
- Understand Diffie-Hellman key exchange.
- Analyze basic XOR operations.
- Recognize classical cipher patterns.
- Distinguish encoding, encryption, and hashing.
- Verify mathematical and cryptographic results.
- Combine multiple tools to solve CTF challenges.
- Recognize the limitations of cryptographic analysis.

---

## 2. Getting Started

### Prerequisites

You will need:

- Python 3.
- A terminal or command prompt.
- A local copy of the Cryptography Tools repository.
- A Python virtual environment.
- The required Python dependencies.

No advanced mathematical background is required
to begin the introductory modules.

### Step 1: Download the Repository

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, download the repository as a ZIP file
from GitHub and extract it.

### Step 2: Create and Activate a Virtual Environment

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

For additional assistance, see:

[Python Virtual Environments: A Beginner's Guide](../troubleshooting/Python_Virtual_Environments.md)

### Step 3: Install Dependencies

From the main repository directory:

```bash
python -m pip install -r requirements.txt
```

This installs the external dependencies required
by the cryptography toolkit.

### Step 4: Select a Practice Module

Use the practice index below to select a topic.

Read the problem before revealing any hints
or solutions.

All execution commands should be run from the
main cryptography-tools directory unless otherwise
specified.

---

## 3. Complete Practice Index

The practice library currently contains 13 modules
covering mathematical foundations, RSA cryptography,
and applied CTF problem-solving.

### Part I: Number Theory Foundations

| Module | Practice Lab | Difficulty | Focus |
|---|---|---|---|
| 01 | [Prime Numbers](./01_Prime_Numbers.md) | Beginner | Identify and validate prime numbers. |
| 02 | [Prime Factorization](./02_Prime_Factorization.md) | Beginner | Decompose composite integers into prime factors. |
| 03 | [GCD and LCM](./03_GCD_and_LCM.md) | Beginner | Calculate greatest common divisors and least common multiples. |
| 04 | [Modular Arithmetic](./04_Modular_Arithmetic.md) | Beginner | Calculate remainders and understand modular relationships. |
| 05 | [Totient and Carmichael](./05_Totient_and_Carmichael.md) | Beginner–Intermediate | Calculate mathematical functions used in RSA. |
| 06 | [Modular Inverses](./06_Modular_Inverses.md) | Intermediate | Recover modular multiplicative inverses. |
| 07 | [Modular Exponentiation](./07_Modular_Exponentiation.md) | Intermediate | Calculate powers under a specified modulus. |

### Part II: RSA Cryptography

| Module | Practice Lab | Difficulty | Focus |
|---|---|---|---|
| 08 | [RSA Key Generation](./08_RSA_Key_Generation.md) | Intermediate | Construct educational RSA key parameters. |
| 09 | [RSA Encryption and Decryption](./09_RSA_Encryption_and_Decryption.md) | Intermediate | Perform textbook RSA operations. |
| 10 | [RSA Breaking](./10_RSA_Breaking.md) | Intermediate | Analyze weak RSA moduli and recover mathematical parameters. |
| 13 | [RSA Modulus Analysis](./13_RSA_Modulus_Analysis.md) | Beginner–Intermediate | Select between known-modulus and known-prime analysis. |

### Part III: Applied Cryptography and CTF Challenges

| Module | Practice Lab | Difficulty | Focus |
|---|---|---|---|
| 11 | [Mixed CTF Challenges](./11_Mixed_CTF_Challenges.md) | Intermediate | Combine multiple tools to solve cryptographic problems. |
| 12 | [Advanced CTF Challenges](./12_Advanced_CTF_Challenges.md) | Intermediate–Advanced | Investigate factorization methods, key exchange, encoding, XOR, hashing, and authenticated encryption. |

Difficulty classifications are relative to the
learning objectives of this repository.

---

## 4. Recommended Learning Pathway

The modules are numbered according to their
development sequence.

However, learners do not necessarily need to
complete them in numerical order.

### Stage 1: Mathematical Foundations

Complete:

- Module 01: Prime Numbers
- Module 02: Prime Factorization
- Module 03: GCD and LCM
- Module 04: Modular Arithmetic

### Stage 2: Cryptographic Mathematics

Complete:

- Module 05: Totient and Carmichael
- Module 06: Modular Inverses
- Module 07: Modular Exponentiation

### Stage 3: RSA Analysis

Complete:

- Module 13: RSA Modulus Analysis
- Module 08: RSA Key Generation
- Module 09: RSA Encryption and Decryption
- Module 10: RSA Breaking

### Stage 4: Applied Cryptography

Complete:

- Module 11: Mixed CTF Challenges
- Module 12: Advanced CTF Challenges

### Learning Pathway Overview

```mermaid
flowchart TD
    A["Stage 1: Mathematical Foundations"] --> B["Stage 2: Cryptographic Mathematics"]
    B --> C["RSA Modulus Analysis"]
    C --> D["RSA Key Generation"]
    D --> E["RSA Encryption and Decryption"]
    E --> F["RSA Breaking"]
    F --> G["Mixed CTF Challenges"]
    G --> H["Advanced CTF Challenges"]
    H --> I["Independent CTF Practice"]
```

Learners with previous mathematical or cryptographic
experience may begin at a later stage.

---

## 5. Tool Selection Reference

One of the most important skills in cryptographic
analysis is selecting the correct mathematical operation.

The following reference helps learners connect
problem characteristics with appropriate tools.

### Number Theory Tools

| If you need to... | Recommended Tool |
|---|---|
| Determine whether an integer is prime | [Prime Checker](../number-theory/prime_checker.py) |
| Recover the prime factors of an integer | [Prime Factorization](../number-theory/prime_factorization.py) |
| Determine whether two integers share a factor | [GCD Calculator](../number-theory/gcd_calculator.py) |
| Determine whether two integers are coprime | [GCD Calculator](../number-theory/gcd_calculator.py) |
| Calculate the smallest shared positive multiple | [LCM Calculator](../number-theory/lcm_calculator.py) |
| Calculate a remainder | [Modulo Calculator](../number-theory/modulo_calculator.py) |
| Count integers coprime to a modulus | [Totient Calculator](../number-theory/totient_calculator.py) |
| Calculate Carmichael's function | [Carmichael Calculator](../number-theory/carmichael_calculator.py) |
| Recover a modular multiplicative inverse | [Modular Inverse](../number-theory/modular_inverse.py) |
| Calculate a large modular power | [Modular Exponentiation](../number-theory/modular_exponentiation.py) |
| Calculate GCD and Bezout coefficients | [Extended Euclidean Algorithm](../number-theory/extended_euclidean.py) |
| Solve simultaneous modular congruences | [Chinese Remainder Theorem](../number-theory/chinese_remainder.py) |
| Determine whether an integer is an exact power | [Integer Root Calculator](../number-theory/integer_root.py) |

### RSA Cryptography Tools

| If you need to... | Recommended Tool |
|---|---|
| Recover unknown prime factors from n | [RSA Breaker — Mode 1](../RSA/rsa-breaker/rsa_breaker.py) |
| Calculate n from known p and q | [RSA Breaker — Mode 2](../RSA/rsa-breaker/rsa_breaker.py) |
| Calculate totient and Carmichael values from known primes | [RSA Breaker — Mode 2](../RSA/rsa-breaker/rsa_breaker.py) |
| Construct educational RSA key parameters | [RSA Key Generator](../RSA/rsa-operations/rsa_key_generator.py) |
| Encrypt a plaintext integer | [RSA Encryption](../RSA/rsa-operations/rsa_encrypt.py) |
| Recover a plaintext integer using a private exponent | [RSA Decryption](../RSA/rsa-operations/rsa_decrypt.py) |
| Investigate unusually close prime factors | [Fermat Factorization](../RSA/factorization/fermat_factorization.py) |
| Search for relatively small factors | [Pollard's Rho](../RSA/factorization/pollard_rho.py) |
| Investigate factors with suitable p - 1 structure | [Pollard's p - 1](../RSA/factorization/pollard_p_minus_1.py) |
| Investigate whether RSA moduli share a factor | [Shared Prime Detector](../RSA/factorization/shared_prime_detector.py) |

### Additional Cryptography Tools

| If you need to... | Recommended Tool |
|---|---|
| Calculate an educational shared secret | [Diffie-Hellman](../Diffie-Hellman/dh_exchange.py) |
| Apply or reverse XOR using a known key | [XOR Operations](../XOR/xor_bytes.py) |
| Investigate single-byte XOR ciphertext | [Single-Byte XOR Analysis](../XOR/single_byte_xor.py) |
| Work with classical substitution ciphers | [Classical Ciphers](../classical-ciphers/classical_cipher.py) |
| Perform authenticated AES encryption or decryption | [AES-GCM](../symmetric-cryptography/aes_gcm.py) |
| Generate or compare cryptographic digests | [Hash Calculator](../hashing/hash_calculator.py) |
| Convert between text, hexadecimal, Base64, binary, and integers | [Encoding Converter](../encoding/converter.py) |

A challenge may require more than one tool.

Do not assume that every cryptographic problem
can be solved using a single operation.

---

## 6. Cryptographic Problem-Solving Methodology

Before executing a tool, analyze the problem.

### Step 1: Identify the Available Information

Determine which values have been provided.

For example:

- Public modulus n.
- Prime factors p and q.
- Public exponent e.
- Private exponent d.
- Ciphertext.
- Plaintext.
- Cryptographic key.
- Hash digest.
- Encoded data.

### Step 2: Identify the Missing Information

Determine what the challenge requires you to recover
or calculate.

### Step 3: Identify the Mathematical Relationship

Ask which mathematical operation connects the
known information to the missing information.

For example:

$$n=pq$$

$$\varphi(n)=(p-1)(q-1)$$

$$d=e^{-1}\bmod\varphi(n)$$

### Step 4: Select an Appropriate Tool

Choose a tool based on the mathematical operation
required, rather than simply trying every available
script.

### Step 5: Execute the Tool

Enter the required information carefully.

Record the output.

### Step 6: Verify the Result

Whenever possible, independently verify the
mathematical relationship.

For example, after recovering RSA prime factors:

$$p \times q=n$$

### Step 7: Determine the Next Operation

Ask whether the result completes the challenge
or supplies an input required by another tool.

### Step 8: Evaluate the Limitations

Consider:

- Was the result complete?
- Was the result mathematically verified?
- Did the tool make assumptions?
- Was the selected approach appropriate?
- Could a more efficient approach have been used?

### Problem-Solving Workflow

```mermaid
flowchart TD
    A["Read the challenge"] --> B["Identify known information"]
    B --> C["Identify missing information"]
    C --> D["Identify mathematical relationship"]
    D --> E["Select appropriate tool"]
    E --> F["Execute tool"]
    F --> G["Verify result"]
    G --> H{"Challenge solved?"}
    H -->|Yes| I["Document findings"]
    H -->|No| J["Identify next required operation"]
    J --> D
```

---

## 7. Understanding the Challenge Structure

The practice modules use a guided problem-solving
approach.

### Challenge

The problem presents a mathematical or
cryptographic scenario.

Read the complete scenario before selecting
a tool.

### Tool Hint

The tool hint identifies an appropriate tool
or mathematical operation.

Attempt to select the tool independently before
revealing the hint.

### Solution

The solution explains the expected result
and, where appropriate, the mathematical reasoning.

### Verification

Verification demonstrates how to check the result
rather than accepting program output without question.

### Reflection

Reflection questions encourage learners to consider
why a particular operation was necessary and how
the same approach could apply to other problems.

### Example Challenge Format

A laboratory RSA implementation provides:

    n = 143

Recover the two prime factors.

<details>
<summary>Reveal Tool Hint</summary>

The modulus is known, but its prime factors are not.

Use RSA Breaker, Mode 1, or Prime Factorization.

</details>

<details>
<summary>Reveal Solution</summary>

    p = 11
    q = 13

Verification:

    11 × 13 = 143

</details>

### Reflection Question

Would integer factorization be necessary if both
prime factors had already been provided?

---

## 8. Combining Multiple Tools

Cryptographic challenges frequently require
several mathematical operations.

The output of one tool may become the input
of another.

### Example: Recovering a Textbook RSA Plaintext

A deliberately weak educational RSA implementation
provides:

    n = 3233
    e = 17
    c = 2790

The objective is to recover the original
plaintext integer.

### Step 1: Recover the Prime Factors

Use RSA Breaker, Mode 1.

```bash
python RSA/rsa-breaker/rsa_breaker.py
```

Select:

    1

Enter:

    n = 3233

Expected results:

    p = 53
    q = 61
    φ(n) = 3120
    λ(n) = 780

### Step 2: Calculate the Private Exponent

Use Modular Inverse.

```bash
python number-theory/modular_inverse.py
```

Calculate the inverse of 17 modulo 3120.

Expected result:

    d = 2753

### Step 3: Decrypt the Ciphertext

Use RSA Decryption.

```bash
python RSA/rsa-operations/rsa_decrypt.py
```

Provide:

    c = 2790
    d = 2753
    n = 3233

Expected plaintext integer:

    m = 65

### Step 4: Verify the Result

Use RSA Encryption.

```bash
python RSA/rsa-operations/rsa_encrypt.py
```

Provide:

    m = 65
    e = 17
    n = 3233

Expected ciphertext:

    c = 2790

The original ciphertext is reproduced,
confirming the mathematical relationship.

### Tool Combination Workflow

```mermaid
flowchart TD
    A["Known values: n, e, c"] --> B["RSA Breaker"]
    B --> C["Recovered p, q, and totient"]
    C --> D["Modular Inverse"]
    D --> E["Recovered private exponent d"]
    E --> F["RSA Decryption"]
    F --> G["Recovered plaintext m"]
    G --> H["RSA Encryption"]
    H --> I["Verify original ciphertext"]
```

This example uses deliberately small textbook
RSA parameters for educational purposes.

It does not demonstrate the ability to break
properly generated modern RSA keys.

---

## 9. Learning Progress Tracker

Copy this checklist into your own learning notes
to track your progress.

### Number Theory Foundations

- [ ] Module 01: Prime Numbers
- [ ] Module 02: Prime Factorization
- [ ] Module 03: GCD and LCM
- [ ] Module 04: Modular Arithmetic
- [ ] Module 05: Totient and Carmichael
- [ ] Module 06: Modular Inverses
- [ ] Module 07: Modular Exponentiation

### RSA Cryptography

- [ ] Module 13: RSA Modulus Analysis
- [ ] Module 08: RSA Key Generation
- [ ] Module 09: RSA Encryption and Decryption
- [ ] Module 10: RSA Breaking

### Applied Cryptography

- [ ] Module 11: Mixed CTF Challenges
- [ ] Module 12: Advanced CTF Challenges

### Practical Competencies

- [ ] I can identify the information provided in a challenge.
- [ ] I can identify the missing mathematical information.
- [ ] I can select an appropriate cryptography tool.
- [ ] I can explain why I selected that tool.
- [ ] I can interpret the output.
- [ ] I can verify mathematical results.
- [ ] I can combine multiple tools.
- [ ] I can recognize unsupported inputs.
- [ ] I can distinguish encoding, encryption, and hashing.
- [ ] I can explain the limitations of my approach.
- [ ] I can document a reproducible investigation.

Completion should reflect understanding,
not simply successful tool execution.

---

## 10. Challenge Investigation Template

Use the following template to document your
practice exercises and CTF investigations.

```text
CRYPTOGRAPHY CHALLENGE REPORT

Challenge:
Module:
Date:
Difficulty:

1. Problem Statement

2. Known Information

3. Missing Information

4. Mathematical Relationship

5. Selected Tool or Tools

6. Reason for Tool Selection

7. Execution Commands

8. Input Values

9. Observed Output

10. Mathematical Verification

11. Final Result

12. Limitations

13. Alternative Approaches

14. Lessons Learned
```

Recording your reasoning helps develop
reproducible cryptographic analysis skills.

It also creates a useful reference for future
CTF challenges and cybersecurity investigations.

---

## 11. Common Beginner Mistakes

| Mistake | Better Approach |
|---|---|
| Running tools before reading the challenge | Identify known and missing information first. |
| Trying every available script | Select a tool based on the mathematical relationship. |
| Attempting factorization when p and q are known | Use RSA Breaker, Mode 2. |
| Assuming every composite number is an RSA modulus | Verify the number and structure of its prime factors. |
| Confusing a modular inverse with ordinary division | Verify the inverse using modular multiplication. |
| Confusing Python exponentiation with XOR | Use ** for exponentiation and ^ for XOR. |
| Confusing encoding with encryption | Determine whether a secret key is involved. |
| Assuming hashing is reversible encryption | Recognize that cryptographic hashes are designed as one-way functions. |
| Treating a failed factorization as proof of security | Consider the algorithm, search limits, and input structure. |
| Accepting tool output without verification | Independently check mathematical relationships. |
| Revealing solutions before attempting a challenge | Attempt the problem before opening the hint or solution. |
| Using textbook RSA to protect real data | Use established, secure cryptographic implementations. |

Mistakes are part of the learning process.

Document unexpected results and investigate
their causes.

---

## 12. Supporting Resources

### Cryptography Tools

- [Complete Repository and Tool Index](../README.md)
- [Number Theory Tools](../number-theory/README.md)
- [RSA Cryptography](../RSA/README.md)
- [RSA Breaker](../RSA/rsa-breaker/README.md)
- [RSA Operations](../RSA/rsa-operations/README.md)
- [RSA Factorization](../RSA/factorization/README.md)
- [Diffie-Hellman](../Diffie-Hellman/)
- [XOR Operations](../XOR/)
- [Classical Ciphers](../classical-ciphers/)
- [Symmetric Cryptography](../symmetric-cryptography/)
- [Hashing](../hashing/)
- [Encoding](../encoding/)

### Study Guides

Each cryptographic tool is intended to have
a companion study guide located alongside
its Python source file.

Consult the complete study guide index in
the main repository README.

- [Complete Study Guide Index](../README.md)
- [RSA Study Guide: The Mathematics Behind RSA](../RSA/rsa-breaker/rsa_breaker_study_guide.md)

Read the relevant study guide before attempting
a challenge involving unfamiliar mathematical
or cryptographic concepts.

### Troubleshooting

- [Python Virtual Environments](../troubleshooting/Python_Virtual_Environments.md)

### Benchmarking

- [Performance Benchmarking](../benchmarks/)

Explore how different factorization algorithms
perform against different mathematical inputs.

### Automated Testing

- [Automated Tests](../tests/)

From the main repository directory:

```bash
python -m unittest discover -s tests -v
```

Automated tests help verify selected mathematical
operations and program behavior.

They do not constitute a comprehensive
cryptographic security audit.

---

## 13. Limitations and Ethical Use

The practice challenges in this repository are
designed for educational purposes, mathematical
experimentation, authorized security research,
and Capture the Flag competitions.

Many challenges deliberately use small integers,
weak keys, simplified algorithms, or insecure
historical cryptographic techniques.

These examples are intended to make mathematical
relationships and cryptographic weaknesses easier
to investigate.

They do not demonstrate that properly implemented
modern cryptographic systems can be compromised
using the same methods.

Only analyze cryptographic material that you own
or have explicit permission to investigate.

The educational tools must not be used as
production-grade cryptographic software.

---

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
