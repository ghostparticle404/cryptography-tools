# Number Theory — Tools

**Author:** GhostParticle404

Run from the repository root with an activated Python virtual environment. See [environment guide](../troubleshooting/Python_Virtual_Environments.md).

Install dependencies with `python -m pip install sympy cryptography` if needed.

## Extended Euclidean
Find gcd and Bezout coefficients

`python number-theory/extended_euclidean.py`

Example: 240, 46 → gcd 2

## Chinese Remainder
Solve congruences with pairwise coprime moduli

`python number-theory/chinese_remainder.py`

Example: 2 3 2 / 3 5 7 → (23, 105)

## Integer Root
Find floor integer root and exactness

`python number-theory/integer_root.py`

Example: 27, 3 → (3, True)

## Limitations
Educational tools; use only authorized data. Factor searches are bounded attempts, not proof of security; returned factors may be composite. Classical ciphers and XOR are not secure encryption. Toy Diffie–Hellman does not authenticate peers or validate subgroup order. MD5 and SHA-1 are legacy only; hashes are not password storage. AES-GCM requires secret keys and unique nonces per key; the demo prints keys and is not a key-management system. Encoding is not encryption; integer conversion loses leading zero bytes.
