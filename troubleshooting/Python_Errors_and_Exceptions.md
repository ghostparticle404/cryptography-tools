# Python Errors and Exceptions

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Read tracebacks and isolate the failing operation.

## 2. Understanding the Problem

A traceback identifies the call stack and exception. Syntax errors occur during parsing; runtime exceptions occur while executing code.

## 3. Common Symptoms

- `ValueError`
- `TypeError`
- `SyntaxError`
- `ImportError`
- `ZeroDivisionError`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. A traceback identifies the call stack and exception. Syntax errors occur during parsing; runtime exceptions occur while executing code.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -m py_compile RSA/rsa-breaker/rsa_breaker.py
python RSA/rsa-breaker/rsa_breaker.py
```

## 6. Step-by-Step Resolution

1. Read the last exception line first, then locate the relevant file and line in the traceback.
2. Reproduce with a small input.
3. Check expected types and mathematical preconditions.
4. Fix the cause rather than suppressing all exceptions.

## 7. Worked Example

int("hello") raises ValueError. Enter a decimal integer such as 157 instead. A modular inverse can also raise ValueError even when both inputs are integers, because an inverse may not exist.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not catch every exception and silently continue. Do not share tracebacks containing secret keys or personal paths without redaction.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -m py_compile RSA/rsa-breaker/rsa_breaker.py`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/tutorial/errors.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
