# Number Theory

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3  
**Category:** Mathematical Foundations of Cryptography

A collection of 12 educational Python tools exploring
number theory, modular arithmetic, mathematical algorithms,
and their applications in cryptography and cybersecurity.

Number theory provides the mathematical foundations
for many public-key cryptographic systems, including
RSA and Diffie-Hellman.

These tools allow learners to investigate mathematical
relationships, verify calculations, develop computational
thinking, and solve cryptography CTF challenges.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Complete Tool Index](#2-complete-tool-index)
3. [Study Guides](#3-study-guides)
4. [Mathematical Notation](#4-mathematical-notation)
5. [Requirements](#5-requirements)
6. [Installation](#6-installation)
7. [Running the Tools](#7-running-the-tools)
8. [Prime Numbers and Factorization](#8-prime-numbers-and-factorization)
9. [Greatest Common Divisor](#9-greatest-common-divisor)
10. [Least Common Multiple](#10-least-common-multiple)
11. [Modular Arithmetic](#11-modular-arithmetic)
12. [Euler's Totient Function](#12-eulers-totient-function)
13. [Carmichael's Function](#13-carmichaels-function)
14. [Modular Multiplicative Inverses](#14-modular-multiplicative-inverses)
15. [Modular Exponentiation](#15-modular-exponentiation)
16. [Extended Euclidean Algorithm](#16-extended-euclidean-algorithm)
17. [Chinese Remainder Theorem](#17-chinese-remainder-theorem)
18. [Integer Roots](#18-integer-roots)
19. [Choosing the Correct Tool](#19-choosing-the-correct-tool)
20. [Combining Multiple Tools](#20-combining-multiple-tools)
21. [CTF Applications](#21-ctf-applications)
22. [Recommended Learning Pathway](#22-recommended-learning-pathway)
23. [Practice with These Tools](#23-practice-with-these-tools)
24. [Related Resources](#24-related-resources)
25. [Limitations](#25-limitations)
26. [Troubleshooting](#26-troubleshooting)
27. [References](#27-references)
28. [Ethical Use](#28-ethical-use)

---

## 1. Overview

Number theory is a branch of mathematics concerned
with integers and their properties.

It investigates concepts such as:

- Prime and composite numbers.
- Divisibility.
- Factors and multiples.
- Greatest common divisors.
- Least common multiples.
- Modular arithmetic.
- Modular inverses.
- Integer powers and roots.
- Mathematical functions.
- Systems of congruences.

These concepts are particularly important in
public-key cryptography.

Modern cryptographic algorithms rely on mathematical
operations that are efficient to perform in one
direction but may be computationally difficult
to reverse without additional information.

The tools in this directory allow learners to
investigate these relationships through practical
Python implementations.

No advanced mathematical background is required
to begin using the introductory tools.

---

## 2. Complete Tool Index

### Fundamental Number Theory

| Tool | Purpose | Required Inputs |
|---|---|---|
| [Prime Checker](./prime_checker.py) | Determine whether an integer is prime. | n |
| [Prime Factorization](./prime_factorization.py) | Decompose an integer into prime factors. | n |
| [GCD Calculator](./gcd_calculator.py) | Calculate the greatest common divisor and investigate coprimality. | a, b |
| [LCM Calculator](./lcm_calculator.py) | Calculate the least common multiple. | a, b |
| [Modulo Calculator](./modulo_calculator.py) | Calculate a modular remainder. | a, n |

### Cryptographic Mathematics

| Tool | Purpose | Required Inputs |
|---|---|---|
| [Totient Calculator](./totient_calculator.py) | Calculate Euler's totient function. | n |
| [Carmichael Calculator](./carmichael_calculator.py) | Calculate Carmichael's function. | n |
| [Modular Inverse](./modular_inverse.py) | Calculate a modular multiplicative inverse. | a, n |
| [Modular Exponentiation](./modular_exponentiation.py) | Calculate a modular power efficiently. | Base, exponent, modulus |

### Advanced Number Theory

| Tool | Purpose | Required Information |
|---|---|---|
| [Extended Euclidean Algorithm](./extended_euclidean.py) | Calculate GCD and Bezout coefficients. | Two integers |
| [Chinese Remainder Theorem](./chinese_remainder.py) | Solve simultaneous modular congruences. | Remainders and moduli |
| [Integer Root Calculator](./integer_root.py) | Calculate integer roots and determine whether a value is an exact power. | Integer and root degree |

Additional documentation:

[Advanced Number Theory Tools](./Advanced_Tools.md)

---

## 3. Study Guides

Each Python tool has a companion study guide
located in the study-guides directory.

These guides explain the underlying mathematics,
notation, computational principles, practical
applications, and limitations of each tool.

### Fundamental Number Theory

| Tool | Companion Study Guide |
|---|---|
| Prime Checker | [Primality Testing](./study-guides/prime_checker_study_guide.md) |
| Prime Factorization | [Prime Factorization](./study-guides/prime_factorization_study_guide.md) |
| GCD Calculator | [Greatest Common Divisor](./study-guides/gcd_calculator_study_guide.md) |
| LCM Calculator | [Least Common Multiple](./study-guides/lcm_calculator_study_guide.md) |
| Modulo Calculator | [Modular Arithmetic](./study-guides/modulo_calculator_study_guide.md) |

### Cryptographic Mathematics

| Tool | Companion Study Guide |
|---|---|
| Totient Calculator | [Euler's Totient Function](./study-guides/totient_calculator_study_guide.md) |
| Carmichael Calculator | [Carmichael's Function](./study-guides/carmichael_calculator_study_guide.md) |
| Modular Inverse | [Modular Multiplicative Inverses](./study-guides/modular_inverse_study_guide.md) |
| Modular Exponentiation | [Modular Exponentiation](./study-guides/modular_exponentiation_study_guide.md) |

### Advanced Number Theory

| Tool | Companion Study Guide |
|---|---|
| Extended Euclidean Algorithm | [Extended Euclidean Algorithm](./study-guides/extended_euclidean_study_guide.md) |
| Chinese Remainder Theorem | [Chinese Remainder Theorem](./study-guides/chinese_remainder_study_guide.md) |
| Integer Root Calculator | [Integer Roots](./study-guides/integer_root_study_guide.md) |

### Comprehensive RSA Mathematics

Many of the mathematical concepts introduced
in these guides are connected through RSA.

[RSA Study Guide: The Mathematics Behind RSA](../RSA/rsa-breaker/rsa_breaker_study_guide.md)

---

## 4. Mathematical Notation

Learning to read mathematical notation is an
important part of understanding cryptography.

### Variables and Symbols

| Symbol | Name | Read Aloud | Meaning |
|---|---|---|---|
| n | Variable | En | Integer or modulus |
| p | Variable | Pee | Frequently a prime number |
| q | Variable | Cue | Frequently a prime number |
| φ | Phi | FYE or FEE | Euler's totient function |
| λ | Lambda | LAM-duh | Carmichael's function |
| ≡ | Congruence | Is congruent to | Modular equivalence |
| ≠ | Inequality | Does not equal | Different values |
| √ | Square root | Square root of | Second root |
| ∛ | Cube root | Cube root of | Third root |
| ⌊x⌋ | Floor | Floor of x | Greatest integer not exceeding x |
| mod | Modulo | Mod or modulo | Modular arithmetic |
| gcd | Greatest common divisor | G-C-D | Greatest shared positive divisor for inputs not both zero |
| lcm | Least common multiple | L-C-M | Smallest positive common multiple for positive inputs |
| a⁻¹ | Inverse | A inverse | Inverse under the relevant operation |

### Mathematical Notation and Python

| Mathematical Operation | Python Syntax |
|---|---|
| Multiplication | `a * b` |
| Exponentiation | `a ** b` |
| Modulo | `a % n` |
| Integer floor division | `a // b` |
| Equality comparison | `a == b` |
| Greatest common divisor | `math.gcd(a, b)` |
| Least common multiple | `math.lcm(a, b)` |
| Modular inverse | `pow(a, -1, n)` |
| Modular exponentiation | `pow(a, b, n)` |
| Integer square root | `math.isqrt(n)` |

Python uses the caret symbol for bitwise XOR,
not exponentiation.

### Pronunciation Reference

| Term | Approximate Pronunciation |
|---|---|
| Euler | OY-ler |
| Totient | TOH-shunt |
| Carmichael | kar-MY-kuhl |
| Euclidean | yoo-KLID-ee-un |
| Bezout | beh-ZOO |
| Congruence | KON-groo-uhns |
| Modulo | MOD-yuh-loh |
| Modulus | MOD-yuh-lus |
| Coprime | KOH-prime |
| Exponentiation | ek-spoh-nen-shee-AY-shun |
| Factorization | fak-ter-ih-ZAY-shun |

Regional pronunciation variations may occur.

---

## 5. Requirements

- Python 3.9 or later, compatible with installed dependencies.
- pip.
- SymPy for tools that require mathematical library support.
- A terminal or command prompt.
- A local copy of the repository.

Several tools use Python's standard library
and do not require external mathematical packages.

---

## 6. Installation

### Step 1: Download the Repository

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Alternatively, download the repository as a ZIP
file from GitHub and extract it.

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

To install dependencies for the complete toolkit:

```bash
python -m pip install -r requirements.txt
```

To install the dependencies for Number Theory only:

```bash
python -m pip install -r number-theory/requirements.txt
```

### Step 4: Verify SymPy Installation

```bash
python -c "import sympy; print(sympy.__version__)"
```

If a version number appears without an error,
SymPy is available to the current Python interpreter.

If you have already configured the repository
environment, there is no need to recreate it.

---

## 7. Running the Tools

All execution commands assume that you are
working from the main cryptography-tools directory.

Activate the virtual environment before running
tools that require external dependencies.

### Complete Command Reference

| Tool | Execution Command |
|---|---|
| Prime Checker | `python number-theory/prime_checker.py` |
| Prime Factorization | `python number-theory/prime_factorization.py` |
| GCD Calculator | `python number-theory/gcd_calculator.py` |
| LCM Calculator | `python number-theory/lcm_calculator.py` |
| Modulo Calculator | `python number-theory/modulo_calculator.py` |
| Totient Calculator | `python number-theory/totient_calculator.py` |
| Carmichael Calculator | `python number-theory/carmichael_calculator.py` |
| Modular Inverse | `python number-theory/modular_inverse.py` |
| Modular Exponentiation | `python number-theory/modular_exponentiation.py` |
| Extended Euclidean Algorithm | `python number-theory/extended_euclidean.py` |
| Chinese Remainder Theorem | `python number-theory/chinese_remainder.py` |
| Integer Root Calculator | `python number-theory/integer_root.py` |

Follow the prompts displayed by each program.

The examples in the following sections describe
expected mathematical results. Exact terminal
formatting may differ between tools.

---

## 8. Prime Numbers and Factorization

### Prime Checker

[Python Tool](./prime_checker.py) |
[Study Guide](./study-guides/prime_checker_study_guide.md)

A prime number is an integer greater than one
with exactly two positive divisors: one and itself.

Examples:

    2, 3, 5, 7, 11, 13, 17, 19

Composite numbers have additional positive divisors.

The number one is neither prime nor composite.

### Running the Tool

```bash
python number-theory/prime_checker.py
```

Example input:

    n = 157

Expected result:

    Prime: True

### Additional Examples

| Input | Expected Classification |
|---:|---|
| 1 | Neither prime nor composite |
| 2 | Prime |
| 17 | Prime |
| 21 | Composite |
| 157 | Prime |
| 199 | Prime |
| 31243 | Composite |

### Independent Python Verification

```python
from sympy import isprime

print(isprime(157))
```

Expected output:

    True

### Prime Factorization

[Python Tool](./prime_factorization.py) |
[Study Guide](./study-guides/prime_factorization_study_guide.md)

Prime factorization expresses a positive integer
greater than one as a product of prime numbers.

For example:

$$60=2^2\times3\times5$$

### Running the Tool

```bash
python number-theory/prime_factorization.py
```

Example input:

    n = 60

Expected factorization:

```text
{2: 2, 3: 1, 5: 1}
```

Each dictionary entry represents a prime factor
and its exponent.

### RSA Example

$$31243=157\times199$$

Recovering prime factors from a large composite
integer can be computationally difficult.

This difficulty is central to the security
assumptions underlying RSA.

### Independent Python Verification

```python
from sympy import factorint

print(factorint(60))
```

Expected output:

```text
{2: 2, 3: 1, 5: 1}
```

### Cryptographic Applications

- Validating suspected prime factors.
- Investigating weak RSA moduli.
- Identifying repeated prime factors.
- Understanding composite integer structure.
- Preparing inputs for other number theory tools.

---

## 9. Greatest Common Divisor

[Python Tool](./gcd_calculator.py) |
[Study Guide](./study-guides/gcd_calculator_study_guide.md)

The greatest common divisor, or GCD, is the
largest positive integer that divides two
integers without leaving a remainder, provided
they are not both zero.

### Worked Example

Factors of 21:

    1, 3, 7, 21

Factors of 35:

    1, 5, 7, 35

The greatest shared factor is seven.

$$\gcd(21,35)=7$$

### Running the Tool

```bash
python number-theory/gcd_calculator.py
```

Example inputs:

    a = 21
    b = 35

Expected result:

    GCD: 7

### Coprime Numbers

Two integers are coprime when their greatest
common divisor equals one.

$$\gcd(8,15)=1$$

Coprime integers do not need to be prime.

### Independent Python Verification

```python
from math import gcd

print(gcd(21, 35))
print(gcd(8, 15))
```

Expected output:

    7
    1

### Cryptographic Applications

- Validating RSA public exponents.
- Investigating shared prime factors.
- Determining whether modular inverses exist.
- Simplifying mathematical relationships.
- Supporting the Extended Euclidean Algorithm.

---

## 10. Least Common Multiple

[Python Tool](./lcm_calculator.py) |
[Study Guide](./study-guides/lcm_calculator_study_guide.md)

The least common multiple, or LCM, is the
smallest positive integer divisible by both
of two positive integers.

### Worked Example

Multiples of four:

    4, 8, 12, 16, 20

Multiples of six:

    6, 12, 18, 24

The smallest shared positive multiple is twelve.

$$\mathrm{lcm}(4,6)=12$$

### Relationship Between GCD and LCM

For positive integers:

$$\mathrm{lcm}(a,b)=\frac{ab}{\gcd(a,b)}$$

### Running the Tool

```bash
python number-theory/lcm_calculator.py
```

Example inputs:

    a = 156
    b = 198

Expected result:

    LCM: 5148

### Independent Python Verification

```python
from math import lcm

print(lcm(156, 198))
```

Expected output:

    5148

### Cryptographic Applications

The least common multiple is used when
calculating Carmichael's function for RSA
moduli composed of two distinct primes.

---

## 11. Modular Arithmetic

[Python Tool](./modulo_calculator.py) |
[Study Guide](./study-guides/modulo_calculator_study_guide.md)

Modular arithmetic investigates mathematical
relationships based on remainders.

A familiar example is a clock.

After twelve comes one rather than thirteen
on a conventional twelve-hour clock.

### Worked Example

Divide 47 by 6.

    47 = 6 × 7 + 5

The remainder is five.

$$47\bmod6=5$$

### Running the Tool

```bash
python number-theory/modulo_calculator.py
```

Example inputs:

    a = 47
    n = 6

Expected result:

    Remainder: 5

### Modular Congruence

Two integers are congruent modulo n when
their difference is divisible by n.

$$17\equiv2\pmod5$$

Both integers leave a remainder of two
when divided by five.

### Independent Python Verification

```python
print(47 % 6)
print(17 % 5 == 2 % 5)
```

Expected output:

    5
    True

### Cryptographic Applications

- RSA encryption and decryption.
- Diffie-Hellman key exchange.
- Classical alphabetic ciphers.
- Modular inverses.
- Modular exponentiation.
- Repeating-key indexing.

---

## 12. Euler's Totient Function

[Python Tool](./totient_calculator.py) |
[Study Guide](./study-guides/totient_calculator_study_guide.md)

Euler's totient function counts the positive
integers up to n that are coprime to n.

It is represented by:

$$\varphi(n)$$

### Prime Number Case

For a prime number p:

$$\varphi(p)=p-1$$

### RSA Modulus Case

For two distinct prime numbers:

$$n=pq$$

$$\varphi(n)=(p-1)(q-1)$$

### Running the Tool

```bash
python number-theory/totient_calculator.py
```

Example input:

    n = 143

Because:

$$143=11\times13$$

The totient is:

$$\varphi(143)=10\times12=120$$

Expected result:

    Totient: 120

### Independent Python Verification

```python
from sympy import totient

print(totient(143))
```

Expected output:

    120

### Cryptographic Applications

Euler's totient is frequently used in
educational RSA key generation and
private exponent calculations.

---

## 13. Carmichael's Function

[Python Tool](./carmichael_calculator.py) |
[Study Guide](./study-guides/carmichael_calculator_study_guide.md)

Carmichael's function identifies the smallest
positive exponent that produces one modulo n
for every integer coprime to n.

It is represented by:

$$\lambda(n)$$

For integers a coprime to n:

$$a^{\lambda(n)}\equiv1\pmod n$$

### RSA Modulus Case

For two distinct prime factors:

$$\lambda(n)=\mathrm{lcm}(p-1,q-1)$$

### Running the Tool

```bash
python number-theory/carmichael_calculator.py
```

Example input:

    n = 143

Because:

    p = 11
    q = 13

Calculate:

$$\lambda(143)=\mathrm{lcm}(10,12)$$

Expected result:

    Carmichael: 60

### Independent Python Verification

```python
from math import lcm

p = 11
q = 13

print(lcm(p - 1, q - 1))
```

Expected output:

    60

### Totient Versus Carmichael

| Function | Meaning | Result for n = 143 |
|---|---|---:|
| Euler's totient | Counts coprime residues | 120 |
| Carmichael's function | Smallest universal positive exponent | 60 |

For positive integers, Carmichael's function
divides Euler's totient.

The two functions are related but are not
generally identical.

---

## 14. Modular Multiplicative Inverses

[Python Tool](./modular_inverse.py) |
[Study Guide](./study-guides/modular_inverse_study_guide.md)

A modular multiplicative inverse is a value
that produces one when multiplied by another
value under a specified modulus.

$$ax\equiv1\pmod n$$

The inverse exists when a and n are coprime,
for a modulus greater than one.

$$\gcd(a,n)=1$$

### Running the Tool

```bash
python number-theory/modular_inverse.py
```

Example inputs:

    a = 7
    n = 120

Expected result:

    Inverse: 103

### Verification

$$7\times103=721$$

$$721\bmod120=1$$

### Independent Python Verification

```python
inverse = pow(7, -1, 120)

print(inverse)
print((7 * inverse) % 120)
```

Expected output:

    103
    1

### Cryptographic Applications

Modular inverses are particularly important
when calculating RSA private exponents.

For example:

$$d=e^{-1}\bmod\varphi(n)$$

This notation describes a modular inverse,
not ordinary division.

---

## 15. Modular Exponentiation

[Python Tool](./modular_exponentiation.py) |
[Study Guide](./study-guides/modular_exponentiation_study_guide.md)

Modular exponentiation calculates the remainder
of a power under a specified modulus.

$$r=a^b\bmod n$$

Computing the complete power before applying
the modulus can be unnecessarily expensive.

Efficient modular exponentiation avoids
constructing the entire intermediate power.

### Running the Tool

```bash
python number-theory/modular_exponentiation.py
```

Example inputs:

    Base = 13
    Exponent = 163
    Modulus = 31243

Expected result:

    16341

### Independent Python Verification

```python
print(pow(13, 163, 31243))
```

Expected output:

    16341

### Cryptographic Applications

- RSA encryption.
- RSA decryption.
- Diffie-Hellman public value calculation.
- Diffie-Hellman shared secret calculation.
- Primality testing.
- Mathematical verification.

Python's three-argument pow function is
particularly useful for modular exponentiation.

---

## 16. Extended Euclidean Algorithm

[Python Tool](./extended_euclidean.py) |
[Study Guide](./study-guides/extended_euclidean_study_guide.md)

The Euclidean Algorithm calculates the greatest
common divisor of two integers.

The Extended Euclidean Algorithm additionally
calculates integer coefficients satisfying
Bezout's identity.

$$ax+by=\gcd(a,b)$$

The values x and y are called Bezout coefficients.

### Worked Example

Consider:

    a = 240
    b = 46

One valid result is:

    gcd = 2
    x = -9
    y = 47

### Verification

$$240(-9)+46(47)=2$$

Different valid coefficient pairs may exist.

The important requirement is that the
mathematical identity is satisfied.

### Running the Tool

```bash
python number-theory/extended_euclidean.py
```

Provide the two integers requested by the program.

### Independent Python Verification

```python
from math import gcd

a = 240
b = 46

x = -9
y = 47

print(gcd(a, b))
print(a * x + b * y)
```

Expected output:

    2
    2

### Relationship to Modular Inverses

If a and n are coprime:

$$ax+ny=1$$

Reducing the equation modulo n produces:

$$ax\equiv1\pmod n$$

Therefore, x modulo n is a modular inverse of a.

### Cryptographic Applications

- Modular inverse calculation.
- RSA private exponent calculation.
- Solving linear integer equations.
- Understanding efficient number theory algorithms.
- Supporting other modular arithmetic techniques.

---

## 17. Chinese Remainder Theorem

[Python Tool](./chinese_remainder.py) |
[Study Guide](./study-guides/chinese_remainder_study_guide.md)

The Chinese Remainder Theorem, commonly
abbreviated CRT, allows a system of modular
congruences to be combined into a single
congruence under appropriate conditions.

### Worked Example

Find an integer x satisfying:

$$x\equiv2\pmod3$$

$$x\equiv3\pmod5$$

$$x\equiv2\pmod7$$

A solution is:

$$x=23$$

### Verification

$$23\bmod3=2$$

$$23\bmod5=3$$

$$23\bmod7=2$$

The combined modulus is:

$$3\times5\times7=105$$

Therefore:

$$x\equiv23\pmod{105}$$

### Running the Tool

```bash
python number-theory/chinese_remainder.py
```

Provide the remainders and moduli in the
format requested by the program.

For this example:

    Remainders: 2, 3, 2
    Moduli: 3, 5, 7

Expected mathematical result:

    x = 23
    Combined modulus = 105

### Independent Python Verification

```python
from sympy.ntheory.modular import crt

result = crt([3, 5, 7], [2, 3, 2])

print(result)
```

Expected output:

    (23, 105)

This independent example uses SymPy and does
not imply that the companion tool uses
the same implementation.

### Important Mathematical Condition

The standard CRT guarantees a unique solution
modulo the product of the moduli when the
moduli are pairwise coprime.

Systems with noncoprime moduli require
additional compatibility conditions.

Consult the companion study guide for the
conditions supported by the implementation.

### Cryptographic Applications

- Combining modular equations.
- Understanding efficient RSA computations.
- Investigating modular arithmetic challenges.
- Analyzing deliberately weak textbook RSA examples.
- Reconstructing integers from modular information.

---

## 18. Integer Roots

[Python Tool](./integer_root.py) |
[Study Guide](./study-guides/integer_root_study_guide.md)

An integer root calculation determines an
integer corresponding to a specified root
of a numerical value.

### Square Root

$$\sqrt{144}=12$$

### Cube Root

$$\sqrt[3]{125}=5$$

### Exact Powers

A number is an exact kth power when
an integer r exists such that:

$$r^k=n$$

### Nonexact Integer Roots

Consider:

$$\sqrt{20}$$

The exact square root is not an integer.

However:

$$4^2=16$$

$$5^2=25$$

The floor integer square root is four.

### Running the Tool

```bash
python number-theory/integer_root.py
```

Example values:

    Integer = 125
    Root degree = 3

Expected mathematical result:

    Root = 5
    Exact = True

### Additional Examples

| Integer | Root Degree | Floor Integer Root | Exact |
|---:|---:|---:|---|
| 144 | 2 | 12 | Yes |
| 125 | 3 | 5 | Yes |
| 126 | 3 | 5 | No |
| 256 | 4 | 4 | Yes |
| 1000 | 3 | 10 | Yes |

### Independent Python Verification

```python
from sympy import integer_nthroot

print(integer_nthroot(125, 3))
print(integer_nthroot(126, 3))
```

Expected output:

    (5, True)
    (5, False)

### Why Not Use Floating-Point Roots?

Floating-point arithmetic has limited precision.

Very large cryptographic integers may not
be represented exactly as floating-point values.

Integer-based root algorithms avoid this
precision problem.

### Cryptographic Applications

- Identifying exact powers.
- Investigating mathematical relationships.
- Supporting Fermat factorization.
- Analyzing deliberately weak low-exponent
  textbook RSA examples.
- Verifying integer calculations.

---

## 19. Choosing the Correct Tool

Selecting an appropriate mathematical operation
is a fundamental cryptographic problem-solving skill.

| If You Need To... | Use |
|---|---|
| Determine whether a number is prime | Prime Checker |
| Recover the prime factors of an integer | Prime Factorization |
| Find the greatest shared divisor | GCD Calculator |
| Determine whether integers are coprime | GCD Calculator |
| Find the smallest common multiple | LCM Calculator |
| Calculate a remainder | Modulo Calculator |
| Count integers coprime to a modulus | Totient Calculator |
| Calculate the smallest universal modular exponent | Carmichael Calculator |
| Find an inverse under a modulus | Modular Inverse |
| Calculate a large modular power | Modular Exponentiation |
| Find GCD and Bezout coefficients | Extended Euclidean Algorithm |
| Combine simultaneous modular equations | Chinese Remainder Theorem |
| Calculate an integer root or identify an exact power | Integer Root Calculator |

### Decision Workflow

```mermaid
flowchart TD
    A["Identify the mathematical problem"]
    A --> B{"What operation is required?"}
    B --> C["Prime analysis"]
    B --> D["Divisibility"]
    B --> E["Modular arithmetic"]
    B --> F["Advanced integer relationships"]
    C --> G["Prime Checker or Prime Factorization"]
    D --> H["GCD or LCM"]
    E --> I["Modulo, Totient, Carmichael, Inverse or Exponentiation"]
    F --> J["Extended Euclidean, CRT or Integer Root"]
    G --> K["Verify result"]
    H --> K
    I --> K
    J --> K
```

Before running a tool, identify the known
information, the missing information, and
the mathematical relationship connecting them.

---

## 20. Combining Multiple Tools

Number theory operations frequently form
part of a larger cryptographic workflow.

### Example: Understanding RSA Key Parameters

Consider the educational values:

    p = 157
    q = 199
    e = 163

### Step 1: Validate the Prime Factors

Use Prime Checker to investigate p and q.

Expected results:

    157 is prime
    199 is prime

### Step 2: Calculate the Modulus

$$n=157\times199=31243$$

Alternatively, use RSA Breaker, Mode 2.

### Step 3: Calculate Euler's Totient

Use Totient Calculator.

    n = 31243

Expected result:

    30888

### Step 4: Validate the Public Exponent

Use GCD Calculator.

    a = 163
    b = 30888

Expected result:

    GCD = 1

### Step 5: Calculate the Private Exponent

Use Modular Inverse.

    a = 163
    n = 30888

Expected result:

    d = 379

### Step 6: Verify the Inverse

$$163\times379=61777$$

$$61777\bmod30888=1$$

### Step 7: Perform Educational Encryption

Use Modular Exponentiation.

    Base = 13
    Exponent = 163
    Modulus = 31243

Expected result:

    16341

### Step 8: Perform Educational Decryption

Use Modular Exponentiation again.

    Base = 16341
    Exponent = 379
    Modulus = 31243

Expected result:

    13

### Combined Workflow

```mermaid
flowchart TD
    A["Known primes and public exponent"]
    A --> B["Prime Checker"]
    B --> C["Calculate modulus"]
    C --> D["Totient Calculator"]
    D --> E["GCD Calculator"]
    E --> F["Modular Inverse"]
    F --> G["Modular Exponentiation"]
    G --> H["Verify mathematical results"]
```

This example demonstrates how individual
mathematical operations contribute to RSA.

The small numerical parameters are deliberately
insecure and intended only for education.

---

## 21. CTF Applications

Number theory is particularly useful in
cryptography Capture the Flag challenges.

| Challenge Characteristic | Mathematical Approach |
|---|---|
| Unknown prime factors | Integer factorization |
| Suspected prime number | Primality testing |
| Two RSA moduli | Investigate common divisors |
| Known RSA prime factors | Calculate totient or Carmichael values |
| Unknown private exponent with known public exponent and totient | Modular inverse |
| Large modular power | Modular exponentiation |
| Several modular equations | Chinese Remainder Theorem |
| Suspected exact numerical power | Integer root calculation |
| Linear integer relationship | Extended Euclidean Algorithm |

### Recognizing Mathematical Clues

Look for references to:

- Prime numbers.
- Moduli.
- Public exponents.
- Private exponents.
- Congruences.
- Remainders.
- Coprime integers.
- Common factors.
- Exact powers.
- Modular inverses.
- Simultaneous equations.

These clues can help identify an appropriate
mathematical approach.

They do not guarantee that a particular
tool will solve the challenge.

### Problem-Solving Strategy

1. Identify the known values.
2. Identify the missing values.
3. Determine the mathematical relationship.
4. Select an appropriate tool.
5. Execute the calculation.
6. Verify the result.
7. Determine whether another operation is needed.
8. Document the reasoning and limitations.

---

## 22. Recommended Learning Pathway

### Stage 1: Mathematical Foundations

- Prime Checker.
- Prime Factorization.
- GCD Calculator.
- LCM Calculator.

### Stage 2: Modular Arithmetic

- Modulo Calculator.
- Totient Calculator.
- Carmichael Calculator.

### Stage 3: Cryptographic Operations

- Modular Inverse.
- Modular Exponentiation.

### Stage 4: Advanced Number Theory

- Extended Euclidean Algorithm.
- Chinese Remainder Theorem.
- Integer Root Calculator.

### Stage 5: Applied Cryptography

- RSA Breaker.
- RSA Operations.
- RSA Factorization.
- Diffie-Hellman.
- Cryptography CTF challenges.

### Learning Pathway Overview

```mermaid
flowchart TD
    A["Prime numbers"] --> B["Prime factorization"]
    B --> C["GCD and LCM"]
    C --> D["Modular arithmetic"]
    D --> E["Totient and Carmichael"]
    E --> F["Modular inverses"]
    F --> G["Modular exponentiation"]
    C --> H["Extended Euclidean Algorithm"]
    H --> F
    G --> I["Chinese Remainder Theorem"]
    G --> J["Integer roots"]
    I --> K["Applied cryptography"]
    J --> K
    K --> L["CTF challenges"]
```

Learners may adjust the sequence according
to their mathematical background.

---

## 23. Practice with These Tools

Apply the concepts through guided mathematical
exercises and CTF-style challenges.

### Fundamental Number Theory

| Module | Practice Lab |
|---:|---|
| 01 | [Prime Numbers](../practice-with-these-tools/01_Prime_Numbers.md) |
| 02 | [Prime Factorization](../practice-with-these-tools/02_Prime_Factorization.md) |
| 03 | [GCD and LCM](../practice-with-these-tools/03_GCD_and_LCM.md) |
| 04 | [Modular Arithmetic](../practice-with-these-tools/04_Modular_Arithmetic.md) |

### Cryptographic Mathematics

| Module | Practice Lab |
|---:|---|
| 05 | [Totient and Carmichael](../practice-with-these-tools/05_Totient_and_Carmichael.md) |
| 06 | [Modular Inverses](../practice-with-these-tools/06_Modular_Inverses.md) |
| 07 | [Modular Exponentiation](../practice-with-these-tools/07_Modular_Exponentiation.md) |

### Applied Cryptography

| Module | Practice Lab |
|---:|---|
| 08 | [RSA Key Generation](../practice-with-these-tools/08_RSA_Key_Generation.md) |
| 09 | [RSA Encryption and Decryption](../practice-with-these-tools/09_RSA_Encryption_and_Decryption.md) |
| 10 | [RSA Breaking](../practice-with-these-tools/10_RSA_Breaking.md) |
| 11 | [Mixed CTF Challenges](../practice-with-these-tools/11_Mixed_CTF_Challenges.md) |
| 12 | [Advanced CTF Challenges](../practice-with-these-tools/12_Advanced_CTF_Challenges.md) |
| 13 | [RSA Modulus Analysis](../practice-with-these-tools/13_RSA_Modulus_Analysis.md) |

[Explore All Practice Modules](../practice-with-these-tools/README.md)

### Learning Progress Tracker

- [ ] I understand prime and composite numbers.
- [ ] I can interpret prime factorizations.
- [ ] I can calculate and explain GCD.
- [ ] I can calculate and explain LCM.
- [ ] I understand modular arithmetic.
- [ ] I understand Euler's totient function.
- [ ] I understand Carmichael's function.
- [ ] I can calculate modular inverses.
- [ ] I can perform modular exponentiation.
- [ ] I understand Bezout's identity.
- [ ] I can solve simultaneous modular congruences.
- [ ] I can calculate and verify integer roots.
- [ ] I can select an appropriate mathematical tool.
- [ ] I can combine tools to solve cryptography challenges.
- [ ] I can explain the limitations of my approach.

---

## 24. Related Resources

### Cryptography Tools

| Resource | Purpose |
|---|---|
| [RSA Cryptography](../RSA/README.md) | Explore RSA mathematics and operations. |
| [RSA Breaker](../RSA/rsa-breaker/README.md) | Analyze RSA moduli and known prime factors. |
| [RSA Operations](../RSA/rsa-operations/README.md) | Perform educational RSA operations. |
| [RSA Factorization](../RSA/factorization/README.md) | Investigate alternative factorization algorithms. |
| [Diffie-Hellman](../Diffie-Hellman/README.md) | Explore modular exponentiation in key exchange. |
| [Classical Ciphers](../classical-ciphers/README.md) | Apply modular arithmetic to alphabetic transformations. |
| [Encoding](../encoding/README.md) | Investigate integer and byte representations. |

### Mathematical Documentation

- [Advanced Number Theory Tools](./Advanced_Tools.md)
- [The Mathematics Behind RSA](../RSA/rsa-breaker/rsa_breaker_study_guide.md)
- [Number Theory Study Guides](./study-guides/)

### Performance Benchmarking

[Factorization Benchmarks](../benchmarks/README.md)

[Factorization Benchmark Study Guide](../benchmarks/factorization_benchmark_study_guide.md)

Investigate how mathematical algorithms perform
under different input conditions.

### Automated Testing

[Automated Tests](../tests/README.md)

Run the repository test suite:

```bash
python -m unittest discover -s tests -v
```

Automated tests verify selected mathematical
operations and program behavior.

They do not prove correctness for every
possible input.

---

## 25. Limitations

### Educational Implementations

These tools are designed for mathematical
experimentation and cybersecurity education.

They are not production-grade cryptographic
software.

### Integer Factorization

Integer factorization can be computationally
expensive.

Search limits may prevent a complete
factorization from being recovered.

A search limit is not necessarily a
guaranteed execution-time limit.

### Modern RSA Security

The factorization tools cannot practically
factorize properly generated modern RSA
moduli using ordinary computing resources.

### Primality Testing

For sufficiently large integers, primality
testing may use probable-prime methods
rather than formal primality proofs.

### Incomplete Factorization

Some factorization algorithms may return
composite factors when a search is incomplete.

Verify the primality of returned factors
before treating them as prime.

### Modular Inverses

A modular multiplicative inverse does
not exist for every pair of integers.

For a modulus greater than one, the values
must be coprime.

### Chinese Remainder Theorem

The standard theorem requires pairwise
coprime moduli for its usual uniqueness
guarantee modulo their product.

The companion implementation may reject
unsupported or incompatible systems.

### Integer Roots

An integer root is not necessarily exact.

Verify whether the recovered root raised
to the specified power reproduces the
original integer.

### Computational Resources

Large integers may require substantial
processing time and memory.

Python also imposes configurable limits
on certain integer-to-string conversions.

### Mathematical Verification

Successful execution does not independently
prove that the selected mathematical
approach was appropriate.

Always verify the result and consider
the assumptions of the operation.

---

## 26. Troubleshooting

### Externally Managed Environment

Some Python installations prevent global
package installation and display:

```text
error: externally-managed-environment
```

Create and activate a
[Python virtual environment](../troubleshooting/Python_Virtual_Environments.md)
before installing dependencies.

### SymPy Not Found

If Python displays:

```text
ModuleNotFoundError: No module named 'sympy'
```

Activate the correct virtual environment.

Install the required dependencies:

```bash
python -m pip install -r number-theory/requirements.txt
```

### Invalid Numerical Input

Enter integers in the format requested
by the selected program.

Avoid decimal fractions, commas used as
thousands separators, and mathematical
expressions unless explicitly supported.

### No Modular Inverse Exists

Check whether the integer and modulus
are coprime.

Use the GCD Calculator to investigate.

If their GCD is greater than one,
a modular multiplicative inverse does
not exist.

### Factorization Appears Slow

Integer factorization may require
considerable computational effort.

Press Ctrl+C to interrupt an operation
if necessary.

Consider alternative factorization
algorithms when appropriate.

### Unexpected CRT Result

Verify:

- Each remainder.
- Each modulus.
- The ordering of corresponding values.
- Whether the moduli are pairwise coprime.
- Whether the system satisfies the required
  compatibility conditions.

### Unexpected Integer Root

Check whether the number is an exact
power of an integer.

A floor integer root may be returned
when an exact root does not exist.

### Python File Not Found

Confirm that you are working from the
main cryptography-tools directory.

On macOS or Linux:

```bash
pwd
ls number-theory
```

Confirm that the required Python script
appears in the directory.

### Incorrect Mathematical Result

Review the input values, operation,
mathematical assumptions, and expected
output.

Where possible, independently verify
the result using Python or manual
calculations.

---

## 27. References

### Python Documentation

- [Python Mathematical Functions](https://docs.python.org/3/library/math.html)
- [Python Built-in Functions](https://docs.python.org/3/library/functions.html)
- [Python Numeric Types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)

### SymPy Documentation

- [SymPy Number Theory](https://docs.sympy.org/latest/modules/ntheory.html)
- [SymPy Modular Arithmetic](https://docs.sympy.org/latest/modules/ntheory.html#module-sympy.ntheory.modular)

### Cryptographic Standards

- [RFC 8017: RSA Cryptography Specifications](https://www.rfc-editor.org/rfc/rfc8017)

### Mathematical and Cryptographic Learning

- [CryptoHack](https://cryptohack.org/)
- [Cryptopals Cryptography Challenges](https://cryptopals.com/)
- [Wolfram MathWorld](https://mathworld.wolfram.com/)

### Recommended Reading

- Burton, David M. Elementary Number Theory.
- Rosen, Kenneth H. Elementary Number Theory and Its Applications.
- Paar, Christof, and Jan Pelzl. Understanding Cryptography.
- Menezes, Alfred J., Paul C. van Oorschot, and Scott A. Vanstone. Handbook of Applied Cryptography.

---

## 28. Ethical Use

These tools are intended for:

- Mathematical education.
- Cybersecurity education.
- Authorized security research.
- Capture the Flag challenges.
- Laboratory environments.
- Computational experimentation.
- Understanding cryptographic security assumptions.

Only analyze cryptographic material that
you own or have explicit permission
to investigate.

These tools must not be used as substitutes
for established production cryptographic
implementations.

---

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
