# Factorization — Tools

**Author:** GhostParticle404

Run from the repository root with an activated Python virtual environment. See [environment guide](../../troubleshooting/Python_Virtual_Environments.md).

Install dependencies with `python -m pip install sympy cryptography` if needed.

## Fermat Factorization
Bounded Fermat factor search for close factors

`python RSA/factorization/fermat_factorization.py`

Example: 10403 → (101, 103)

## Pollard Rho
Bounded Pollard rho factor search

`python RSA/factorization/pollard_rho.py`

Example: 8051 → factors 83 and 97

## Pollard P Minus 1
Bounded Pollard p minus one stage-one search

`python RSA/factorization/pollard_p_minus_1.py`

Example: 299 → factors 13 and 23

## Shared Prime Detector
Compare two moduli for a nontrivial common divisor

`python RSA/factorization/shared_prime_detector.py`

Example: 143, 187 → 11

## Limitations
Educational tools; use only authorized data. Factor searches are bounded attempts, not proof of security; returned factors may be composite. Classical ciphers and XOR are not secure encryption. Toy Diffie–Hellman does not authenticate peers or validate subgroup order. MD5 and SHA-1 are legacy only; hashes are not password storage. AES-GCM requires secret keys and unique nonces per key; the demo prints keys and is not a key-management system. Encoding is not encryption; integer conversion loses leading zero bytes.
