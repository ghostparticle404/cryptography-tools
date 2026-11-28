# Python Installation and PATH

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Identify the interpreter and understand how the shell finds executable programs.

## 2. Understanding the Problem

PATH is an ordered list of directories searched for executables. Multiple installations can coexist; pip may belong to a different interpreter.

## 3. Common Symptoms

- `command not found: python`
- `python is not recognized`
- `unexpected Python version`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. PATH is an ordered list of directories searched for executables. Multiple installations can coexist; pip may belong to a different interpreter.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
# macOS / Linux
command -v python3
python3 --version
python3 -c "import sys; print(sys.executable)"
# Windows PowerShell
Get-Command python -All
py -0p
python --version
```

## 6. Step-by-Step Resolution

1. Install a supported Python release from python.org or a trusted package manager.
2. On macOS, use python3 if python is absent.
3. On Windows, use the Python launcher (py) if installed.
4. Restart the terminal after installation.
5. Create a virtual environment using the intended interpreter, then activate it.

## 7. Worked Example

If python3 reports one version and python reports another, compare sys.executable before installing anything. Inside the activated environment, python should point to .venv.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not delete system Python or blindly overwrite PATH. On Windows, app execution aliases can intercept python; inspect Get-Command before changing aliases.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "import sys; print(sys.executable)"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/using/index.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
