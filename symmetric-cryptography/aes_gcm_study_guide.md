# Study Guide: AES-GCM Authenticated Encryption

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [aes_gcm.py](aes_gcm.py)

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

By the end, you should be able to explain aes-gcm authenticated encryption, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

AES is a symmetric block cipher; GCM combines counter-mode encryption with authentication.

---

## 3. Notation and pronunciation

`C,T = Encrypt(K,N,P); K key, N nonce, P plaintext, T tag`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

AES transforms 128-bit blocks using rounds of substitution, permutation and key mixing. GCM uses encrypted counter blocks as a keystream and authenticates ciphertext with a polynomial hash; a tag check detects tampering before plaintext is returned.

---

## 5. Recognizing the problem

Use to study authenticated encryption with a known key or a self-generated toy message.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python symmetric-cryptography/aes_gcm.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
encrypt

hello
```

Expected interpretation: Random key, nonce and ciphertext plus tag in hex

Illustrative output (random values omitted):

```text
Key hex (keep secret): [random key]
Nonce hex: [random nonce]
Ciphertext + tag hex: [varies]
```

---

## 8. Inside the Python implementation

The [source code](aes_gcm.py) uses these imports:

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""AES-GCM authenticated encryption and decryption | GhostParticle404. Educational use."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def main():
    mode=input('encrypt/decrypt: ').strip().lower()
    if mode=='encrypt':
        raw=input('Key hex (blank generates 256-bit key): ').strip(); key=bytes.fromhex(raw) if raw else AESGCM.generate_key(bit_length=256)
        nonce=os.urandom(12); data=input('Plaintext: ').encode(); ct=AESGCM(key).encrypt(nonce,data,None)
        print('Key hex (keep secret):',key.hex()); print('Nonce hex:',nonce.hex()); print('Ciphertext + tag hex:',ct.hex())
    elif mode=='decrypt':
        key=bytes.fromhex(input('Key hex: ')); nonce=bytes.fromhex(input('Nonce hex: ')); ct=bytes.fromhex(input('Ciphertext + tag hex: '))
        try: print('Plaintext bytes:',repr(AESGCM(key).decrypt(nonce,ct,None)))
        except InvalidTag: print('Authentication failed; no plaintext released')
    else: raise ValueError('Unknown mode')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Decrypt using the generated key, nonce and combined ciphertext/tag; expect b'hello'.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Never reuse a nonce with the same key; script prints secret keys, uses no associated data, and is not a secure storage or key-management application.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
