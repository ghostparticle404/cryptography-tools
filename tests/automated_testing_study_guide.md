# Automated Testing Study Guide: Cryptographic Software Quality

**Author:** GhostParticle404

## 1. Learning objectives

Distinguish testing from benchmarking, write assertions, select representative inputs, interpret failures, and understand the limits of cryptographic correctness tests.

## 2. What is testing?

A test compares observed behavior against an independently justified expectation. A unit test targets a small function; an integration test checks interacting components; a CLI test exercises a program through its terminal interface. Regression testing repeats checks after changes. Quality assurance also includes review, requirements, and defect management.

## 3. Notation and vocabulary

| Term | Meaning |
|---|---|
| Assertion | A condition that must hold |
| Fixture | Prepared input or environment |
| KAT | Known-answer test |
| Edge case | Input near a boundary or unusual condition |
| CI | Continuous integration |
| Coverage | Fraction of a defined code or requirements set exercised |

## 4. Your first test

```python
import unittest
from math import gcd

class TestExample(unittest.TestCase):
    def test_gcd(self):
        self.assertEqual(gcd(21, 35), 7)

if __name__ == '__main__':
    unittest.main()
```

This illustrative test checks the standard library, not the repository GCD script. The repository suite instead executes the actual script with simulated input.

## 5. Designing test cases

Positive tests check valid input. Negative tests check rejection or safe failure. Boundary tests examine values such as zero, one, empty input, and maximum supported sizes. Choose expected behavior from specifications, not from the program under test.

## 6. Cryptographic test strategies

| Strategy | Example |
|---|---|
| Known answer | SHA-256 of abc matches a published digest |
| Round trip | Decrypt an encrypted laboratory message |
| Invariant | Recovered factors multiply to the original integer |
| Negative | Modified AES-GCM ciphertext must be rejected |
| Equivalence | RSA Breaker modes agree for the same primes |

Round trips alone are insufficient: two mutually incorrect functions can still reverse each other. Combine them with independent known answers.

## 7. Mathematical verification

For a recovered factor pair, require both factors to exceed one and verify their product equals n. If prime factors are required, also check primality. For modular inverses, verify `(a*x) % n == 1`. For CRT, verify every original congruence. For Diffie-Hellman, compare both shared values, while remembering that agreement alone does not establish authentication.

## 8. Testing the actual programs

The [helper](./helpers.py) launches scripts with the same Python interpreter as the test runner, passes newline-separated inputs, captures output, and imposes a timeout. Tests check meaningful output in addition to return codes. Output-based tests may need updates if prompt or result formatting changes.

## 9. Running and interpreting tests

From the repository root with dependencies installed:

```bash
python -m unittest discover -s tests -v
```

A failure is useful information. Read the assertion, reproduce the input, inspect the source, correct the defect, and rerun the suite. An error may instead indicate a missing dependency or file. A timeout indicates that the operation exceeded the test budget, not necessarily a mathematical error.

## 10. Coverage and security

Tool coverage means that each tool has at least one test; it is not line or branch coverage. Coverage tools can measure executed code, but subprocess coverage requires appropriate configuration. Even 100% line coverage cannot prove absence of defects. Security testing also requires threat modeling, dependency review, misuse cases and specialist cryptographic review.

## 11. Continuous integration

CI runs checks automatically when code changes. The provided GitHub Actions workflow installs dependencies and runs unittest on two Python versions. It does not deploy software or require secrets. Review failing jobs and retain reproducible logs. Pin dependencies and action revisions as appropriate for a mature project.

## 12. Documenting results

Use the [test report template](./test_report_template.md). Record the commit, environment, inputs, expected and actual results, defects and limitations. Do not include real keys or sensitive data. Distinguish tests actually executed from planned tests.

## 13. Continue learning

- [Python unittest](https://docs.python.org/3/library/unittest.html)
- [Python subprocess](https://docs.python.org/3/library/subprocess.html)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Benchmarking](../benchmarks/README.md)
- [Practice labs](../practice-with-these-tools/README.md)

[Return to Automated Testing](./README.md)

© 2026 GhostParticle404
