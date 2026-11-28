# Terminal and File Paths

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Navigate directories and distinguish shell commands from Python source.

## 2. Understanding the Problem

Relative paths are resolved from the working directory. Pasting Python source into zsh can trigger shell parsing, including history expansion of !.

## 3. Common Symptoms

- `No such file or directory`
- `zsh: event not found: /usr/bin/env`
- `Python cannot open file`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Relative paths are resolved from the working directory. Pasting Python source into zsh can trigger shell parsing, including history expansion of !.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
# macOS / Linux
pwd
ls -la
# Windows PowerShell
Get-Location
Get-ChildItem -Force
```

## 6. Step-by-Step Resolution

1. Navigate to the repository root using cd and quote paths containing spaces.
2. Save Python source in a .py file using an editor, not directly at the shell prompt.
3. Execute the saved file with python.
4. On macOS Finder, Command+Shift+Period toggles hidden files.

## 7. Worked Example

From the root, python RSA/rsa-breaker/rsa_breaker.py uses the correct relative path. If you are already inside rsa-breaker, use python rsa_breaker.py instead.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not paste prompts such as $ or % into commands. Avoid combining two commands without a newline or separator. Do not delete hidden folders simply because they are hidden.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "from pathlib import Path; print(Path.cwd())"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/library/pathlib.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
