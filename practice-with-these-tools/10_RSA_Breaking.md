# 10. RSA Breaking

[Practice index](README.md)

For each problem, write down what you know, what you need, and why your chosen operation fits. Try it before opening the hint.

## Challenge 1

Only n=31243 is supplied. Recover p, q, phi and lambda.

<details>
<summary>Tool hint</summary>

- [rsa_breaker.py](../rsa-breaker/rsa_breaker.py): `python rsa-breaker/rsa_breaker.py`

</details>

<details>
<summary>Solution and verification</summary>

157, 199, 30888, 5148. No unique d without e.

</details>

## Challenge 2

Try n=49. Why does the analyzer reject it?

<details>
<summary>Tool hint</summary>

- [rsa_breaker.py](../rsa-breaker/rsa_breaker.py): `python rsa-breaker/rsa_breaker.py`

</details>

<details>
<summary>Solution and verification</summary>

Repeated prime 7; not two distinct primes.

</details>
