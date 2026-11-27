# Study Guide: Classical Substitution Ciphers

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Companion tool:** [classical_cipher.py](classical_cipher.py)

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

By the end, you should be able to explain classical substitution ciphers, read the notation, predict the result of the worked example, and decide when to use the tool.

---

## 2. Core concept

Classical ciphers replace letters using arithmetic on a 26-letter alphabet.

---

## 3. Notation and pronunciation

`Caesar: y=(x+k) mod 26; Atbash: y=25−x; Vigenère: y_i=(x_i+k_i) mod 26`

Read the expression from left to right; a superscript indicates a power, and “mod” means modulo. Symbols are local to the problem.

---

## 4. Mathematical reasoning

Map A to 0 through Z to 25. Caesar adds a fixed shift, ROT13 uses 13, Atbash reverses the alphabet, and Vigenère cycles letter-derived shifts. Decryption subtracts shifts.

---

## 5. Recognizing the problem

Use when a puzzle suggests a named classical cipher and supplies its key where required.

Before running the tool, identify the supplied values, the unknown quantity and the relationship connecting them.

---

## 6. Setup and execution

From the repository root, activate your virtual environment and install the shared dependencies with `python -m pip install -r requirements.txt`. See the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python classical-ciphers/classical_cipher.py
```

---

## 7. Worked example

Enter the following values in prompt order (a blank line means press Enter):

```text
caesar
ABC
3
n
```

Expected interpretation: DEF

Observed output from the packaged script:

```text
caesar/rot13/atbash/vigenere: Text: Key (shift or letters): Decrypt? y/n: DEF
```

---

## 8. Inside the Python implementation

The [source code](classical_cipher.py) uses these imports:

```python
# Python built-ins only
```

Read the implementation below alongside the mathematical reasoning. Input is collected in the terminal; the computation and printed result are visible in the code.

```python
"""Caesar, ROT13, Atbash and Vigenere on ASCII letters | GhostParticle404. Educational use."""
def transform(text,mode,key='',decrypt=False):
    if mode not in ('caesar','rot13','atbash','vigenere'): raise ValueError('Unknown cipher')
    if mode=='vigenere' and (not key or not key.isascii() or not key.isalpha()): raise ValueError('ASCII letters required for key')
    out=[]; j=0
    for c in text:
        if not c.isascii() or not c.isalpha(): out.append(c); continue
        base=65 if c.isupper() else 97; x=ord(c)-base
        if mode=='atbash': y=25-x
        else:
            shift=13 if mode=='rot13' else int(key) if mode=='caesar' else ord(key[j%len(key)].lower())-97
            y=(x+(-shift if decrypt else shift))%26
        out.append(chr(base+y)); j+=1
    return ''.join(out)

def main():
    mode=input('caesar/rot13/atbash/vigenere: ').lower(); text=input('Text: ')
    key=input('Key (shift or letters): ') if mode in ('caesar','vigenere') else ''
    print(transform(text,mode,key,input('Decrypt? y/n: ').lower()=='y'))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
```

---

## 9. Verification and common mistakes

Decrypt DEF with Caesar shift 3 to recover ABC.

Do not confuse a successful computation with proof that the supplied parameters are secure. Check the output against the stated mathematical relationship.

---

## 10. Limitations

ASCII letters only; preserves other characters; Vigenère advances key only on ASCII letters; no automatic key recovery.

Use only educational or authorized data. These scripts are not a production cryptographic system.

---

## 11. Continue learning

[Practice with these tools](../practice-with-these-tools/README.md) · [RSA mathematical foundations](../RSA/rsa-breaker/rsa_breaker_study_guide.md) · [Study guide index](../README.md#3-mathematical-study-guides)

© 2026 GhostParticle404
