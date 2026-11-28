# Automated Testing Troubleshooting

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Run tests, interpret failures and distinguish software defects from test defects.

## 2. Understanding the Problem

unittest discovers test modules and methods by naming conventions. A failure usually indicates an assertion mismatch; an error indicates an unexpected exception.

## 3. Common Symptoms

- `FAIL`
- `ERROR`
- `Ran 0 tests`
- `ModuleNotFoundError`
- `timeout`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. unittest discovers test modules and methods by naming conventions. A failure usually indicates an assertion mismatch; an error indicates an unexpected exception.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -m unittest discover -s tests -v
python -m unittest discover -s tests -p "test_rsa_breaker.py" -v
```

## 6. Step-by-Step Resolution

1. Run from the repository root with dependencies installed.
2. Confirm test files begin with test_ and methods begin with test_.
3. Read the failing assertion or traceback.
4. Reproduce the smallest failing case, inspect the implementation and expected result, then rerun the targeted test and full suite.

## 7. Worked Example

For RSA Breaker, both modes should produce n=31243, phi=30888 and lambda=5148 for primes 157 and 199. A changed output label may break a text-based test even if the arithmetic remains correct.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not change expected values merely to make tests pass. A passing suite does not prove complete correctness or security. Avoid timing assertions that depend on machine speed.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -m unittest discover -s tests -v`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/library/unittest.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
