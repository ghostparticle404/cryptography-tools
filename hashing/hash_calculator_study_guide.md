# Study Guide: Cryptographic Hash Functions

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [hash_calculator.py](hash_calculator.py)

## Table of Contents

1. [Learning objectives](#1-learning-objectives)
2. [Core concept](#2-core-concept)
3. [Notation and pronunciation](#3-notation-and-pronunciation)
4. [Mathematical reasoning](#4-mathematical-reasoning)
5. [Recognizing the problem](#5-recognizing-the-problem)
6. [Setup and execution](#6-setup-and-execution)
7. [Worked example](#7-worked-example)
8. [Inside the Python implementation](#8-inside-the-python-implementation)
9. [Verification and common mistakes](#9-verification-and-common-mistakes)
10. [Limitations](#10-limitations)
11. [Continue learning](#11-continue-learning)

## 1. Learning objectives

By the end, you should be able to explain cryptographic hash functions, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

A hash maps arbitrary-length bytes to a fixed-length digest, without a decryption operation.

---

## 3. Notation and pronunciation

`H(m)=digest; SHA-256 output is 256 bits`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

A cryptographic hash processes message blocks through mixing operations. A small input change should produce a very different digest. SHA-256 yields 32 bytes or 64 hex digits; the script streams files in chunks.

---

## 5. Recognizing the problem

Use to compare a file or text with a trusted expected digest.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python hashing/hash_calculator.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
sha256
text
abc

```

Expected interpretation: Digest: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad

Observed output from the packaged script:

```text
sha256/sha512/sha1/md5: text/file: Text: Digest: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
Expected digest (optional):
```

---

## 8. Inside the Python implementation

The [source code](hash_calculator.py) uses these imports:

```python
import hashlib,hmac
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Generate or compare text and file digests | GhostParticle404. Educational use."""
import hashlib,hmac

def main():
    alg=input('sha256/sha512/sha1/md5: ').lower()
    if alg not in ('sha256','sha512','sha1','md5'): raise ValueError('Unsupported algorithm')
    h=hashlib.new(alg); mode=input('text/file: ').lower()
    if mode=='text': h.update(input('Text: ').encode())
    elif mode=='file':
        try:
            with open(input('File path: '),'rb') as f:
                for chunk in iter(lambda:f.read(65536),b''): h.update(chunk)
        except OSError as exc: print(exc); return
    else: raise ValueError('Unknown mode')
    digest=h.hexdigest(); print('Digest:',digest)
    expected=input('Expected digest (optional): ').strip().lower()
    if expected: print('Match:',hmac.compare_digest(digest,expected))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Hash abc again and compare the full digest.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

MD5 and SHA-1 are legacy and collision-broken; plain hashes are not password storage or proof of origin; text mode hashes UTF-8 without a trailing newline.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
