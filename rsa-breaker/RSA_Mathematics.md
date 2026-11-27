# The Mathematics Behind RSA

**Author:** GhostParticle404  
**Series:** Cryptography Tools  
**Level:** Beginner to Intermediate  
**Companion Tool:** [RSA Breaker](./README.md)

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Prime Numbers](#2-prime-numbers)
3. [Composite Numbers](#3-composite-numbers)
4. [Integer Factorization](#4-integer-factorization)
5. [Greatest Common Divisor](#5-greatest-common-divisor)
6. [Coprime Numbers](#6-coprime-numbers)
7. [Modular Arithmetic](#7-modular-arithmetic)
8. [Euler's Totient Function](#8-eulers-totient-function)
9. [Least Common Multiple](#9-least-common-multiple)
10. [Carmichael's Function](#10-carmichaels-function)
11. [Modular Multiplicative Inverse](#11-modular-multiplicative-inverse)
12. [RSA Key Generation](#12-rsa-key-generation)
13. [RSA Encryption](#13-rsa-encryption)
14. [RSA Decryption](#14-rsa-decryption)
15. [Why RSA Works](#15-why-rsa-works)
16. [Breaking Weak RSA](#16-breaking-weak-rsa)
17. [What Can We Recover from n Alone?](#17-what-can-we-recover-from-n-alone)
18. [Computational Complexity](#18-computational-complexity)
19. [Factorization Algorithms](#19-factorization-algorithms)
20. [Modern RSA Security](#20-modern-rsa-security)
21. [Quantum Computing](#21-quantum-computing)
22. [Python Mathematics Reference](#22-python-mathematics-reference)
23. [Practice Exercises](#23-practice-exercises)
24. [Answer Key](#24-answer-key)
25. [Glossary](#25-glossary)
26. [References](#26-references)

---

## 1. Introduction

RSA is a public-key cryptographic algorithm built upon
principles from number theory.

Number theory is the branch of mathematics concerned
with integers and their relationships.

RSA stands for Rivest-Shamir-Adleman, named after
Ronald Rivest, Adi Shamir, and Leonard Adleman.

Understanding RSA requires several mathematical concepts:

- Prime numbers
- Integer factorization
- Greatest common divisors
- Modular arithmetic
- Euler's totient function
- Carmichael's function
- Modular multiplicative inverses
- Modular exponentiation

This guide introduces these concepts individually before
combining them into a complete RSA example.

The accompanying RSA Breaker tool demonstrates how
recovering the prime factors of a weak RSA modulus
exposes important mathematical information.

---

## 2. Prime Numbers

A prime number is an integer greater than 1 with exactly
two positive divisors: 1 and itself.

Examples:

    2, 3, 5, 7, 11, 13, 17, 19, 23

The number 13 is prime because it can only be divided
evenly by 1 and 13.

The number 15 is not prime because it can also be
divided evenly by 3 and 5.

### Python Example

```python
from sympy import isprime

print(isprime(13))
print(isprime(15))
```

Output:

    True
    False

In conventional two-prime RSA, two large distinct
prime numbers are selected during key generation.

They are represented by p and q.

---

## 3. Composite Numbers

A composite number is a positive integer greater than
1 that has more than two positive divisors.

Examples:

    15 = 3 × 5
    21 = 3 × 7
    35 = 5 × 7

A number that is the product of exactly two primes
is called a semiprime.

For example:

    143 = 11 × 13

An ordinary two-prime RSA modulus is a semiprime.

The numbers 0 and 1 are neither prime nor composite.

---

## 4. Integer Factorization

Integer factorization is the process of decomposing
an integer into its factors.

Prime factorization expresses an integer as a product
of prime numbers.

For example:

    60 = 2 × 2 × 3 × 5

This can also be written as:

$$60 = 2^2 \times 3 \times 5$$

The Fundamental Theorem of Arithmetic states that
every integer greater than 1 has a unique prime
factorization, apart from the ordering of its factors.

### Application to RSA

Consider:

$$n = p \times q$$

Given:

    n = 31243

The prime factorization is:

$$31243 = 157 \times 199$$

Therefore:

    p = 157
    q = 199

### Python Example

```python
from sympy import factorint

print(factorint(31243))
```

Output:

    {157: 1, 199: 1}

The dictionary indicates that both prime factors
appear exactly once.

### Why Factorization Matters

Multiplying two large prime numbers is computationally
efficient.

Recovering the original prime numbers from their
product can be extremely difficult.

RSA relies on this difference in computational difficulty.

---

## 5. Greatest Common Divisor

The greatest common divisor, abbreviated GCD, is the
largest positive integer that divides two integers
without leaving a remainder.

Consider 12 and 18.

Factors of 12:

    1, 2, 3, 4, 6, 12

Factors of 18:

    1, 2, 3, 6, 9, 18

The largest shared factor is 6.

$$\gcd(12,18)=6$$

### Python Example

```python
from math import gcd

print(gcd(12, 18))
```

Output:

    6

The GCD helps determine whether a modular inverse
exists and whether an RSA public exponent is valid.

---

## 6. Coprime Numbers

Two integers are coprime, or relatively prime, when
their greatest common divisor is 1.

For example:

$$\gcd(8,15)=1$$

Neither 8 nor 15 is prime, but they are coprime
to each other.

For the RSA example used throughout this guide:

$$\gcd(163,30888)=1$$

This relationship allows us to calculate a modular
multiplicative inverse.

---

## 7. Modular Arithmetic

Modular arithmetic is arithmetic based on remainders.

For example:

$$17 \bmod 5 = 2$$

Because:

    17 = (5 × 3) + 2

The remainder is 2.

### The Clock Analogy

A 12-hour clock is an example of modular arithmetic.

If it is 10 o'clock and four hours pass:

$$(10+4)\bmod12=2$$

The clock displays 2 o'clock.

Modular arithmetic allows values to wrap around
after reaching a particular modulus.

### Python Example

Python uses the percent symbol for modulo operations.

```python
print(17 % 5)
print((10 + 4) % 12)
```

Output:

    2
    2

RSA uses modular arithmetic extensively during
encryption, decryption, and key generation.

---

## 8. Euler's Totient Function

Euler's totient function is represented by:

$$\varphi(n)$$

It counts the positive integers from 1 through n
that are coprime to n.

### Example: The Totient of 10

The integers coprime to 10 are:

    1, 3, 7, 9

Therefore:

$$\varphi(10)=4$$

### Totient of a Prime

For a prime number p:

$$\varphi(p)=p-1$$

Every positive integer smaller than p is coprime to p.

### Totient of an RSA Modulus

For two distinct primes:

$$n=pq$$

The totient is:

$$\varphi(n)=(p-1)(q-1)$$

Using our example:

    p = 157
    q = 199

$$\varphi(n)=156 \times 198$$

$$\varphi(n)=30888$$

### Why Does This Formula Work?

Among the integers from 1 through n, we must exclude
the multiples of p and q.

There are q multiples of p and p multiples of q.

The number n is counted in both groups, so it must
be added back once.

$$\varphi(n)=n-p-q+1$$

Substituting n = pq:

$$\varphi(n)=pq-p-q+1$$

Factoring the expression gives:

$$\varphi(n)=(p-1)(q-1)$$

### Python Example

```python
p = 157
q = 199

phi = (p - 1) * (q - 1)

print(phi)
```

Output:

    30888

---

## 9. Least Common Multiple

The least common multiple, abbreviated LCM, is the
smallest positive integer divisible by two integers.

Consider 4 and 6.

Multiples of 4:

    4, 8, 12, 16, 20

Multiples of 6:

    6, 12, 18, 24

The smallest shared positive multiple is 12.

$$\operatorname{lcm}(4,6)=12$$

The relationship between GCD and LCM is:

$$\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)}$$

Using our RSA example:

$$\gcd(156,198)=6$$

$$\operatorname{lcm}(156,198)=\frac{30888}{6}$$

$$\operatorname{lcm}(156,198)=5148$$

### Python Example

```python
from math import lcm

print(lcm(156, 198))
```

Output:

    5148

---

## 10. Carmichael's Function

Carmichael's function is represented by:

$$\lambda(n)$$

It identifies the smallest positive exponent k such
that every integer a coprime to n satisfies:

$$a^k \equiv 1 \pmod n$$

For an RSA modulus composed of two distinct primes:

$$\lambda(n)=\operatorname{lcm}(p-1,q-1)$$

Using our example:

$$\lambda(n)=\operatorname{lcm}(156,198)$$

$$\lambda(n)=5148$$

Compare the two functions:

| Function | Result |
|---|---:|
| Euler's totient | 30888 |
| Carmichael's function | 5148 |

Carmichael's function divides Euler's totient.

Modern RSA specifications use Carmichael's function
to define the relationship between the public and
private exponents.

Introductory RSA examples frequently use Euler's
totient instead.

Both approaches can produce valid RSA private exponents
when the necessary mathematical conditions are satisfied.

---

## 11. Modular Multiplicative Inverse

A modular multiplicative inverse is a number that
produces a remainder of 1 when multiplied by another
number under a specified modulus.

For example:

$$3 \times 7=21$$

$$21\bmod10=1$$

Therefore, 7 is the modular multiplicative inverse
of 3 modulo 10.

A modular inverse exists when the original number
and the modulus are coprime.

### Application to RSA

RSA uses a public exponent e and a private exponent d.

In the introductory totient-based formulation:

$$ed\equiv1\pmod{\varphi(n)}$$

Given:

    e = 163
    φ(n) = 30888

We need to find d such that:

$$(163 \times d)\bmod30888=1$$

The answer is:

    d = 379

Verification:

    163 × 379 = 61777
    61777 mod 30888 = 1

### Python Example

```python
d = pow(163, -1, 30888)

print(d)
```

Output:

    379

The negative exponent in Python's three-argument
pow function requests a modular inverse.

It does not calculate an ordinary negative power.

---

## 12. RSA Key Generation

This section uses a simplified educational example
from TryHackMe's Public Key Cryptography Basics room.

### Step 1: Select Two Prime Numbers

    p = 157
    q = 199

### Step 2: Calculate the Public Modulus

$$n=pq$$

$$n=157 \times 199=31243$$

### Step 3: Calculate Euler's Totient

$$\varphi(n)=(p-1)(q-1)$$

$$\varphi(n)=30888$$

### Step 4: Select the Public Exponent

Choose e such that:

$$1<e<\varphi(n)$$

And:

$$\gcd(e,\varphi(n))=1$$

For this example:

    e = 163

### Step 5: Calculate the Private Exponent

$$d=e^{-1}\bmod\varphi(n)$$

The result is:

    d = 379

### Step 6: Construct the Keys

Public key:

    (n, e) = (31243, 163)

Simplified private key:

    (n, d) = (31243, 379)

### Public and Private Information

| Variable | Value | Classification |
|---|---:|---|
| p | 157 | Secret |
| q | 199 | Secret |
| n | 31243 | Public |
| e | 163 | Public |
| d | 379 | Secret |
| φ(n) | 30888 | Sensitive |
| λ(n) | 5148 | Sensitive |

Production RSA private keys generally contain
additional parameters used to improve efficiency.

---

## 13. RSA Encryption

Suppose Alice wants to send Bob the integer:

    m = 13

Bob's public key is:

    n = 31243
    e = 163

The textbook RSA encryption formula is:

$$c=m^e\bmod n$$

Where:

- m is the original message.
- e is the public exponent.
- n is the public modulus.
- c is the ciphertext.

Substituting the values:

$$c=13^{163}\bmod31243$$

The result is:

    c = 16341

### Python Example

```python
c = pow(13, 163, 31243)

print(c)
```

Output:

    16341

Python's three-argument pow function performs modular
exponentiation efficiently without first constructing
the entire intermediate power.

---

## 14. RSA Decryption

Bob receives:

    c = 16341

His private key contains:

    n = 31243
    d = 379

The textbook RSA decryption formula is:

$$m=c^d\bmod n$$

Substituting the values:

$$m=16341^{379}\bmod31243$$

The result is:

    m = 13

### Python Example

```python
m = pow(16341, 379, 31243)

print(m)
```

Output:

    13

The original message has been recovered.

Real-world RSA encryption requires secure encoding
and padding, such as RSA-OAEP.

Textbook RSA must not be used to protect real data.

---

## 15. Why RSA Works

The relationship between the public and private
exponents is central to RSA.

We selected d so that:

$$ed=1+k\varphi(n)$$

For some integer k.

In our example:

$$163 \times 379=1+2(30888)$$

Euler's theorem states that if m and n are coprime:

$$m^{\varphi(n)}\equiv1\pmod n$$

During encryption and decryption:

$$c=m^e\bmod n$$

$$c^d\equiv m^{ed}\pmod n$$

Substituting the relationship between e and d:

$$m^{ed}=m^{1+k\varphi(n)}$$

This can be rewritten as:

$$m(m^{\varphi(n)})^k$$

By Euler's theorem:

$$m(m^{\varphi(n)})^k\equiv m\pmod n$$

The original message is recovered.

This simplified explanation assumes that m and n
are coprime.

The general RSA correctness proof also covers
non-coprime messages using modular arithmetic over
p and q and the Chinese Remainder Theorem.

---

## 16. Breaking Weak RSA

The RSA modulus n is publicly available.

The original prime factors p and q are secret.

If the modulus can be factorized, the following
mathematical information becomes available:

```mermaid
flowchart TD
    A["Public modulus n = 31243"] --> B["Integer factorization"]
    B --> C["p = 157"]
    B --> D["q = 199"]
    C --> E["Euler's totient = 30888"]
    D --> E
    C --> F["Carmichael's function = 5148"]
    D --> F
    E --> G["RSA Breaker completes analysis"]
    F --> G
    G --> H["Additional input: public exponent e"]
    H --> I["Potential private exponent recovery"]
```

The difficult step is recovering p and q.

Once the factors are known, calculating the totient
and Carmichael values is relatively inexpensive.

If the public exponent is also known, a corresponding
private exponent can be calculated.

RSA Breaker stops after modulus analysis.

It does not recover a private exponent or decrypt
ciphertext.

---

## 17. What Can We Recover from n Alone?

RSA Breaker requires only one input.

If factorization succeeds, the following values
can be recovered:

| Value | Recoverable from n alone? |
|---|---|
| Prime factor p | Yes |
| Prime factor q | Yes |
| Euler's totient | Yes |
| Carmichael's function | Yes |
| Public exponent e | Not uniquely |
| Private exponent d | Not uniquely |
| Original plaintext | No |

The public exponent cannot be uniquely determined
from the modulus alone.

Although 65537 is commonly used as a public exponent,
it must not be assumed without verification.

The program deliberately does not assume an exponent.

---

## 18. Computational Complexity

Computational complexity concerns the resources
required to solve a computational problem.

These resources include:

- Execution time
- Memory
- Processing power

### Multiplication Versus Factorization

Multiplying two large integers is computationally
efficient.

Recovering the original prime factors can be
considerably more difficult.

The mathematical difficulty depends on the size
and structure of the prime factors.

### RSA Key Sizes

| Modulus Size | Approximate Maximum Decimal Digits |
|---:|---:|
| 512 bits | 155 |
| 1024 bits | 309 |
| 2048 bits | 617 |
| 3072 bits | 925 |
| 4096 bits | 1234 |

A 2048-bit RSA modulus contains approximately
617 decimal digits.

Its prime factors are typically around 1024 bits
each, or approximately 308 to 309 decimal digits.

Python can represent these integers without difficulty.

Representing an integer and factorizing it are
fundamentally different computational problems.

### An Important Distinction

No efficient general-purpose classical algorithm
is currently known for factoring sufficiently
large, appropriately generated RSA moduli.

This is not a mathematical proof that an efficient
classical factorization algorithm cannot exist.

---

## 19. Factorization Algorithms

### Trial Division

Trial division tests whether an integer is divisible
by smaller candidate factors.

It is simple but becomes inefficient as the
smallest prime factor grows.

### Fermat Factorization

Fermat factorization expresses an odd composite
integer as a difference of two squares:

$$n=a^2-b^2$$

Because:

$$a^2-b^2=(a-b)(a+b)$$

This method can be effective when the prime factors
are unusually close together.

### Pollard's Rho

Pollard's rho is a probabilistic factorization
algorithm that uses modular arithmetic and cycle
detection to search for nontrivial factors.

It is particularly useful for finding relatively
small prime factors.

### Pollard's p - 1

This algorithm exploits mathematical properties
of a prime factor p when p - 1 has sufficiently
small prime factors.

### Elliptic Curve Method

The elliptic curve method, or ECM, uses elliptic
curve arithmetic to search for prime factors.

Its effectiveness depends significantly on the
size of the factor being sought.

### General Number Field Sieve

The General Number Field Sieve, or GNFS, is the
fastest known general-purpose classical factorization
algorithm for sufficiently large integers without
special mathematical structure.

### What Does RSA Breaker Use?

RSA Breaker delegates factorization to SymPy:

```python
factorint(n, limit=1000000)
```

SymPy can use techniques including trial division,
Pollard's rho, and Pollard's p - 1.

The exact behavior depends on the input, configuration,
and installed SymPy version.

The program does not independently implement these
factorization algorithms.

The configured limit is not a strict execution-time
limit and does not guarantee complete factorization.

---

## 20. Modern RSA Security

RSA security depends on more than key length.

Secure implementations require:

- Sufficiently large prime numbers.
- Cryptographically secure random number generation.
- Appropriate prime selection.
- Protection of private key material.
- Secure padding and encoding.
- Protection against implementation vulnerabilities.
- Appropriate key management.

RSA may be compromised through weaknesses other
than general integer factorization.

Examples include:

- Poor random number generation.
- Shared prime factors.
- Implementation errors.
- Side-channel vulnerabilities.
- Padding-related weaknesses.

Recovering the factors of a small educational
modulus does not demonstrate the ability to break
properly generated modern RSA keys.

Similarly, an unsuccessful factorization attempt
does not prove that a modulus is secure.

---

## 21. Quantum Computing

Shor's algorithm demonstrates that a sufficiently
capable fault-tolerant quantum computer could
factorize integers efficiently.

This creates a long-term security concern for RSA.

However, the existence of Shor's algorithm does
not establish that currently available quantum
computers can practically factorize RSA-2048 keys.

Post-quantum cryptography seeks to provide security
against both classical and quantum attacks.

---

## 22. Python Mathematics Reference

The following operations are useful when studying
RSA and number theory.

| Operation | Python |
|---|---|
| Multiplication | `p * q` |
| Exponentiation | `a ** b` |
| Modulo | `a % n` |
| Greatest common divisor | `gcd(a, b)` |
| Least common multiple | `lcm(a, b)` |
| Prime factorization | `factorint(n)` |
| Primality testing | `isprime(n)` |
| Modular inverse | `pow(e, -1, phi)` |
| Modular exponentiation | `pow(m, e, n)` |
| Binary bit length | `n.bit_length()` |
| Decimal digit count | `len(str(n))` |

### Required Imports

```python
from math import gcd, lcm
from sympy import factorint, isprime
```

### Complete Educational Calculation

```python
from math import gcd, lcm
from sympy import factorint

n = 31243

factors = factorint(n)

p, q = sorted(factors)

phi = (p - 1) * (q - 1)
lam = lcm(p - 1, q - 1)

e = 163
d = pow(e, -1, phi)

m = 13
c = pow(m, e, n)
recovered = pow(c, d, n)

print("Modulus:", n)
print("Prime factors:", p, q)
print("Euler's totient:", phi)
print("Carmichael's function:", lam)
print("Public exponent:", e)
print("Private exponent:", d)
print("Ciphertext:", c)
print("Recovered message:", recovered)
```

Expected output:

    Modulus: 31243
    Prime factors: 157 199
    Euler's totient: 30888
    Carmichael's function: 5148
    Public exponent: 163
    Private exponent: 379
    Ciphertext: 16341
    Recovered message: 13

This is a documentation example, not an additional
script distributed with RSA Breaker.

---

## 23. Practice Exercises

### Exercise 1: Prime Factorization

Factorize:

    n = 143

Identify p and q.

### Exercise 2: Euler's Totient

Using the factors from Exercise 1, calculate φ(n).

### Exercise 3: Carmichael's Function

Using the same factors, calculate λ(n).

### Exercise 4: Greatest Common Divisor

Determine whether 7 and 120 are coprime.

### Exercise 5: Modular Arithmetic

Calculate:

    47 mod 6

### Exercise 6: Modular Inverse

Find the multiplicative inverse of 7 modulo 120.

### Exercise 7: RSA Key Generation

Given:

    p = 53
    q = 61
    e = 17

Calculate:

- n
- Euler's totient
- Carmichael's function
- d using Euler's totient

### Exercise 8: RSA Encryption

Using the public key from Exercise 7, encrypt:

    m = 65

### Exercise 9: RSA Decryption

Decrypt the ciphertext from Exercise 8.

### Exercise 10: Practical Investigation

Run RSA Breaker using:

    n = 1000036000099

Record:

- Decimal digits
- Bit length
- Prime factors
- Euler's totient
- Carmichael's function
- Factorization time

Explain why successfully factorizing this modulus
does not imply that RSA-2048 can be compromised.

---

## 24. Answer Key

<details>
<summary>Click to reveal answers</summary>

1. p = 11, q = 13
2. φ(n) = 120
3. λ(n) = 60
4. Yes. gcd(7, 120) = 1
5. 5
6. 103
7. n = 3233; φ(n) = 3120; λ(n) = 780; d = 2753
8. c = 2790
9. m = 65
10. p = 1000003; q = 1000033.
    The modulus contains 13 decimal digits and 40 bits.
    Calculate the totient and Carmichael values using
    the formulas in this guide and compare them with
    the program's output. Execution time varies.

</details>

---

## 25. Glossary

| Term | Definition |
|---|---|
| Asymmetric cryptography | Cryptography using mathematically related public and private keys |
| Ciphertext | Encrypted representation of a message |
| Composite number | Integer greater than 1 with more than two positive divisors |
| Coprime | Integers whose greatest common divisor is 1 |
| Exponent | Number indicating a mathematical power |
| Factorization | Decomposition of an integer into factors |
| GCD | Greatest common divisor |
| LCM | Least common multiple |
| Modulus | Integer defining a modular arithmetic system |
| Modular inverse | Multiplicative inverse under a modulus |
| Number theory | Mathematical study of integers |
| Plaintext | Original unencrypted information |
| Prime number | Integer greater than 1 with exactly two positive divisors |
| Private key | Secret cryptographic key material |
| Public key | Cryptographic key material that can be distributed |
| RSA | Rivest-Shamir-Adleman cryptographic algorithm |
| Semiprime | Product of exactly two primes |
| Totient | Count of positive integers coprime to a given integer within its defined range |

---

## 26. References

### Foundational Research

Rivest, R. L., Shamir, A., & Adleman, L. (1978).
A Method for Obtaining Digital Signatures and
Public-Key Cryptosystems.
Communications of the ACM, 21(2), 120–126.

https://doi.org/10.1145/359340.359342

### Technical Specifications

RFC 8017 — PKCS #1: RSA Cryptography Specifications

https://www.rfc-editor.org/rfc/rfc8017

### Python Documentation

Python Built-in Functions

https://docs.python.org/3/library/functions.html

Python Mathematical Functions

https://docs.python.org/3/library/math.html

### SymPy Documentation

Number Theory

https://docs.sympy.org/latest/modules/ntheory.html

### Practical Learning

TryHackMe — Public Key Cryptography Basics

TryHackMe — Cryptography Basics

https://tryhackme.com/r/room/cryptographybasics

---

[Return to RSA Breaker](./README.md)

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
