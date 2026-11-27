# 11. Mixed CTF Challenges

[Practice index](README.md)

For each problem, write down what you know, what you need, and why your chosen operation fits. Try it before opening the hint.

## Challenge 1

A toy challenge supplies n=3233, e=17, c=2790. Recover the message.

<details>
<summary>Tool hint</summary>

- [rsa_breaker.py](../rsa-breaker/rsa_breaker.py): `python rsa-breaker/rsa_breaker.py`
- [modular_inverse.py](../number-theory/modular_inverse.py): `python number-theory/modular_inverse.py`
- [rsa_decrypt.py](../rsa-operations/rsa_decrypt.py): `python rsa-operations/rsa_decrypt.py`

</details>

<details>
<summary>Solution and verification</summary>

Factor n to obtain phi=3120; invert 17 modulo 3120 to obtain d=2753; decrypt to 65.

</details>

## Challenge 2

Two toy moduli 3233 and 2867 share a prime. Find both factor pairs without general factorization.

<details>
<summary>Tool hint</summary>

- [gcd_calculator.py](../number-theory/gcd_calculator.py): `python number-theory/gcd_calculator.py`

</details>

<details>
<summary>Solution and verification</summary>

GCD=61; divide each modulus by 61 to obtain 53 and 47.

</details>
