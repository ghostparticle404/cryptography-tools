
# Practice Lab 13: RSA Modulus Analysis

**Author:** GhostParticle404  
**Difficulty:** Beginner to Intermediate  
**Companion Tool:** [RSA Breaker](../RSA/rsa-breaker/rsa_breaker.py)  
**Study Guide:** [RSA Mathematics](../RSA/rsa-breaker/rsa_breaker_study_guide.md)

## Learning Objectives

- Identify which RSA parameters are available.
- Select the appropriate analysis mode.
- Recover missing mathematical information.
- Verify RSA mathematical relationships.
- Recognize when factorization is unnecessary.
- Combine tools to solve cryptographic challenges.

## Setup

From the main repository directory, activate your
virtual environment and run:

```bash
python RSA/rsa-breaker/rsa_breaker.py
```

Do not reveal the tool hints or solutions until
you have attempted each problem independently.

---

## Challenge 1: The Unknown Factors

**Difficulty:** Beginner

A laboratory RSA implementation publishes the
following modulus:

    n = 3233

Determine:

1. The original prime factors.
2. Euler's totient.
3. Carmichael's function.
4. The appropriate RSA Breaker mode.

<details>
<summary>Tool Hint</summary>

Use RSA Breaker, Mode 1.

The modulus is known, but its prime factors are not.

</details>

<details>
<summary>Solution</summary>

    n = 3233
    p = 53
    q = 61
    φ(n) = 3120
    λ(n) = 780

Verification:

    53 × 61 = 3233

</details>

---

## Challenge 2: The Missing Modulus

**Difficulty:** Beginner

A cryptography exercise provides the following
prime factors:

    p = 101
    q = 103

Calculate the missing modulus and its mathematical
parameters.

Would attempting factorization be necessary?

<details>
<summary>Tool Hint</summary>

Use RSA Breaker, Mode 2.

Both prime factors are already known.

</details>

<details>
<summary>Solution</summary>

    n = 10403
    φ(n) = 10200
    λ(n) = 5100

Factorization is unnecessary because the original
prime factors have already been provided.

</details>

---

## Challenge 3: Two Approaches, One Result

**Difficulty:** Beginner

You receive the following information:

    n = 31243
    p = 157
    q = 199

Analyze the values using both RSA Breaker modes.

Compare the mathematical results.

<details>
<summary>Tool Hint</summary>

First use Mode 1 with the modulus.

Then use Mode 2 with the prime factors.

</details>

<details>
<summary>Solution</summary>

Both modes produce:

    n = 31243
    p = 157
    q = 199
    φ(n) = 30888
    λ(n) = 5148

Mode 1 requires factorization.

Mode 2 requires multiplication and prime validation.

</details>

---

## Challenge 4: Invalid Prime Factors

**Difficulty:** Beginner

A colleague claims that the following values are
valid RSA prime factors:

    p = 21
    q = 29

Investigate the claim.

<details>
<summary>Tool Hint</summary>

Use either Prime Checker or RSA Breaker, Mode 2.

</details>

<details>
<summary>Solution</summary>

The number 21 is composite:

    21 = 3 × 7

The supplied values are not two prime factors.

RSA Breaker should reject the input.

</details>

---

## Challenge 5: Repeated Prime Factors

**Difficulty:** Beginner

Analyze:

    p = 53
    q = 53

Explain whether these values satisfy the tool's
two-distinct-prime requirement.

<details>
<summary>Tool Hint</summary>

Use RSA Breaker, Mode 2.

Pay attention to the distinct-prime validation.

</details>

<details>
<summary>Solution</summary>

Both numbers are prime, but they are identical.

The tool rejects repeated prime factors.

The ordinary two-distinct-prime RSA formulas
used by this tool must not be applied to this
case without modification.

</details>

---

## Challenge 6: Larger Known Primes

**Difficulty:** Intermediate

You receive:

    p = 1000003
    q = 1000033

Calculate the modulus, Euler's totient, and
Carmichael's function.

Explain why Mode 2 is the natural choice.

<details>
<summary>Tool Hint</summary>

Use RSA Breaker, Mode 2.

</details>

<details>
<summary>Solution</summary>

    n = 1000036000099
    φ(n) = 1000034000064
    λ(n) = 166672333344

The original prime factors are already known,
so there is no need to recover them through
integer factorization.

</details>

---

## Challenge 7: An Incomplete Factorization

**Difficulty:** Intermediate

A modulus is provided:

    n = 60

Investigate why RSA Breaker does not accept
this number as a supported RSA modulus.

<details>
<summary>Tool Hint</summary>

Try RSA Breaker, Mode 1.

Then use the general Prime Factorization tool.

</details>

<details>
<summary>Solution</summary>

The complete prime factorization is:

    60 = 2² × 3 × 5

The number does not consist of exactly two
distinct prime factors.

RSA Breaker rejects this modulus structure.

The general Prime Factorization tool is more
appropriate for analyzing the number.

</details>

---

## Challenge 8: Reconstructing an RSA Private Exponent

**Difficulty:** Intermediate

A deliberately weak educational RSA implementation
provides:

    n = 3233
    e = 17

Recover a corresponding private exponent using
Euler's totient.

<details>
<summary>Tool Hint</summary>

Use two tools:

1. RSA Breaker, Mode 1.
2. Modular Inverse.

The output of the first tool supplies a required
input for the second tool.

</details>

<details>
<summary>Solution</summary>

RSA Breaker produces:

    p = 53
    q = 61
    φ(n) = 3120

Calculate the modular inverse of 17 modulo 3120.

    d = 2753

Verification:

    (17 × 2753) mod 3120 = 1

</details>

---

## Challenge 9: Recovering a Plaintext Integer

**Difficulty:** Intermediate

You receive the following values from a textbook
RSA CTF challenge:

    n = 31243
    e = 163
    c = 16341

Recover the original plaintext integer.

<details>
<summary>Tool Hint</summary>

Use three tools in sequence:

1. RSA Breaker.
2. Modular Inverse.
3. RSA Decryption.

</details>

<details>
<summary>Solution</summary>

RSA Breaker:

    p = 157
    q = 199
    φ(n) = 30888

Modular Inverse:

    d = 379

RSA Decryption:

    m = 13

Verify the result using RSA Encryption with
the original public key.

</details>

---

## Challenge 10: Choosing an Efficient Approach

**Difficulty:** Intermediate

A mathematical investigation provides two known
prime factors containing approximately 300 decimal
digits each.

You need to calculate their modulus and totient.

Answer the following:

1. Which RSA Breaker mode should you select?
2. Is integer factorization necessary?
3. Does calculating the modulus demonstrate that
   RSA-2048 has been broken?
4. What additional information is required to
   calculate a corresponding private exponent?

<details>
<summary>Solution</summary>

1. Select Mode 2.
2. No. Both factors are already known.
3. No. Multiplication is computationally efficient.
   Recovering unknown large prime factors is the
   difficult operation.
4. The public exponent e is also required.

</details>

---

## Reflection

After completing these challenges, consider:

- How did you determine which tool to use?
- Which information was already available?
- Which mathematical operations were necessary?
- Which operations could be avoided?
- How did you verify the results?
- When did you need more than one tool?

The objective is to develop independent mathematical
and cryptographic problem-solving skills.

---

[Return to Practice with These Tools](./README.md)

[Return to Cryptography Tools](../README.md)

© 2026 GhostParticle404
