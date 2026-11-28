# GitHub Actions Troubleshooting

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Diagnose continuous integration workflows and reproduce failures locally.

## 2. Understanding the Problem

GitHub Actions runs jobs in fresh environments. Missing files, incompatible dependencies, incorrect YAML indentation and platform differences can cause failures.

## 3. Common Symptoms

- `Red workflow status`
- `invalid YAML`
- `dependency installation failure`
- `cancelled matrix job`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. GitHub Actions runs jobs in fresh environments. Missing files, incompatible dependencies, incorrect YAML indentation and platform differences can cause failures.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python --version
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

## 6. Step-by-Step Resolution

1. Open Actions > Cryptography tests > the failed run > the failed job.
2. Expand the first failing step and read its log.
3. Check .github/workflows/tests.yml, root requirements.txt and exact filename case.
4. Reproduce with the same Python version where possible.
5. Commit a targeted fix and inspect the new run.

## 7. Worked Example

The configured workflow tests Python 3.11 and 3.12 on Ubuntu. A failure on one version may cancel another matrix job under default fail-fast behavior; a cancelled job is not a passing test.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not paste secrets into workflow logs. Keep permissions minimal. Do not disable tests to obtain a green badge. A green workflow only verifies the configured jobs.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `Check both matrix jobs in the Actions tab after the fix.`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.github.com/en/actions)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
