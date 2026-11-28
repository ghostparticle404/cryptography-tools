# Cryptographic Errors and Verification

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Validate mathematical assumptions and interpret authentication failures.

## 2. Understanding the Problem

Cryptographic operations have mathematical preconditions. AES-GCM authentication requires matching key, nonce, ciphertext/tag and associated data.

## 3. Common Symptoms

- `Composite prime input`
- `inverse does not exist`
- `incomplete factorization`
- `InvalidTag`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Cryptographic operations have mathematical preconditions. AES-GCM authentication requires matching key, nonce, ciphertext/tag and associated data.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -c "from math import gcd; print(gcd(7,120))"
python -c "from sympy import isprime; print(isprime(157))"
python -c "print((7*103)%120)"
```

## 6. Step-by-Step Resolution

1. For RSA, verify distinct prime factors and their product.
2. For modular inverses, check gcd(a,n)=1 for n>1.
3. For incomplete factorization, verify each returned factor and do not treat composite factors as primes.
4. For AES-GCM, check all parameters and reject unauthenticated plaintext.

## 7. Worked Example

7 has inverse 103 modulo 120 because 7*103 mod 120 equals 1. The value 6 has no inverse modulo 120 because their GCD is 6.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Never bypass authentication failures. Do not reuse an AES-GCM nonce under the same key. A mathematically correct textbook RSA example is not secure production encryption.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "assert (7*103)%120 == 1"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://cryptography.io/en/latest/hazmat/primitives/aead/)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
