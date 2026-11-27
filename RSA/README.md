# RSA Cryptography

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

A collection of Python-based tools and educational
resources exploring RSA public-key cryptography,
its mathematical foundations, and its security assumptions.

These tools are designed for mathematical experimentation,
cybersecurity education, and CTF challenges.

## Available Tools

### RSA Breaker

[Explore RSA Breaker](./rsa-breaker/README.md)

Analyze an RSA modulus or two known prime factors using RSA Breaker v1.1.

| Mode | Input | Output |
|---|---|---|
| 1 | n | p, q, totient, Carmichael value |
| 2 | p and q | n, totient, Carmichael value |

- Recover prime factors p and q.
- Calculate Euler's totient.
- Calculate Carmichael's function.
- Verify recovered factors.
- Measure factorization performance.

### RSA Operations

[Explore RSA Operations](./rsa-operations/README.md)

Perform fundamental RSA cryptographic operations.

| Tool | Purpose |
|---|---|
| [RSA Key Generator](./rsa-operations/rsa_key_generator.py) | Calculate educational RSA key parameters. |
| [RSA Encryption](./rsa-operations/rsa_encrypt.py) | Encrypt plaintext integers using textbook RSA. |
| [RSA Decryption](./rsa-operations/rsa_decrypt.py) | Recover plaintext integers using textbook RSA. |

### RSA Factorization

[Explore RSA Factorization](./factorization/README.md)

| Tool | Study guide | Purpose |
|---|---|---|
| [Fermat Factorization](./factorization/fermat_factorization.py) | [Study guide](./factorization/study-guides/fermat_factorization_study_guide.md) | Close factors |
| [Pollard's Rho](./factorization/pollard_rho.py) | [Study guide](./factorization/study-guides/pollard_rho_study_guide.md) | Relatively small factors |
| [Pollard's p − 1](./factorization/pollard_p_minus_1.py) | [Study guide](./factorization/study-guides/pollard_p_minus_1_study_guide.md) | Smooth p − 1 |
| [Shared Prime Detector](./factorization/shared_prime_detector.py) | [Study guide](./factorization/study-guides/shared_prime_detector_study_guide.md) | Common divisor of two moduli |

## Learn the Mathematics

[The Mathematics Behind RSA](./rsa-breaker/rsa_breaker_study_guide.md)

A comprehensive beginner-friendly guide covering:

- Mathematical symbols, notation, and pronunciation.
- Prime numbers and integer factorization.
- Modular arithmetic.
- Euler's totient function.
- Carmichael's function.
- Modular multiplicative inverses.
- RSA key generation.
- RSA encryption and decryption.
- Computational complexity.
- Factorization algorithms.
- Modern RSA security.
- Quantum computing.

### Companion study guides for RSA operations

| Tool | Study guide | Purpose |
|---|---|---|
| [RSA Key Generator](./rsa-operations/rsa_key_generator.py) | [Study guide](./rsa-operations/study-guides/rsa_key_generator_study_guide.md) | Construct parameters from supplied primes |
| [RSA Encryption](./rsa-operations/rsa_encrypt.py) | [Study guide](./rsa-operations/study-guides/rsa_encrypt_study_guide.md) | Encrypt a plaintext integer |
| [RSA Decryption](./rsa-operations/rsa_decrypt.py) | [Study guide](./rsa-operations/study-guides/rsa_decrypt_study_guide.md) | Decrypt a ciphertext integer |

## Supporting Tools

[Number Theory Tools](../number-theory/README.md)

Explore the mathematical operations that support
RSA and other cryptographic algorithms.

## Practice with These Tools

[Explore the Practice Labs](../practice-with-these-tools/README.md)

Develop your cryptographic problem-solving skills
through guided exercises and CTF-style challenges.

Learn to:

- Identify the mathematical problem.
- Determine which information is available.
- Identify missing information.
- Select the appropriate tool.
- Interpret mathematical results.
- Combine multiple tools to solve complex challenges.
- Recognize the limitations of each approach.

## Getting Started

From the repository root, activate your virtual environment and run:

```bash
python -m pip install -r requirements.txt
python RSA/rsa-breaker/rsa_breaker.py
```

See the category READMEs for individual commands and examples.

## Troubleshooting

[Python Virtual Environments: A Beginner's Guide](../troubleshooting/Python_Virtual_Environments.md)

## Limitations

These tools are educational implementations.

They cannot practically factorize properly generated
modern RSA moduli using ordinary computing resources.

The RSA encryption and decryption tools demonstrate
textbook RSA without secure padding.

They must not be used to protect real-world sensitive data.

## Ethical Use

These tools are intended for educational purposes,
authorized security research, and CTF challenges.

---

[Return to Cryptography Tools](../README.md)

© 2026 GhostParticle404

