# Python Dependencies and Pip

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Install and diagnose dependencies in the correct environment.

## 2. Understanding the Problem

Packages are installed into a particular interpreter environment. A requirements file lists dependencies but unpinned versions may change over time.

## 3. Common Symptoms

- `ModuleNotFoundError`
- `externally-managed-environment`
- `dependency resolution failure`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Packages are installed into a particular interpreter environment. A requirements file lists dependencies but unpinned versions may change over time.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -m pip --version
python -m pip list
python -m pip check
python -c "import sys; print(sys.executable)"
```

## 6. Step-by-Step Resolution

1. Activate the repository virtual environment.
2. From the root run python -m pip install -r requirements.txt.
3. If pip reports a conflict, read the incompatible version constraints and use a clean environment to reproduce it.

## 7. Worked Example

For missing SymPy, run python -m pip install sympy inside the environment, then python -c "import sympy; print(sympy.__version__)". For AES-GCM, install cryptography.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Avoid sudo pip and --break-system-packages. Do not confuse the import name with the distribution name. Record tested versions with pip freeze, but review before publishing a lock file.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -m pip check`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://pip.pypa.io/en/stable/user_guide/)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
