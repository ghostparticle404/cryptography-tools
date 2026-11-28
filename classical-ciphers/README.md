# Classical Ciphers

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3  
**Category:** Historical Cryptography and Cryptanalysis

An educational Python tool exploring classical
substitution ciphers, their mathematical foundations,
historical significance, and cryptographic weaknesses.

Classical ciphers provide an accessible introduction
to encryption, decryption, modular arithmetic,
key selection, and cryptanalysis.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Available Tool](#2-available-tool)
3. [Study Guide](#3-study-guide)
4. [Mathematical Foundations](#4-mathematical-foundations)
5. [Requirements](#5-requirements)
6. [Installation](#6-installation)
7. [Running the Tool](#7-running-the-tool)
8. [Caesar Cipher](#8-caesar-cipher)
9. [ROT13](#9-rot13)
10. [Atbash Cipher](#10-atbash-cipher)
11. [Vigenere Cipher](#11-vigenere-cipher)
12. [Comparing Classical Ciphers](#12-comparing-classical-ciphers)
13. [CTF Applications](#13-ctf-applications)
14. [Choosing the Correct Cipher](#14-choosing-the-correct-cipher)
15. [Practice with This Tool](#15-practice-with-this-tool)
16. [Related Tools](#16-related-tools)
17. [Limitations](#17-limitations)
18. [Troubleshooting](#18-troubleshooting)
19. [References](#19-references)
20. [Ethical Use](#20-ethical-use)

---

## 1. Overview

Classical cryptography refers to historical
cryptographic techniques developed before modern
computer-based encryption.

Many classical ciphers transform plaintext by
replacing individual letters according to a
mathematical rule.

These techniques are known as substitution ciphers.

Although classical ciphers are not suitable for
modern information security, studying them helps
learners understand fundamental cryptographic
concepts:

- Plaintext and ciphertext.
- Encryption and decryption.
- Cryptographic keys.
- Substitution.
- Modular arithmetic.
- Reversible transformations.
- Key spaces.
- Frequency analysis.
- Exhaustive key searches.
- Cryptographic weaknesses.

Classical ciphers also appear frequently in
introductory Capture the Flag challenges.

---

## 2. Available Tool

**[Classical Cipher Tool](./classical_cipher.py)**

A single interactive Python program supporting
four classical cipher techniques.

| Cipher | Description | Key Required |
|---|---|---|
| Caesar | Shifts letters by a fixed number of positions. | Numerical shift |
| ROT13 | Shifts letters by exactly 13 positions. | No user-supplied key |
| Atbash | Reverses the alphabet mapping. | No user-supplied key |
| Vigenere | Applies varying shifts using a repeating keyword. | Alphabetic keyword |

The tool operates on ASCII alphabetic characters.

---

## 3. Study Guide

**[Classical Ciphers Study Guide](./classical_cipher_study_guide.md)**

The companion study guide introduces the mathematical
and computational principles behind classical
substitution ciphers.

Recommended topics include:

- Alphabet indexing.
- Modular arithmetic.
- Monoalphabetic substitution.
- Polyalphabetic substitution.
- Encryption and decryption formulas.
- Cryptographic keys.
- Key-space analysis.
- Frequency analysis.
- Historical cryptography.
- Classical cipher weaknesses.

No advanced mathematical background is required.

---

## 4. Mathematical Foundations

### Alphabet Indexing

To perform mathematical operations on letters,
each letter can be represented by an integer.

The standard English alphabet contains 26 letters.

| Letter | Value | Letter | Value |
|---|---:|---|---:|
| A | 0 | N | 13 |
| B | 1 | O | 14 |
| C | 2 | P | 15 |
| D | 3 | Q | 16 |
| E | 4 | R | 17 |
| F | 5 | S | 18 |
| G | 6 | T | 19 |
| H | 7 | U | 20 |
| I | 8 | V | 21 |
| J | 9 | W | 22 |
| K | 10 | X | 23 |
| L | 11 | Y | 24 |
| M | 12 | Z | 25 |

This representation allows letters to be manipulated
using ordinary integer arithmetic.

### Modular Arithmetic

Because the alphabet contains 26 letters,
classical alphabetic ciphers frequently use
modulo 26.

For example:

$$28\bmod26=2$$

The value wraps around to 2, corresponding
to the letter C.

### Alphabet Wraparound

Consider shifting X forward by five positions.

X corresponds to 23.

$$C=(23+5)\bmod26$$

$$C=2$$

The resulting letter is C.

### Mathematical Notation

| Symbol | Meaning | Read Aloud |
|---|---|---|
| P | Plaintext letter value | P |
| C | Ciphertext letter value | C |
| K | Key or shift value | K |
| i | Character position | I |
| mod | Modulo operation | Modulo |
| ≡ | Modular congruence | Is congruent to |

### Python Implementation

Python's modulo operator is `%`.

```python
letter_value = 23
shift = 5

result = (letter_value + shift) % 26

print(result)
```

Expected output:

```text
2
```

---

## 5. Requirements

- Python 3.
- A terminal or command prompt.
- A local copy of the repository.

The repository uses a shared Python virtual
environment and centralized dependency configuration.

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

For additional assistance, see:

[Python Virtual Environments: A Beginner's Guide](../troubleshooting/Python_Virtual_Environments.md)

### Step 3: Install Repository Dependencies

```bash
python -m pip install -r requirements.txt
```

This installs the external dependencies required
by the complete cryptography toolkit.

If you have already configured the repository
environment, you do not need to recreate it.

---

## 7. Running the Tool

From the main cryptography-tools directory,
run:

```bash
python classical-ciphers/classical_cipher.py
```

Select the desired cipher and provide the
requested information.

Depending on the selected cipher, the program
may request:

- Cipher type.
- Input text.
- Numerical shift.
- Alphabetic keyword.
- Encryption or decryption selection.

The following sections explain the mathematical
operations and expected results for each cipher.

---

## 8. Caesar Cipher

### Overview

The Caesar cipher is a monoalphabetic substitution
cipher historically associated with Julius Caesar.

Every letter is shifted by the same number
of positions.

### Encryption Formula

$$C=(P+K)\bmod26$$

Read aloud:

"C equals P plus K, modulo twenty-six."

### Decryption Formula

$$P=(C-K)\bmod26$$

Read aloud:

"P equals C minus K, modulo twenty-six."

### Worked Example

Plaintext:

```text
HELLO
```

Key:

```text
3
```

| Plaintext | Numerical Value | Shifted Value | Ciphertext |
|---|---:|---:|---|
| H | 7 | 10 | K |
| E | 4 | 7 | H |
| L | 11 | 14 | O |
| L | 11 | 14 | O |
| O | 14 | 17 | R |

Expected ciphertext:

```text
KHOOR
```

### Decryption

Apply a shift of negative three, or select
decryption with a key of three.

```text
KHOOR → HELLO
```

### Running the Tool

```bash
python classical-ciphers/classical_cipher.py
```

Select the Caesar cipher and supply the text,
shift, and requested operation.

The original documented example uses:

```text
Cipher: caesar
Text: ABC
Shift: 3
Decrypt: n
```

Expected result:

```text
DEF
```

### Independent Python Verification

```python
plaintext = "HELLO"
shift = 3

ciphertext = "".join(
    chr((ord(char) - ord("A") + shift) % 26 + ord("A"))
    for char in plaintext
)

print(ciphertext)
```

Expected output:

```text
KHOOR
```

This independent example assumes uppercase
ASCII letters.

### Security Weakness

The Caesar cipher has only 26 possible shifts,
including the identity shift of zero.

Only 25 shifts produce nontrivial transformations.

An exhaustive search can evaluate every possible
shift with minimal computational effort.

---

## 9. ROT13

### Overview

ROT13 is a special case of the Caesar cipher
using a fixed shift of 13.

### Mathematical Formula

$$C=(P+13)\bmod26$$

Because the alphabet contains 26 letters,
applying ROT13 twice returns the original text.

$$(P+13+13)\bmod26=P$$

### Alphabet Mapping

```text
Original: ABCDEFGHIJKLMNOPQRSTUVWXYZ
ROT13:    NOPQRSTUVWXYZABCDEFGHIJKLM
```

### Worked Example

Plaintext:

```text
HELLO
```

ROT13 result:

```text
URYYB
```

Apply ROT13 again:

```text
URYYB → HELLO
```

### Independent Python Verification

```python
import codecs

text = "HELLO"

encoded = codecs.encode(text, "rot_13")
decoded = codecs.encode(encoded, "rot_13")

print(encoded)
print(decoded)
```

Expected output:

```text
URYYB
HELLO
```

### CTF Applications

ROT13 frequently appears in:

- Hidden messages.
- Beginner cryptography challenges.
- Obfuscated text.
- Encoded hints.
- Flag transformations.

ROT13 provides no meaningful confidentiality
because the transformation is publicly known
and requires no secret key.

---

## 10. Atbash Cipher

### Overview

Atbash is an ancient substitution cipher
originally associated with the Hebrew alphabet.

Its modern English adaptation reverses the
alphabet mapping.

The first letter becomes the last letter,
the second becomes the second-to-last letter,
and so on.

### Alphabet Mapping

```text
Original: ABCDEFGHIJKLMNOPQRSTUVWXYZ
Atbash:   ZYXWVUTSRQPONMLKJIHGFEDCBA
```

### Mathematical Formula

Using alphabet values from 0 through 25:

$$C=25-P$$

The same operation reverses the transformation.

$$P=25-C$$

### Worked Example

Plaintext:

```text
HELLO
```

| Plaintext | Value | Reversed Value | Ciphertext |
|---|---:|---:|---|
| H | 7 | 18 | S |
| E | 4 | 21 | V |
| L | 11 | 14 | O |
| L | 11 | 14 | O |
| O | 14 | 11 | L |

Expected ciphertext:

```text
SVOOL
```

Applying Atbash again produces:

```text
HELLO
```

### Independent Python Verification

```python
plaintext = "HELLO"

ciphertext = "".join(
    chr(ord("Z") - (ord(char) - ord("A")))
    for char in plaintext
)

print(ciphertext)
```

Expected output:

```text
SVOOL
```

This example assumes uppercase ASCII letters.

### Security Weakness

Atbash uses a fixed substitution mapping.

There is no secret key, and the transformation
can be reversed immediately by anyone familiar
with the algorithm.

---

## 11. Vigenere Cipher

### Overview

The Vigenere cipher is a polyalphabetic
substitution cipher.

Unlike the Caesar cipher, which applies a
single fixed shift, Vigenere applies different
shifts according to a repeating keyword.

### Encryption Formula

$$C_i=(P_i+K_i)\bmod26$$

### Decryption Formula

$$P_i=(C_i-K_i)\bmod26$$

The subscript i represents the position
of a character in the message.

### Worked Example

Plaintext:

```text
ATTACKATDAWN
```

Keyword:

```text
LEMON
```

Repeat the keyword until it aligns with
the plaintext.

```text
Plaintext:  ATTACKATDAWN
Key:        LEMONLEMONLE
Ciphertext: LXFOPVEFRNHR
```

### Mathematical Breakdown

| Position | Plaintext | P | Key | K | Ciphertext |
|---:|---|---:|---|---:|---|
| 1 | A | 0 | L | 11 | L |
| 2 | T | 19 | E | 4 | X |
| 3 | T | 19 | M | 12 | F |
| 4 | A | 0 | O | 14 | O |
| 5 | C | 2 | N | 13 | P |
| 6 | K | 10 | L | 11 | V |
| 7 | A | 0 | E | 4 | E |
| 8 | T | 19 | M | 12 | F |
| 9 | D | 3 | O | 14 | R |
| 10 | A | 0 | N | 13 | N |
| 11 | W | 22 | L | 11 | H |
| 12 | N | 13 | E | 4 | R |

Expected ciphertext:

```text
LXFOPVEFRNHR
```

### Independent Python Verification

```python
plaintext = "ATTACKATDAWN"
key = "LEMON"

ciphertext = ""

for i, char in enumerate(plaintext):
    p = ord(char) - ord("A")
    k = ord(key[i % len(key)]) - ord("A")

    c = (p + k) % 26

    ciphertext += chr(c + ord("A"))

print(ciphertext)
```

Expected output:

```text
LXFOPVEFRNHR
```

This independent example assumes uppercase
ASCII letters and a nonempty alphabetic key.

### Decryption

Using the same keyword, subtract the
corresponding key value instead of adding it.

```text
Ciphertext: LXFOPVEFRNHR
Key:        LEMONLEMONLE
Plaintext:  ATTACKATDAWN
```

### Handling Spaces and Special Characters

The implementation preserves uppercase and lowercase
letters, spaces, punctuation, numbers, and non-ASCII
characters.

Only ASCII alphabetic characters are transformed.

The Vigenere keyword advances only when an ASCII
letter is processed. Spaces, punctuation, numbers,
and non-ASCII characters do not advance the key.

### Security Weakness

Vigenere is more complex than a fixed-shift
substitution cipher, but repeating keywords
introduce exploitable statistical patterns.

Historical cryptanalysis techniques include:

- Kasiski examination.
- Index of coincidence.
- Key-length estimation.
- Frequency analysis.

The current tool performs Vigenere encryption
and decryption with a supplied keyword.

It is not an automatic unknown-key Vigenere
cryptanalysis tool.

---

## 12. Comparing Classical Ciphers

| Property | Caesar | ROT13 | Atbash | Vigenere |
|---|---|---|---|---|
| Cipher family | Substitution | Substitution | Substitution | Substitution |
| Alphabet mapping | Fixed shift | Fixed shift | Reversed | Varying shifts |
| User-supplied key | Yes | No | No | Yes |
| Key type | Integer | Fixed 13 | None | Keyword |
| Monoalphabetic | Yes | Yes | Yes | Generally no |
| Polyalphabetic | No | No | No | Generally yes |
| Self-inverse | Only for shifts 0 and 13 | Yes | Yes | Not generally |
| Modern confidentiality | No | No | No | No |

### Comparing the Same Plaintext

Using the plaintext HELLO:

| Cipher | Key | Result |
|---|---|---|
| Caesar | 3 | KHOOR |
| ROT13 | Fixed | URYYB |
| Atbash | Fixed | SVOOL |
| Vigenere | LEMON | SIXZB |

These examples demonstrate how different
mathematical transformations produce
different ciphertexts.

### Monoalphabetic Versus Polyalphabetic

A monoalphabetic cipher uses a consistent
substitution mapping throughout the message.

A polyalphabetic cipher uses multiple
substitution mappings.

Vigenere generally uses different mappings
according to the repeating keyword.

A one-letter Vigenere key reduces the
operation to a Caesar-style fixed shift.

---

## 13. CTF Applications

Classical ciphers frequently appear in
introductory cryptography challenges.

| Challenge Characteristic | Possible Approach |
|---|---|
| A numerical shift is provided | Caesar cipher |
| Text appears shifted by 13 letters | ROT13 |
| Alphabet reversal is mentioned | Atbash |
| An alphabetic keyword is provided | Vigenere |
| Repeated letters preserve their pattern | Investigate monoalphabetic substitution |
| The same letter transforms differently | Investigate polyalphabetic substitution |
| Ciphertext contains unusual byte representations | Investigate encoding before cipher analysis |

These characteristics are clues, not
definitive proof of the cipher used.

### Recognizing Classical Cipher Challenges

Look for references to:

- Julius Caesar.
- Roman history.
- Shifts or rotations.
- Reversed alphabets.
- Mirrors.
- Repeating keywords.
- Historical cryptography.
- Alphabet positions.
- Modular arithmetic.
- Frequency analysis.

### Combining Tools

Some CTF challenges apply several
transformations to the same message.

For example, a classical cipher may be
followed by Base64 encoding.

In that situation, first reverse the
outer encoding and then investigate
the underlying cipher.

Use the repository's Encoding Converter
when appropriate.

---

## 14. Choosing the Correct Cipher

```mermaid
flowchart TD
    A["Analyze the challenge"] --> B{"Is a numerical shift provided?"}
    B -->|Yes| C["Consider Caesar"]
    B -->|No| D{"Is an alphabetic keyword provided?"}
    D -->|Yes| E["Consider Vigenere"]
    D -->|No| F{"Are there clues about a fixed mapping?"}
    F -->|Shift of 13| G["Consider ROT13"]
    F -->|Reversed alphabet| H["Consider Atbash"]
    F -->|Unclear| I["Investigate other cipher or encoding methods"]
    C --> J["Verify the result"]
    E --> J
    G --> J
    H --> J
```

### Verification

When a possible plaintext is recovered,
apply the corresponding encryption
operation again.

The resulting ciphertext should reproduce
the original input.

This verifies the mathematical relationship,
although it does not necessarily prove
that the candidate plaintext is the
intended message.

---

## 15. Practice with This Tool

Apply the concepts through the repository's
guided exercises and CTF-style challenges.

### Recommended Practice Modules

- [Module 04: Modular Arithmetic](../practice-with-these-tools/04_Modular_Arithmetic.md)
- [Module 11: Mixed CTF Challenges](../practice-with-these-tools/11_Mixed_CTF_Challenges.md)
- [Module 12: Advanced CTF Challenges](../practice-with-these-tools/12_Advanced_CTF_Challenges.md)

[Explore All Practice Modules](../practice-with-these-tools/README.md)

When investigating a challenge, consider:

1. What information has been provided?
2. Is the transformation reversible?
3. Is a key available?
4. Is the key numerical or alphabetic?
5. Does the same substitution apply throughout?
6. Could the message contain multiple transformations?
7. How can the result be verified?

---

## 16. Related Tools

| Tool | Purpose |
|---|---|
| [Modulo Calculator](../number-theory/modulo_calculator.py) | Understand alphabet wraparound and modular arithmetic. |
| [Encoding Converter](../encoding/converter.py) | Convert between text and different data representations. |
| [XOR Bytes](../XOR/xor_bytes.py) | Explore reversible bitwise transformations. |
| [Single-Byte XOR](../XOR/single_byte_xor.py) | Explore exhaustive key searches and plaintext scoring. |
| [AES-GCM](../symmetric-cryptography/aes_gcm.py) | Compare historical ciphers with modern authenticated encryption. |

### Recommended Learning Sequence

```mermaid
flowchart TD
    A["Alphabet indexing"] --> B["Modular arithmetic"]
    B --> C["Caesar cipher"]
    C --> D["ROT13"]
    C --> E["Atbash"]
    D --> F["Vigenere cipher"]
    E --> F
    F --> G["Classical cryptanalysis"]
    G --> H["CTF challenges"]
    H --> I["Modern cryptography"]
```

---

## 17. Limitations

### Educational Implementation

The tool demonstrates historical substitution
ciphers for educational purposes.

It is not production-grade cryptographic
software.

### Limited Alphabet

The implementation operates on ASCII
alphabetic characters.

Do not assume that accented letters,
Unicode alphabets, or non-Latin writing
systems are transformed in the same way.

### Caesar Cipher

The small key space makes exhaustive
searches computationally inexpensive.

### ROT13 and Atbash

Both transformations use publicly known
fixed mappings.

Neither requires a secret key.

### Vigenere Cipher

Repeating keywords introduce statistical
patterns that can support cryptanalysis.

The tool requires a supplied keyword
and does not automatically recover
unknown Vigenere keys.

### Automated Cryptanalysis

The program demonstrates cipher operations.

It is not a general-purpose classical
cipher identification or cracking system.

### Authentication and Integrity

The classical ciphers demonstrated here
do not provide cryptographic authentication
or integrity protection.

### Modern Security

None of these classical ciphers should
be used to protect sensitive information.

Modern cryptographic applications require
established algorithms, appropriate key
management, and secure implementations.

---

## 18. Troubleshooting

### Incorrect Caesar Shift

Confirm whether the selected operation
is encryption or decryption.

Encryption adds the shift.

Decryption subtracts the shift.

### Incorrect Vigenere Keyword

Check that the keyword is correct and
contains the expected alphabetic characters.

A different keyword produces a different
transformation.

### Unexpected Characters

The implementation is designed around
ASCII alphabetic characters.

Check the input representation if the
message contains accented letters,
special characters, or other alphabets.

### Unreadable Output

Possible explanations include:

- Incorrect cipher selection.
- Incorrect shift.
- Incorrect keyword.
- Incorrect encryption or decryption selection.
- Additional encoding layers.
- A different cryptographic algorithm.

### Externally Managed Environment

If package installation produces:

```text
error: externally-managed-environment
```

Create and activate a
[Python virtual environment](../troubleshooting/Python_Virtual_Environments.md)
before installing dependencies.

### Python File Not Found

Confirm that you are working from the
main cryptography-tools directory.

On macOS and Linux:

```bash
pwd
ls classical-ciphers
```

Confirm that classical_cipher.py appears
in the directory.

---

## 19. References

- [Python Built-in Functions](https://docs.python.org/3/library/functions.html)
- [Python String Methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python Standard Encodings and Codecs](https://docs.python.org/3/library/codecs.html)
- [CryptoHack](https://cryptohack.org/)
- [Cryptopals Cryptography Challenges](https://cryptopals.com/)

### Recommended Reading

Singh, Simon. The Code Book: The Science of
Secrecy from Ancient Egypt to Quantum Cryptography.

An accessible introduction to the history of
cryptography and cryptanalysis.

---

## 20. Ethical Use

This tool is intended for:

- Cybersecurity education.
- Mathematical experimentation.
- Historical cryptography.
- Authorized security research.
- Capture the Flag challenges.
- Understanding cryptographic weaknesses.

Only analyze information that you own or
have explicit permission to investigate.

Classical ciphers must not be used to
protect real-world sensitive information.

---

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
