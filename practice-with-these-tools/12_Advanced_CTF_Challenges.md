# Advanced CTF-style practice

Use synthetic challenge data only. For each problem identify knowns, unknowns, the operation, and a verification method before revealing the hint.

## 1. Two congruences
Find x with remainders 2, 3, 2 modulo 3, 5, 7.

<details>
<summary>Tool hint</summary>

Look for simultaneous congruences.
Use [chinese_remainder](../number-theory/chinese_remainder.py). Run `python number-theory/chinese_remainder.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

23 modulo 105; verify each remainder.

</details>

## 2. Close factors
Factor 10403. You are told the factors differ by 2.

<details>
<summary>Tool hint</summary>

Use the difference of squares.
Use [fermat_factorization](../RSA/factorization/fermat_factorization.py). Run `python RSA/factorization/fermat_factorization.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

101 and 103; multiply to verify.

</details>

## 3. Reused prime
Compare moduli 143 and 187.

<details>
<summary>Tool hint</summary>

Look for a common divisor.
Use [shared_prime_detector](../RSA/factorization/shared_prime_detector.py). Run `python RSA/factorization/shared_prime_detector.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

11; cofactors 13 and 17.

</details>

## 4. Exact power
Recover the integer whose cube is 74088.

<details>
<summary>Tool hint</summary>

Test an exact integer root.
Use [integer_root](../number-theory/integer_root.py). Run `python number-theory/integer_root.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

42; exact=True.

</details>

## 5. Key exchange
Given p=23, g=5, secrets 6 and 15, compute shared value.

<details>
<summary>Tool hint</summary>

Compute both public values first.
Use [dh_exchange](../Diffie-Hellman/dh_exchange.py). Run `python Diffie-Hellman/dh_exchange.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

Public 8 and 19; shared 2.

</details>

## 6. Hidden text
Decode hex 414243.

<details>
<summary>Tool hint</summary>

Identify representation, not encryption.
Use [converter](../encoding/converter.py). Run `python encoding/converter.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

ABC.

</details>

## 7. Classical cipher
Decrypt KHOOR with Caesar shift 3.

<details>
<summary>Tool hint</summary>

Reverse the shift.
Use [classical_cipher](../classical-ciphers/classical_cipher.py). Run `python classical-ciphers/classical_cipher.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

HELLO.

</details>

## 8. Integrity
Compute SHA-256 of abc and compare with a second run.

<details>
<summary>Tool hint</summary>

Use the same exact bytes.
Use [hash_calculator](../hashing/hash_calculator.py). Run `python hashing/hash_calculator.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad.

</details>

## 9. XOR reversal
Data 4043 was XORed with key 01. Recover original bytes.

<details>
<summary>Tool hint</summary>

XOR is its own inverse.
Use [xor_bytes](../XOR/xor_bytes.py). Run `python XOR/xor_bytes.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

4142 (AB).

</details>

## 10. Authenticated encryption
Encrypt hello using a generated key, then decrypt; change one ciphertext byte and retry.

<details>
<summary>Tool hint</summary>

Preserve key and nonce; compare authentication outcomes.
Use [aes_gcm](../symmetric-cryptography/aes_gcm.py). Run `python symmetric-cryptography/aes_gcm.py` from the repository root.

</details>

<details>
<summary>Solution and verification</summary>

Original decrypts; tampering fails authentication.

</details>
