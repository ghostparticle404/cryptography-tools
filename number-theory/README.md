# Number Theory

Author: GhostParticle404

Educational command-line tools for authorized CTFs and mathematical practice. Python 3.9+ with a compatible SymPy release. From the repository root, create and activate a virtual environment (`python3 -m venv .venv`, then `source .venv/bin/activate` on macOS/Linux; on Windows use `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1`). Install with `python -m pip install -r number-theory/requirements.txt`. See the [virtual environment guide](../troubleshooting/Python_Virtual_Environments.md).

| Tool | Purpose | Inputs in order | Example inputs | Expected output |
|---|---|---|---|---|
| [prime_checker.py](prime_checker.py) | Test primality | n | 157 | Prime: True |
| [prime_factorization.py](prime_factorization.py) | Find prime factors | n | 60 | {2: 2, 3: 1, 5: 1} |
| [gcd_calculator.py](gcd_calculator.py) | Find common divisors and test coprimality | a, b | 21, 35 | GCD: 7 |
| [lcm_calculator.py](lcm_calculator.py) | Find least common multiple | a, b | 156, 198 | LCM: 5148 |
| [modulo_calculator.py](modulo_calculator.py) | Find remainder | a, n | 47, 6 | Remainder: 5 |
| [totient_calculator.py](totient_calculator.py) | Compute Euler totient | n | 143 | Totient: 120 |
| [carmichael_calculator.py](carmichael_calculator.py) | Compute Carmichael function | n | 143 | Carmichael: 60 |
| [modular_inverse.py](modular_inverse.py) | Find modular multiplicative inverse | a, n | 7, 120 | Inverse: 103 |
| [modular_exponentiation.py](modular_exponentiation.py) | Compute modular power | base, exponent, modulus | 13, 163, 31243 | Result: 16341 |

Run a tool from the repository root with `python number-theory/SCRIPT.py`, replacing SCRIPT with its name. Enter each requested integer separately.

## Limitations

Factorization uses a search limit, not a timeout; incomplete results are possible. Large primality tests may be probabilistic. RSA operations are textbook integer operations, not secure encryption, padding, or production key generation. The key generator reconstructs parameters from supplied primes, not random secure keys.

[Practice labs](../practice/README.md)
