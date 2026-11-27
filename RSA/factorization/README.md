# RSA Factorization Tools

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate  
**Language:** Python 3

Four educational tools for investigating integer factorization and shared factors in weak RSA examples. Unlike RSA Breaker, these tools focus on specific mathematical strategies.

## Tool and study guide index

| Tool | Study guide | Purpose |
|---|---|---|
| [Fermat Factorization](fermat_factorization.py) | [Study guide](study-guides/fermat_factorization_study_guide.md) | Close factors |
| [Pollard's Rho](pollard_rho.py) | [Study guide](study-guides/pollard_rho_study_guide.md) | Relatively small factors |
| [Pollard's p − 1](pollard_p_minus_1.py) | [Study guide](study-guides/pollard_p_minus_1_study_guide.md) | Smooth p − 1 |
| [Shared Prime Detector](shared_prime_detector.py) | [Study guide](study-guides/shared_prime_detector_study_guide.md) | Common divisor of two moduli |

## Installation and setup

Download or clone the repository, then open a terminal in the repository root (`cryptography-tools`). If downloading a ZIP, extract it first.

```bash
git clone https://github.com/ghostparticle404/cryptography-tools.git
cd cryptography-tools
```

Create a virtual environment if you do not already have one.

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the toolkit dependencies:

```bash
python -m pip install -r requirements.txt
```

See the [virtual environment guide](../../troubleshooting/Python_Virtual_Environments.md) for setup and troubleshooting. Run all commands below from the repository root.

## Worked examples

### Fermat factorization

```bash
python RSA/factorization/fermat_factorization.py
```

Enter `10403`. Expected factors: 101 and 103. Fermat searches for a difference of squares. Here 102² − 1² = 10403, so the factors are 102 − 1 and 102 + 1. This method is especially useful when factors are close together.

### Pollard's rho

```bash
python RSA/factorization/pollard_rho.py
```

Enter `8051`. Expected factor pair: 83 and 97, in either order. The algorithm uses modular sequences and greatest common divisors to look for a nontrivial factor. Its success and runtime depend on the input and search settings.

### Pollard's p − 1

```bash
python RSA/factorization/pollard_p_minus_1.py
```

Enter `299`. Expected factor pair: 13 and 23 if the bounded search succeeds. The stage-one method exploits a prime factor whose predecessor has suitably small prime-power divisors. For example, 13 − 1 = 12 = 2² × 3. A suitable bound can help isolate a factor, but success is not guaranteed.

### Shared prime detector

```bash
python RSA/factorization/shared_prime_detector.py
```

Enter `143` and `187` separately. Their greatest common divisor is 11: 143 = 11 × 13 and 187 = 11 × 17. A nontrivial common divisor can reveal a weakness in key generation. The divisor is not automatically prime.

## Choosing a tool

| Evidence | Suggested approach |
|---|---|
| Factors suspected to be close | Fermat |
| A relatively small factor may exist | Pollard's rho |
| A factor may have smooth p − 1 | Pollard's p − 1 |
| Two moduli are available | Shared Prime Detector |
| No special structure is known | [RSA Breaker](../rsa-breaker/README.md) or general factorization |

## Verification and practice

Multiply recovered factors to check the original integer; use [Prime Checker](../../number-theory/prime_checker.py) to check whether each factor is prime. For a shared divisor, verify that both moduli divide evenly by it. A divisor equal to an entire modulus is not evidence of two distinct keys sharing a proper factor.

- [Advanced CTF Challenges](../../practice-with-these-tools/12_Advanced_CTF_Challenges.md)
- [RSA Breaking](../../practice-with-these-tools/10_RSA_Breaking.md)
- [Performance benchmarks](../../benchmarks/)

## Limitations

Searches are bounded attempts, not guaranteed timeouts or complete factorizations. Returned factors can be composite. Failure does not prove security. These algorithms cannot practically factor arbitrary properly generated modern RSA moduli on ordinary hardware. Use only educational or authorized inputs.

## References

- [SymPy number theory](https://docs.sympy.org/latest/modules/ntheory.html)
- [RSA study guide](../rsa-breaker/rsa_breaker_study_guide.md)

---

[Return to RSA Cryptography](../README.md) · [Return to Cryptography Tools](../../README.md)

© 2026 GhostParticle404
