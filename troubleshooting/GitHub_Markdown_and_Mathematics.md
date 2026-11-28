# GitHub Markdown and Mathematics

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Write navigable documentation with working relative links, equations and diagrams.

## 2. Understanding the Problem

Markdown rendering differs across platforms. Relative links start from the containing document, not the repository root. Heading anchors are generated from heading text.

## 3. Common Symptoms

- `Unsupported macro: operatorname`
- `broken relative links`
- `malformed Mermaid`
- `broken anchors`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Markdown rendering differs across platforms. Relative links start from the containing document, not the repository root. Heading anchors are generated from heading text.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
# Inspect paths from repository root
ls number-theory/study-guides
ls RSA/rsa-breaker
```

## 6. Step-by-Step Resolution

1. Use GitHub Preview before committing.
2. Use dollar-delimited math and simple supported macros.
3. Replace unsupported \operatorname{lcm} with \mathrm{lcm}.
4. Use fenced mermaid blocks for diagrams.
5. Copy the actual heading permalink for anchors, especially duplicate headings.

## 7. Worked Example

From number-theory/study-guides/prime_checker_study_guide.md, link to ../prime_checker.py and ../../README.md. From RSA/factorization/study-guides/, the repository root is ../../../.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not assume a local Markdown renderer matches GitHub. Preserve case-sensitive filenames. Renaming a guide requires updating inbound and outbound links.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `Preview the committed document and click each changed link.`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.github.com/en/get-started/writing-on-github)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
