# RSA Operations

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3.9+ with compatible dependencies

Educational tools for constructing textbook RSA parameters from known primes and performing integer encryption and decryption.

## Tool and study guide index

| Tool | Study guide | Purpose |
|---|---|---|
| [RSA Key Generator](rsa_key_generator.py) | [Study guide](study-guides/rsa_key_generator_study_guide.md) | Construct parameters from supplied primes |
| [RSA Encryption](rsa_encrypt.py) | [Study guide](study-guides/rsa_encrypt_study_guide.md) | Encrypt a plaintext integer |
| [RSA Decryption](rsa_decrypt.py) | [Study guide](study-guides/rsa_decrypt_study_guide.md) | Decrypt a ciphertext integer |

## Installation and setup

Download or clone the repository, then open a terminal in the repository root (`cryptography-tools`). If downloading a ZIP, extract it first.

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Create a virtual environment if you do not already have one.

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the toolkit dependencies:

```bash
python -m pip install -r requirements.txt
```

See the [virtual environment guide](../../troubleshooting/Python_Virtual_Environments.md) for setup and troubleshooting. Run all commands below from the repository root.

For this collection alone, install `python -m pip install -r RSA/rsa-operations/requirements.txt` instead of the full toolkit dependencies.

## Worked example: a complete RSA round trip

### 1. Key generation

```bash
python RSA/rsa-operations/rsa_key_generator.py
```

Enter p = 53, q = 61, e = 17 separately. The mathematical results are n = 3233, φ(n) = 3120 and d = 2753. The public exponent must be coprime to the totient in this textbook formulation.

$$n=pq$$

$$d=e^{-1}\bmod\varphi(n)$$

### 2. Encryption

```bash
python RSA/rsa-operations/rsa_encrypt.py
```

Enter m = 65, e = 17, n = 3233 separately. Expected ciphertext: 2790.

$$c=m^e\bmod n$$

### 3. Decryption

```bash
python RSA/rsa-operations/rsa_decrypt.py
```

Enter c = 2790, d = 2753, n = 3233 separately. Expected plaintext integer: 65.

$$m=c^d\bmod n$$

### Verification

```python
assert (17 * 2753) % 3120 == 1
assert pow(65, 17, 3233) == 2790
assert pow(2790, 2753, 3233) == 65
```

## Choosing a tool

| Available information | Recommended tool |
|---|---|
| p, q, e | RSA Key Generator |
| m, e, n | RSA Encryption |
| c, d, n | RSA Decryption |
| n or p and q, without e | [RSA Breaker](../rsa-breaker/README.md) |
| e and totient | [Modular Inverse](../../number-theory/modular_inverse.py) |

## Practice and supporting mathematics

- [RSA study guide](../rsa-breaker/rsa_breaker_study_guide.md)
- [RSA Key Generation practice](../../practice-with-these-tools/08_RSA_Key_Generation.md)
- [RSA Encryption and Decryption practice](../../practice-with-these-tools/09_RSA_Encryption_and_Decryption.md)
- [RSA Modulus Analysis](../../practice-with-these-tools/13_RSA_Modulus_Analysis.md)

## Troubleshooting

If a script cannot be found, confirm you are in the repository root and use the full `RSA/rsa-operations/` path. If SymPy cannot be imported, activate the environment and install the requirements. Enter integers individually; textbook message and ciphertext representatives must be in the range 0 through n − 1.

## Limitations

The key generator reconstructs parameters from supplied primes rather than generating secure random keys. Large primality checks may be probabilistic. These are textbook integer operations without secure padding, not production key generation or encryption. Never use them to protect real data. Use only authorized educational material.

## References

- [RFC 8017: PKCS #1](https://www.rfc-editor.org/rfc/rfc8017)
- [Python built-in functions](https://docs.python.org/3/library/functions.html)

---

[Return to RSA Cryptography](../README.md) · [Return to Cryptography Tools](../../README.md)

© 2026 GhostParticle404
