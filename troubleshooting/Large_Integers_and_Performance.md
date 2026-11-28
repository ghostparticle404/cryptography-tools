# Large Integers and Performance

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Distinguish computational difficulty from a program malfunction.

## 2. Understanding the Problem

Python integers have arbitrary precision subject to resources. Factoring large balanced RSA moduli is computationally hard. Search limits are not wall-clock timeouts.

## 3. Common Symptoms

- `Slow factorization`
- `apparent freeze`
- `integer string conversion limit`
- `high CPU usage`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Python integers have arbitrary precision subject to resources. Factoring large balanced RSA moduli is computationally hard. Search limits are not wall-clock timeouts.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -c "n=31243; print(n.bit_length(), len(str(n)))"
python benchmarks/factorization_benchmark.py
python -c "import sys; print(getattr(sys, 'get_int_max_str_digits', lambda: 'not available')())"
```

## 6. Step-by-Step Resolution

1. Start with small known examples.
2. Record input bit length, algorithm, search limits and elapsed time.
3. Interrupt an excessive run with Ctrl+C.
4. If p and q are known, use RSA Breaker Mode 2 instead of factoring n.
5. Compare algorithms using repeated controlled trials.

## 7. Worked Example

31243 factors into 157 and 199. A properly generated RSA-2048 modulus is not a realistic target for these educational factorization tools. A failed search does not prove security.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Avoid disabling integer conversion safeguards for untrusted inputs. Do not use floating-point roots for large exact integers. Do not interpret a single timing measurement as an algorithmic complexity proof.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "from math import isqrt; assert isqrt(144)==12"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/library/stdtypes.html#integer-string-conversion-length-limitation)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
