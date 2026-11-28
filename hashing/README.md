# Cryptographic Hashing and Integrity Verification

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3  
**Category:** Cryptographic Hash Functions and Digital Integrity

An educational Python tool exploring cryptographic
hash functions, digest generation, file integrity,
and the mathematical and computational principles
behind hashing.

Hashing is fundamental to cybersecurity, digital
forensics, incident response, software integrity,
authentication, and Capture the Flag challenges.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Available Tool](#2-available-tool)
3. [Study Guide](#3-study-guide)
4. [Fundamental Concepts](#4-fundamental-concepts)
5. [Hash Algorithms](#5-hash-algorithms)
6. [Cryptographic Properties](#6-cryptographic-properties)
7. [Requirements](#7-requirements)
8. [Installation](#8-installation)
9. [Running the Tool](#9-running-the-tool)
10. [Text Hashing](#10-text-hashing)
11. [File Hashing](#11-file-hashing)
12. [Digest Verification](#12-digest-verification)
13. [The Avalanche Effect](#13-the-avalanche-effect)
14. [Hash Collisions](#14-hash-collisions)
15. [Hashing vs Encryption vs Encoding](#15-hashing-vs-encryption-vs-encoding)
16. [Password Hashing](#16-password-hashing)
17. [CTF Applications](#17-ctf-applications)
18. [Cybersecurity Applications](#18-cybersecurity-applications)
19. [Digital Forensics and Evidence Integrity](#19-digital-forensics-and-evidence-integrity)
20. [Practice with This Tool](#20-practice-with-this-tool)
21. [Related Tools](#21-related-tools)
22. [Limitations](#22-limitations)
23. [Troubleshooting](#23-troubleshooting)
24. [References](#24-references)
25. [Ethical Use](#25-ethical-use)

---

## 1. Overview

A cryptographic hash function transforms input data
into a fixed-length output called a hash digest.

The input may consist of:

- Text.
- Files.
- Binary data.
- Documents.
- Software packages.
- Network data.
- Digital evidence.

A hash function can process inputs of different
lengths while producing an output of a defined
length for the selected algorithm.

Hashing is commonly used to investigate whether
data has changed.

Unlike encryption, cryptographic hashing is not
designed to be reversible.

---

## 2. Available Tool

**[Hash Calculator](./hash_calculator.py)**

An interactive Python tool for generating and
comparing cryptographic hash digests.

| Operation | Purpose |
|---|---|
| Text hashing | Generate a digest from supplied text. |
| File hashing | Generate a digest from file contents. |
| Digest comparison | Compare a calculated digest against an expected value. |

### Typical Inputs

Depending on the selected operation, the program
requests:

- Hash algorithm.
- Input type: text or file.
- Text content or file path.
- Optional expected digest.

The tool supports educational investigations
involving data integrity and cryptographic
hash functions.

---

## 3. Study Guide

**[Cryptographic Hash Functions Study Guide](./hash_calculator_study_guide.md)**

The companion study guide explains the mathematical,
computational, and security principles behind
cryptographic hashing.

Recommended topics include:

- Bits and bytes.
- Hash functions.
- Fixed-length digests.
- Deterministic functions.
- Preimage resistance.
- Second-preimage resistance.
- Collision resistance.
- The avalanche effect.
- Computational complexity.
- The birthday problem.
- File integrity verification.
- Cryptographic security limitations.

No advanced mathematical background is required.

---

## 4. Fundamental Concepts

### Mathematical Representation

A hash function can be represented as:

$$h=H(m)$$

Where:

| Symbol | Meaning | Read Aloud |
|---|---|---|
| H | Hash function | H |
| m | Input message | M |
| h | Resulting hash digest | H |
| H(m) | Hash function applied to m | H of M |
| ≠ | Inequality | Does not equal |
| ≈ | Approximation | Approximately equals |

The equation is read aloud as:

"H equals the hash function H applied to message M."

### Deterministic Behavior

A cryptographic hash function is deterministic.

The same input bytes processed using the same
algorithm always produce the same digest.

$$H(m)=H(m)$$

Changing the input may produce a completely
different digest.

### Fixed-Length Output

SHA-256 produces a digest containing 256 bits.

$$256\div8=32$$

This corresponds to 32 bytes.

Each byte requires two hexadecimal digits.

$$32\times2=64$$

Therefore, a SHA-256 digest is commonly displayed
as a string containing 64 hexadecimal characters.

### Hashing Workflow

```mermaid
flowchart TD
    A["Input data"] --> B["Convert or read input as bytes"]
    B --> C["Cryptographic hash function"]
    C --> D["Fixed-length digest"]
    D --> E["Hexadecimal representation"]
    E --> F["Storage or comparison"]
```

---

## 5. Hash Algorithms

Different hash algorithms produce digests of
different lengths and provide different security
properties.

### Common Hash Algorithm Reference

| Algorithm | Digest Size | Bytes | Hex Characters | Security Status |
|---|---:|---:|---:|---|
| MD5 | 128 bits | 16 | 32 | Cryptographically broken |
| SHA-1 | 160 bits | 20 | 40 | Collision resistance broken |
| SHA-224 | 224 bits | 28 | 56 | Modern SHA-2 family |
| SHA-256 | 256 bits | 32 | 64 | Modern SHA-2 family |
| SHA-384 | 384 bits | 48 | 96 | Modern SHA-2 family |
| SHA-512 | 512 bits | 64 | 128 | Modern SHA-2 family |
| SHA3-256 | 256 bits | 32 | 64 | Modern SHA-3 family |
| SHA3-512 | 512 bits | 64 | 128 | Modern SHA-3 family |

This table is a general cryptographic reference.

Consult the algorithm options accepted by the
current Python script before selecting an algorithm.

### MD5

MD5 produces a 128-bit digest.

It is still encountered in:

- Legacy software.
- Historical forensic records.
- Malware identification databases.
- CTF challenges.
- Older checksum systems.

MD5 must not be relied upon for modern
collision-resistant cryptographic security.

### SHA-1

SHA-1 produces a 160-bit digest.

Practical collision attacks have demonstrated
that SHA-1 is no longer suitable for applications
requiring collision resistance.

### SHA-2

The SHA-2 family includes SHA-224, SHA-256,
SHA-384, and SHA-512.

SHA-256 is a common choice for general-purpose
cryptographic integrity verification.

### SHA-3

SHA-3 uses a different internal construction
from SHA-2.

SHA-3 provides an alternative family of
modern cryptographic hash functions.

### Important Distinction

A longer digest does not automatically mean
that an algorithm is more secure.

Security also depends on the algorithm's
design, known weaknesses, and intended use.

---

## 6. Cryptographic Properties

### Determinism

Identical input bytes produce identical digests.

### Preimage Resistance

Given a digest h, it should be computationally
difficult to find an input m satisfying:

$$H(m)=h$$

This does not mean that predictable inputs
cannot be discovered through guessing.

### Second-Preimage Resistance

Given a particular input m, it should be
computationally difficult to find a different
input producing the same digest.

$$m_1\neq m_2$$

$$H(m_1)=H(m_2)$$

### Collision Resistance

It should be computationally difficult to find
any two distinct inputs producing the same digest.

### Avalanche Effect

A small change in the input should generally
produce substantial changes in the output bits.

### Computational Efficiency

Cryptographic hash functions are generally
designed to calculate digests efficiently.

However, efficiency is not desirable in every
application.

Password hashing deliberately uses computationally
expensive algorithms to make guessing attacks
more difficult.

---

## 7. Requirements

- Python 3.
- A terminal or command prompt.
- A local copy of the repository.
- Read access to any files being hashed.

Python provides cryptographic hashing functionality
through its standard library hashlib module.

The complete Cryptography Tools repository uses
a shared virtual environment and centralized
dependency configuration.

---

## 8. Installation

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

Python standard library modules such as hashlib
do not require separate installation.

---

## 9. Running the Tool

From the main cryptography-tools directory, run:

```bash
python hashing/hash_calculator.py
```

Select the desired hash algorithm and input type.

Provide either the text to be hashed or the
path to a file.

If an expected digest is available, provide
it for comparison.

Otherwise, leave the expected digest blank
when prompted.

---

## 10. Text Hashing

### Worked Example: SHA-256

Use the following documented inputs:

    Algorithm: sha256
    Input type: text
    Text: abc
    Expected digest: leave blank

The expected SHA-256 digest is:

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

### Independent Python Verification

```python
import hashlib

message = "abc"

digest = hashlib.sha256(
    message.encode("utf-8")
).hexdigest()

print(digest)
```

Expected output:

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

### Understanding the Code

| Component | Purpose |
|---|---|
| hashlib | Python's standard hashing module |
| encode("utf-8") | Converts text into bytes |
| sha256() | Applies the SHA-256 hash function |
| hexdigest() | Represents the resulting digest in hexadecimal |

### Comparing Common Algorithms

For the same input text, abc:

| Algorithm | Expected Digest |
|---|---|
| MD5 | 900150983cd24fb0d6963f7d28e17f72 |
| SHA-1 | a9993e364706816aba3e25717850c26c9cd0d89d |
| SHA-256 | ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad |

The input is identical, but the algorithms
produce different digest values and lengths.

### Exact Input Matters

The following inputs are different:

    abc
    ABC
    abc followed by a space
    abc followed by a newline

Even an invisible character can change
the resulting digest.

---

## 11. File Hashing

A file hash is calculated from the bytes
contained within a file.

File hashing is useful for:

- Checking downloaded software.
- Comparing copies of documents.
- Monitoring file changes.
- Verifying backup integrity.
- Preserving digital evidence.
- Identifying known files.

### Create a Test File

On macOS or Linux, run:

```bash
printf 'abc' > hash-test.txt
```

On Windows PowerShell, run:

```powershell
[System.IO.File]::WriteAllBytes(
    "hash-test.txt",
    [System.Text.Encoding]::UTF8.GetBytes("abc")
)
```

These commands create a file containing
exactly three bytes, without a trailing newline.

### Run the Hash Calculator

```bash
python hashing/hash_calculator.py
```

Provide:

    Algorithm: sha256
    Input type: file
    File path: hash-test.txt

The expected digest is identical to the
SHA-256 digest of the text abc.

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

This demonstrates that the hash function
processes bytes rather than filenames.

### Independent Python File Hashing

```python
import hashlib

hasher = hashlib.sha256()

with open("hash-test.txt", "rb") as file:
    while True:
        chunk = file.read(65536)

        if not chunk:
            break

        hasher.update(chunk)

print(hasher.hexdigest())
```

Reading files in chunks allows large files
to be processed without loading their entire
contents into memory at once.

This is an independent implementation example.

### Independent Operating System Verification

On macOS:

```bash
shasum -a 256 hash-test.txt
```

On Linux:

```bash
sha256sum hash-test.txt
```

On Windows PowerShell:

```powershell
Get-FileHash hash-test.txt -Algorithm SHA256
```

These commands provide independent methods
of verifying the calculated digest.

---

## 12. Digest Verification

Digest verification compares a calculated
digest against an expected digest.

### Verification Workflow

```mermaid
flowchart TD
    A["Obtain expected digest from trusted source"]
    B["Obtain file or data"]
    B --> C["Calculate digest using same algorithm"]
    A --> D{"Do the digests match?"}
    C --> D
    D -->|Yes| E["Integrity comparison passed"]
    D -->|No| F["Investigate discrepancy"]
```

### Worked Example

Expected SHA-256 digest:

```text
ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
```

Input text:

    abc

Run the Hash Calculator and provide the
expected digest when prompted.

The calculated digest should match.

### What Does a Match Mean?

A matching cryptographic digest provides
strong evidence that the compared data
contains the same bytes, assuming an
appropriate secure hash function.

### What Does a Mismatch Mean?

Possible explanations include:

- The file has changed.
- The wrong file was selected.
- The download is incomplete.
- Different hash algorithms were used.
- The expected digest was copied incorrectly.
- Text encoding or line endings differ.

A mismatch does not automatically prove
malicious modification.

### Trusted Expected Digests

An expected digest should come from a
trusted and preferably authenticated source.

If an attacker can replace both a file and
its published digest, an ordinary hash
comparison alone cannot establish authenticity.

---

## 13. The Avalanche Effect

The avalanche effect describes how a small
change in an input can produce substantial
changes in a cryptographic output.

### Experiment

Compare these two inputs:

    abc
    abd

Only one character has changed.

Use the Hash Calculator to calculate
the SHA-256 digest of each input.

The resulting digests should differ
substantially.

### Independent Python Experiment

```python
import hashlib

first = hashlib.sha256(b"abc").digest()
second = hashlib.sha256(b"abd").digest()

different_bits = sum(
    bin(a ^ b).count("1")
    for a, b in zip(first, second)
)

total_bits = len(first) * 8

print("Different bits:", different_bits)
print("Total bits:", total_bits)
print("Percentage:", different_bits / total_bits * 100)
```

### Hamming Distance

Hamming distance measures the number of
positions at which two equal-length
sequences differ.

For binary sequences:

```text
Sequence A: 10101010
Sequence B: 11100010
```

Two bit positions differ.

The Hamming distance is therefore 2.

For an idealized cryptographic hash,
changing an input generally changes
approximately half of the output bits
on average.

A single experiment does not establish
that a hash function is secure.

---

## 14. Hash Collisions

A collision occurs when two different
inputs produce the same digest.

$$m_1\neq m_2$$

$$H(m_1)=H(m_2)$$

### Why Are Collisions Possible?

A hash function maps a potentially enormous
input space into a finite output space.

For a 256-bit digest, there are:

$$2^{256}$$

possible output values.

Because the number of possible inputs is
larger than the number of possible outputs,
collisions must exist.

This is an application of the pigeonhole
principle.

### The Birthday Problem

The birthday problem illustrates why
collisions become likely sooner than
many people intuitively expect.

For an ideal hash function with a digest
length of b bits, generic collision searches
require approximately:

$$2^{b/2}$$

operations in order-of-magnitude terms.

### Idealized Security Estimates

| Digest Size | Generic Preimage Work | Generic Collision Work |
|---|---|---|
| 128 bits | 2¹²⁸ | 2⁶⁴ |
| 160 bits | 2¹⁶⁰ | 2⁸⁰ |
| 256 bits | 2²⁵⁶ | 2¹²⁸ |
| 512 bits | 2⁵¹² | 2²⁵⁶ |

These are idealized classical-computing
estimates, not measured attack costs.

Actual algorithms may have weaknesses
that reduce their effective security.

MD5 and SHA-1 are examples of algorithms
whose collision resistance has been broken.

### Important Distinction

Finding a collision is not the same as
recovering the original input from a
particular digest.

Collision attacks and preimage attacks
have different objectives.

---

## 15. Hashing vs Encryption vs Encoding

These operations serve different purposes.

| Property | Hashing | Encryption | Encoding |
|---|---|---|---|
| Primary purpose | Digest generation | Confidentiality | Data representation |
| Designed to be reversible | No | Yes | Generally yes |
| Secret key required | No for ordinary hashing | Yes for decryption | No |
| Provides confidentiality | No | When securely implemented | No |
| Example | SHA-256 | AES-GCM | Base64 |

### Hashing

Produces a digest from input bytes.

### Encryption

Transforms plaintext into ciphertext
using cryptographic key material.

### Encoding

Changes the representation of information.

### Hashing and Authentication

An ordinary unkeyed hash does not
authenticate the sender of a message.

A keyed construction such as HMAC can
provide message authentication when
used correctly with a shared secret key.

Digital signatures can also provide
integrity and authenticity guarantees
when implemented and verified correctly.

The current Hash Calculator is not
an HMAC or digital signature tool.

---

## 16. Password Hashing

Passwords require special treatment.

General-purpose hash functions such as
SHA-256 are designed to calculate
digests efficiently.

This efficiency allows an attacker to
test many password guesses quickly.

### Password Storage Algorithms

| Algorithm | Primary Purpose |
|---|---|
| Argon2id | Password hashing with configurable memory and computational costs |
| scrypt | Memory-hard password derivation |
| bcrypt | Adaptive password hashing |
| PBKDF2 | Iterative password-based key derivation |

### Salts

A salt is a value associated with an
individual password hash.

Unique salts help prevent identical
passwords from producing identical
stored representations and reduce
the usefulness of precomputed tables.

Salts are not normally secret.

### Password Hashing Workflow

```mermaid
flowchart TD
    A["User password"] --> C["Password hashing algorithm"]
    B["Unique random salt"] --> C
    D["Configured computational cost"] --> C
    C --> E["Stored password hash"]
    B --> F["Stored salt"]
```

### Important Security Warning

Do not use the Hash Calculator as a
production password storage system.

Simply hashing a password with MD5,
SHA-1, or SHA-256 is not an appropriate
modern password storage strategy.

Use established password hashing
libraries and current security guidance.

---

## 17. CTF Applications

Cryptographic hashes frequently appear
in Capture the Flag challenges.

| Challenge Characteristic | Relevant Approach |
|---|---|
| A known message and expected digest | Calculate and compare hashes |
| A file and published checksum | File integrity verification |
| Two files with suspected differences | Calculate and compare digests |
| A 32-character hexadecimal string | Investigate possible MD5 representation |
| A 40-character hexadecimal string | Investigate possible SHA-1 representation |
| A 64-character hexadecimal string | Investigate possible SHA-256 representation |
| A candidate plaintext and unknown digest | Test the candidate using an appropriate algorithm |
| A challenge involving small input changes | Investigate the avalanche effect |

### Hash Identification

Digest length can provide useful clues.

However, length alone cannot reliably
identify a hash algorithm.

Different algorithms may produce
digests of the same length.

For example, SHA-256 and SHA3-256
both produce 256-bit digests.

### Hash Verification vs Hash Recovery

The Hash Calculator can generate digests
and compare them against expected values.

It does not automatically recover
unknown passwords or plaintexts.

It is not a general-purpose hash
cracking utility.

### Combining Tools

Some challenges require multiple
transformations.

For example:

1. Decode Base64 data.
2. Interpret the resulting bytes.
3. Calculate the required digest.
4. Compare it with the expected value.

The Encoding Converter can help prepare
the correct representation before hashing.

---

## 18. Cybersecurity Applications

### File Integrity Monitoring

File integrity monitoring systems can
calculate and store baseline file hashes.

Later measurements can be compared
against those baselines.

A changed digest indicates that the
file contents differ from the baseline.

```mermaid
flowchart TD
    A["Original file"] --> B["Calculate baseline hash"]
    B --> C["Store trusted baseline"]
    D["File examined later"] --> E["Calculate current hash"]
    C --> F{"Digests match?"}
    E --> F
    F -->|Yes| G["No content difference detected"]
    F -->|No| H["Investigate file change"]
```

A changed file is not necessarily
a maliciously modified file.

Software updates and legitimate user
activity can also change file contents.

### Malware Identification

Security researchers frequently use
cryptographic digests to identify
known malware samples.

A file hash can function as an
indicator of compromise.

However, a modified malware sample
may produce a different hash.

Hash-based detection alone cannot
identify every malicious file.

### Incident Response

Hashing can support:

- Artifact identification.
- File comparison.
- Evidence preservation.
- Investigation reproducibility.
- Integrity verification.
- Threat intelligence correlation.

### Software Supply Chain Security

Software distributors may publish
cryptographic digests alongside
downloadable files.

Users can calculate the digest of a
download and compare it against the
expected value.

Digital signatures and authenticated
distribution channels provide additional
security assurances.

### Backup and Recovery

Hash comparisons can help verify that
restored files match previously recorded
trusted copies.

### Security Operations

Security analysts may encounter hashes
in:

- Endpoint detection alerts.
- SIEM events.
- Threat intelligence reports.
- Malware analysis reports.
- Incident response documentation.
- File integrity monitoring alerts.

---

## 19. Digital Forensics and Evidence Integrity

Cryptographic hashing is an important
component of digital evidence preservation.

An investigator may calculate a hash
when evidence is acquired and compare
it against subsequent measurements.

### Example Evidence Workflow

```mermaid
flowchart TD
    A["Identify digital evidence"]
    A --> B["Acquire evidence using appropriate procedures"]
    B --> C["Calculate cryptographic digest"]
    C --> D["Document acquisition and digest"]
    D --> E["Preserve original evidence"]
    E --> F["Analyze verified working copy"]
    F --> G["Perform subsequent integrity checks"]
    G --> H["Document findings"]
```

### Evidence Hashing Record Template

Copy the following template into
your investigation notes.

```text
DIGITAL EVIDENCE HASH RECORD

Case or Investigation ID:
Evidence ID:
Examiner:
Date and Time:
Time Zone:

1. Evidence Description

File Name:
File Path or Evidence Reference:
File Size in Bytes:
Source:

2. Acquisition Information

Acquisition Method:
Acquisition Date:
Acquisition Tool:
Tool Version:

3. Cryptographic Hash

Algorithm:
Calculated Digest:
Expected Digest, if available:

4. Verification

Verification Date:
Verification Tool:
Verification Result:
Match / Mismatch:

5. Evidence Handling

Original Storage Location:
Working Copy Reference:
Access Restrictions:
Chain of Custody Reference:

6. Observations

7. Limitations

8. Examiner Notes
```

### Evidence Integrity vs Authenticity

A matching hash can support a claim
that evidence bytes have remained
unchanged since a trusted measurement.

It does not independently establish:

- Who created the evidence.
- Whether its contents are truthful.
- When the original contents were created.
- Whether acquisition procedures were correct.
- Whether chain of custody was maintained.
- Whether the evidence is legally admissible.

### Forensic Limitations

The Hash Calculator is an educational
utility.

It is not a complete forensic acquisition,
evidence management, or chain-of-custody
system.

Professional forensic investigations
require appropriate procedures, validated
tools, documentation, and applicable
legal and organizational requirements.

---

## 20. Practice with This Tool

Apply the concepts through guided
exercises and CTF-style challenges.

### Recommended Practice Modules

- [Module 11: Mixed CTF Challenges](../practice-with-these-tools/11_Mixed_CTF_Challenges.md)
- [Module 12: Advanced CTF Challenges](../practice-with-these-tools/12_Advanced_CTF_Challenges.md)

[Explore All Practice Modules](../practice-with-these-tools/README.md)

When investigating a hashing problem,
consider:

1. What data has been provided?
2. What hash algorithm is required?
3. Is the input text or binary data?
4. Is an expected digest available?
5. Is the expected digest trustworthy?
6. Are the input bytes exactly correct?
7. What does a match establish?
8. What does a mismatch establish?
9. Is additional authentication required?
10. How should the result be documented?

---

## 21. Related Tools

| Tool | Purpose |
|---|---|
| [Encoding Converter](../encoding/converter.py) | Convert between text, hexadecimal, Base64, binary, and integers. |
| [XOR Bytes](../XOR/xor_bytes.py) | Explore bitwise operations and byte transformations. |
| [AES-GCM](../symmetric-cryptography/aes_gcm.py) | Explore authenticated symmetric encryption. |
| [RSA Operations](../RSA/rsa-operations/README.md) | Investigate textbook public-key cryptographic operations. |

### Recommended Learning Sequence

```mermaid
flowchart TD
    A["Bits and bytes"] --> B["Data representation"]
    B --> C["Hash functions"]
    C --> D["Cryptographic properties"]
    D --> E["Text and file hashing"]
    E --> F["Digest verification"]
    F --> G["Integrity monitoring"]
    F --> H["Digital forensics"]
    F --> I["CTF challenges"]
    G --> J["Applied cybersecurity"]
    H --> J
    I --> J
```

---

## 22. Limitations

### Educational Implementation

The Hash Calculator demonstrates
cryptographic digest generation and
comparison.

It is not a complete cybersecurity
or forensic investigation platform.

### Legacy Algorithms

MD5 and SHA-1 are included for
educational and legacy analysis.

They must not be used where modern
collision resistance is required.

### Hash Identification

The program is not a universal
automatic hash identification system.

### Hash Recovery

The program does not reverse
cryptographic hash functions.

It does not automatically recover
unknown passwords or plaintexts.

### Password Storage

General-purpose digest generation
is not an appropriate replacement
for dedicated password hashing.

### Authentication

An ordinary unkeyed hash does not
establish message authenticity.

### Trusted Baselines

Integrity verification depends on
the reliability of the original
digest and associated records.

### Malware Detection

A matching known malware hash may
help identify a sample.

A nonmatching hash does not establish
that a file is safe.

### File Metadata

Hashing ordinary file contents does
not necessarily include filesystem
metadata, permissions, timestamps,
extended attributes, or filenames.

### Digital Evidence

A hash is only one component of
digital evidence preservation.

It does not replace chain-of-custody
documentation or validated forensic
procedures.

---

## 23. Troubleshooting

### Unexpected Digest

Check that:

- The correct algorithm was selected.
- The input text is exactly correct.
- Uppercase and lowercase characters match.
- No additional spaces were included.
- No unexpected newline was included.
- The correct character encoding was used.

### File Not Found

Confirm that the file path is correct.

On macOS or Linux:

```bash
pwd
ls -la
```

Use an absolute file path if the
relative path is unclear.

### Permission Denied

Confirm that you have authorized
read access to the file.

Do not unnecessarily elevate
privileges merely to calculate a hash.

### Digest Length Does Not Match

Different algorithms produce
different digest lengths.

Confirm that the calculated and
expected digests use the same
algorithm.

### Digest Comparison Fails

Check the expected digest for:

- Missing characters.
- Additional spaces.
- Copying errors.
- Incorrect algorithm selection.
- Differences in hexadecimal formatting.

### Unsupported Algorithm

The selected algorithm may not
be accepted by the script or
available in the Python environment.

Python's available hashlib algorithms
can be inspected with:

```python
import hashlib

print(sorted(hashlib.algorithms_available))
```

This displays algorithms available
to Python, not necessarily every
algorithm accepted by the current tool.

### Externally Managed Environment

If package installation produces:

```text
error: externally-managed-environment
```

Create and activate a
[Python virtual environment](../troubleshooting/Python_Virtual_Environments.md)
before installing repository dependencies.

### Python File Not Found

Confirm that you are working from
the main cryptography-tools directory.

On macOS or Linux:

```bash
pwd
ls hashing
```

Confirm that hash_calculator.py
appears in the directory.

---

## 24. References

### Cryptographic Standards

- [NIST FIPS 180-4: Secure Hash Standard](https://csrc.nist.gov/pubs/fips/180-4/upd1/final)
- [NIST FIPS 202: SHA-3 Standard](https://csrc.nist.gov/pubs/fips/202/final)
- [RFC 6151: Updated Security Considerations for MD5](https://www.rfc-editor.org/rfc/rfc6151)
- [RFC 9106: Argon2 Memory-Hard Function](https://www.rfc-editor.org/rfc/rfc9106)

### Python Documentation

- [Python hashlib Module](https://docs.python.org/3/library/hashlib.html)
- [Python hmac Module](https://docs.python.org/3/library/hmac.html)
- [Python Binary Data Services](https://docs.python.org/3/library/binary.html)

### Cybersecurity and Digital Forensics

- [NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response](https://csrc.nist.gov/pubs/sp/800/86/final)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [MITRE ATT&CK](https://attack.mitre.org/)

### Practical Learning

- [CryptoHack](https://cryptohack.org/)
- [Cryptopals Cryptography Challenges](https://cryptopals.com/)
- [CyberChef](https://gchq.github.io/CyberChef/)

---

## 25. Ethical Use

This tool is intended for:

- Cybersecurity education.
- Mathematical experimentation.
- Authorized security research.
- Capture the Flag challenges.
- Digital forensics education.
- File integrity investigations.
- Incident response training.
- Understanding cryptographic security.

Only analyze files and information
that you own or have explicit
permission to investigate.

Do not use this educational utility
as a substitute for validated
professional forensic tools or
production cryptographic systems.

---

[Return to Cryptography Tools](../README.md)

**Author:** GhostParticle404

© 2026 GhostParticle404
