# Rsa Operations

Author: GhostParticle404

Educational command-line tools for authorized CTFs and mathematical practice. Python 3.9+ with a compatible SymPy release. From the repository root, create and activate a virtual environment (`python3 -m venv .venv`, then `source .venv/bin/activate` on macOS/Linux; on Windows use `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1`). Install with `python -m pip install -r rsa-operations/requirements.txt`. See the [virtual environment guide](../troubleshooting/Python_Virtual_Environments.md).

| Tool | Purpose | Inputs in order | Example inputs | Expected output |
|---|---|---|---|---|
| [rsa_key_generator.py](rsa_key_generator.py) | Construct textbook RSA parameters from supplied primes | p, q, e | 53, 61, 17 | d: 2753 |
| [rsa_encrypt.py](rsa_encrypt.py) | Encrypt an integer with textbook RSA | m, e, n | 65, 17, 3233 | Ciphertext: 2790 |
| [rsa_decrypt.py](rsa_decrypt.py) | Decrypt an integer with textbook RSA | c, d, n | 2790, 2753, 3233 | Plaintext integer: 65 |

Run a tool from the repository root with `python rsa-operations/SCRIPT.py`, replacing SCRIPT with its name. Enter each requested integer separately.

## Limitations

Factorization uses a search limit, not a timeout; incomplete results are possible. Large primality tests may be probabilistic. RSA operations are textbook integer operations, not secure encryption, padding, or production key generation. The key generator reconstructs parameters from supplied primes, not random secure keys.

[Practice labs](../practice/README.md)
