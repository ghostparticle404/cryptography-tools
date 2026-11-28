# Git and GitHub Basics

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Understand repository structure, commits and safe publishing.

## 2. Understanding the Problem

Git tracks snapshots of files; GitHub hosts repositories. A commit is not necessarily uploaded until pushed. Browser uploads do not automatically synchronize local copies.

## 3. Common Symptoms

- `Duplicate folders`
- `hidden .gitignore`
- `rejected push`
- `accidentally staged environment`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Git tracks snapshots of files; GitHub hosts repositories. A commit is not necessarily uploaded until pushed. Browser uploads do not automatically synchronize local copies.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
git status
git remote -v
git log -5 --oneline
git ls-files
```

## 6. Step-by-Step Resolution

1. On GitHub, open the intended folder and use Add file > Upload files or Create new file.
2. Review paths before committing.
3. Keep .gitignore at the root.
4. Exclude .venv/, __pycache__/, *.pyc, .DS_Store and secret files.
5. For local Git, inspect git status before committing.

## 7. Worked Example

To create a workflow in the browser, enter .github/workflows/tests.yml as the filename from the root. GitHub creates the intermediate directories.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Never upload .git/ or virtual environments. .gitignore does not remove already tracked files or secrets from history. If a secret is exposed, revoke or rotate it immediately. Avoid force pushes without understanding the consequences.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `git status --short`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.github.com/en/repositories)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
