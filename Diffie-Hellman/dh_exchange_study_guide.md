# Diffie–Hellman Key Exchange — Study Guide

**Author:** GhostParticle404 | **Tool version:** 1.1

## 1. Learning objectives

Distinguish public parameters, private exponents, public keys and shared secrets; calculate each independently; verify a complete exchange; recognize the limitations of toy parameters.

## 2. Mathematical notation

| Symbol | Meaning | Pronunciation |
|---|---|---|
| p | Public prime modulus | pee |
| g | Public base | gee |
| a, b | Alice and Bob's private exponents | lowercase a, b |
| A, B | Alice and Bob's public values | capital A, B |
| K | Shared secret | kay |
| mod | Modular remainder | modulo |

Alice and Bob are conventional fictional participants. Lowercase and uppercase letters have distinct meanings in this notation.

## 3. Public keys

Alice calculates $A=g^a\bmod p$; Bob calculates $B=g^b\bmod p$. Each needs only the public parameters and their own exponent. The other person's private exponent is not required.

For p = 29, g = 5, a = 12, b = 17:

- Alice: $5^{12}\bmod 29=7$.
- Bob: $5^{17}\bmod 29=9$.

## 4. Shared secret

Alice uses Bob's public value: $K=B^a\bmod p=9^{12}\bmod29=24$.

Bob uses Alice's public value: $K=A^b\bmod p=7^{17}\bmod29=24$.

Both obtain the same result because exponentiation gives $g^{ab}\bmod p$ in either order. Neither needs the other's private exponent.

## 5. Complete exchange

```mermaid
flowchart TD
    P[Public p and g] --> A[Alice computes A using a]
    P --> B[Bob computes B using b]
    A --> KB[Bob computes K using A and b]
    B --> KA[Alice computes K using B and a]
    KA --> K[Matching shared secret]
    KB --> K
```

## 6. Python implementation

Python's three-argument `pow` computes modular powers exactly without first constructing the entire power. For example:

```python
A = pow(5, 12, 29)
B = pow(5, 17, 29)
assert pow(B, 12, 29) == pow(A, 17, 29) == 24
```

The source separates `public_key`, `shared_key`, and `exchange` from the terminal interface so the operations can be reused independently.

## 7. Selecting the right mode

Use modes 1 or 2 for a public key, modes 3 or 4 for a shared key, and mode 5 only when all four initial parameters are known. See the [README](README.md) for setup and input order.

## 8. Practice

For p = 23, g = 5, a = 6 and b = 15, calculate A using mode 1, B using mode 2, and each shared secret separately. Then verify with mode 5.

<details><summary>Solution</summary>

A = 8, B = 19, both shared secrets = 2.

</details>

## 9. Troubleshooting

A missing SymPy module means the selected Python environment needs the dependency installed. A composite p, out-of-range base or public value, or nonpositive exponent is rejected. See [troubleshooting](../troubleshooting/README.md).

## 10. Security limitations

Small examples are deliberately insecure. Basic validation does not prove a base is a generator or a public value belongs to a safe subgroup. Unauthenticated Diffie–Hellman is vulnerable to man-in-the-middle attacks. Real protocols authenticate peers, use vetted groups and derive keys using appropriate key derivation functions. Do not use this calculator for real secrets.

## 11. Recap

Public key: own private exponent plus public base and modulus. Shared secret: peer public value plus own private exponent and modulus. A complete exchange is optional, not a prerequisite for individual calculations.

## 12. References

- [Python pow](https://docs.python.org/3/library/functions.html#pow)
- [RFC 7919: Negotiated Finite Field Diffie-Hellman](https://www.rfc-editor.org/rfc/rfc7919)
- [Modular exponentiation tool](../number-theory/modular_exponentiation.py)
- [Repository home](../README.md)

© 2026 GhostParticle404
