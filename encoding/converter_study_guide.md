# Study Guide: Encoding and Byte Representation

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [converter.py](converter.py)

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

By the end, you should be able to explain encoding and byte representation, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Encoding changes representation rather than providing secrecy.

---

## 3. Notation and pronunciation

`8 bits = 1 byte; hex base 16; Base64 uses 6-bit groups`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

ASCII A is decimal 65, hex 41, binary 01000001. AB is bytes 41 42; as a big-endian integer it is 65×256+66=16706. Base64 groups bits into six-bit symbols and pads as needed.

---

## 5. Recognizing the problem

Use when a puzzle provides encoded bytes or a recovered plaintext integer needs interpretation.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python encoding/converter.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
hex
4142
```

Expected interpretation: Bytes: b'AB'; Hex: 4142; Base64: QUI=; Integer: 16706

Observed output from the packaged script:

```text
Input format text/hex/base64/binary/integer: Value: Bytes: b'AB'
Hex: 4142
Base64: QUI=
Binary: 01000001 01000010
Integer: 16706
```

---

## 8. Inside the Python implementation

The [source code](converter.py) uses these imports:

```python
import base64,binascii
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Convert between text, hex, Base64, binary and nonnegative integers | GhostParticle404. Educational use."""
import base64,binascii

def main():
    mode=input('Input format text/hex/base64/binary/integer: ').lower(); s=input('Value: ')
    if mode=='text': b=s.encode()
    elif mode=='hex': b=bytes.fromhex(s)
    elif mode=='base64': b=base64.b64decode(s,validate=True)
    elif mode=='binary':
        s=''.join(s.split())
        if len(s)%8 or any(c not in '01' for c in s): raise ValueError('Use full 8-bit bytes')
        b=bytes(int(s[i:i+8],2) for i in range(0,len(s),8))
    elif mode=='integer':
        n=int(s)
        if n<0: raise ValueError('Nonnegative integers only')
        b=n.to_bytes(max(1,(n.bit_length()+7)//8),'big')
    else: raise ValueError('Unknown format')
    print('Bytes:',repr(b)); print('Hex:',b.hex()); print('Base64:',base64.b64encode(b).decode()); print('Binary:',' '.join(f'{x:08b}' for x in b)); print('Integer:',int.from_bytes(b,'big'))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Convert QUI= from Base64 and check hex 4142.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

Strict standard Base64; integer conversion loses leading zero bytes; output is byte repr, not guaranteed readable Unicode.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
