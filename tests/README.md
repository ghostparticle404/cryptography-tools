# Automated Testing and Quality Assurance

**Author:** GhostParticle404  
**Framework:** Python unittest

## 1. Overview

Tests check actual tool behavior against known mathematical results. They complement practice exercises (learner competence) and benchmarks (performance). They are not a security certification.

## 2. Test inventory

| File | Scope |
|---|---|
| test_expansion.py | Original five regression tests; retain existing file |
| test_number_theory.py | All 12 number theory tools |
| test_rsa_breaker.py | RSA Breaker v1.1 modes and invalid inputs |
| test_rsa_operations.py | Key parameters, encryption, decryption |
| test_factorization.py | Three bounded factor searches and shared factors |
| test_diffie_hellman.py | Shared secret agreement |
| test_xor.py | Known-key reversal and single-byte candidate |
| test_classical_ciphers.py | Four ciphers and Vigenere decryption |
| test_encoding.py | Five input representations |
| test_hashing.py | Known SHA-256 digest and mismatch |
| test_aes_gcm.py | Round trip and tamper rejection |
| helpers.py | Shared subprocess runner with 30-second timeout |

[Automated Testing Study Guide](./automated_testing_study_guide.md)

## 3. Setup

Download the repository and open a terminal in its root. Create and activate a virtual environment as described in the [environment guide](../troubleshooting/Python_Virtual_Environments.md).

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

To run one category:

```bash
python -m unittest discover -s tests -p 'test_rsa_breaker.py' -v
```

## 4. Reading results

`ok` means the assertions passed. `FAIL` means an assertion failed; `ERROR` means an unexpected exception occurred. Read the traceback and compare actual and expected behavior. A zero exit status alone is insufficient because some educational scripts print an error and exit normally.

## 5. Continuous integration

The optional `.github/workflows/tests.yml` workflow belongs at the repository root, not inside tests. It runs the suite on pushes, pull requests and manual dispatch using Python 3.11 and 3.12 on Linux. View results in GitHub's Actions tab. No secrets are needed. A failing job should be investigated before merging changes.

## 6. Verification status

41 test methods (including the original five) passed against archived expansion source in the development environment. Five additional RSA Breaker tests target the documented v1.1 interface; the actual published script was unavailable for execution. The combined expected count is 46 methods if the original five remain unchanged. Subtests may exercise multiple inputs. Live GitHub and cross-platform results remain unverified.

## 7. Test report template

Copy the [software test report template](./test_report_template.md) for each release or investigation. Record failures as well as successes.

## 8. Limitations

The suite samples behavior across 27 tools; it does not establish exhaustive branch coverage, cryptographic security, resistance to side channels, or production readiness. Some tests depend on CLI output labels. Random AES keys are temporary laboratory values and must not be logged or published. Never change expected results merely to make a failing test pass.

[Return to Cryptography Tools](../README.md)

© 2026 GhostParticle404
