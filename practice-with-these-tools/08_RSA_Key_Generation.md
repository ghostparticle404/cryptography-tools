# 08. RSA Key Generation

[Practice index](README.md)

For each problem, write down what you know, what you need, and why your chosen operation fits. Try it before opening the hint.

## Challenge 1

Given p=53, q=61, e=17, reconstruct n, phi, lambda and d.

<details>
<summary>Tool hint</summary>

- [rsa_key_generator.py](../rsa-operations/rsa_key_generator.py): `python rsa-operations/rsa_key_generator.py`

</details>

<details>
<summary>Solution and verification</summary>

3233, 3120, 780, 2753.

</details>

## Challenge 2

Try p=11, q=13, e=6. Explain the rejection.

<details>
<summary>Tool hint</summary>

- [rsa_key_generator.py](../rsa-operations/rsa_key_generator.py): `python rsa-operations/rsa_key_generator.py`

</details>

<details>
<summary>Solution and verification</summary>

gcd(6,120)=6; no inverse.

</details>
