# Cross-Platform Compatibility

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Adapt commands to macOS, Linux and Windows without changing mathematical inputs.

## 2. Understanding the Problem

Shell syntax, executable names, filesystem case sensitivity and environment activation differ across operating systems.

## 3. Common Symptoms

- `python not found`
- `activation script blocked`
- `path case mismatch`
- `permission denied`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Shell syntax, executable names, filesystem case sensitivity and environment activation differ across operating systems.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
# macOS / Linux
python3 --version
pwd
# Windows PowerShell
py --version
Get-Location
```

## 6. Step-by-Step Resolution

1. On macOS/Linux create an environment with python3 -m venv .venv and activate with source .venv/bin/activate.
2. On Windows use py -m venv .venv and .\.venv\Scripts\Activate.ps1.
3. If activation is blocked, use .\.venv\Scripts\python.exe directly instead of weakening system policy.

## 7. Worked Example

Run the same script from the root on each platform: python number-theory/prime_checker.py. On Windows without activation, use .\.venv\Scripts\python.exe number-theory/prime_checker.py.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not assume Bash commands work in PowerShell. Use exact filename capitalization; Linux is typically case-sensitive. Text line endings may change file hashes.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "import platform; print(platform.platform())"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/library/venv.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
