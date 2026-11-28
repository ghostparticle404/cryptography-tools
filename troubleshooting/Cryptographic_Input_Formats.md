# Cryptographic Input Formats

**Author:** GhostParticle404  
**Level:** Beginner to Intermediate

[Return to Troubleshooting](./README.md) | [Repository Home](../README.md)

## 1. Learning Objectives

Identify bytes, text, hexadecimal, Base64 and integer representations.

## 2. Understanding the Problem

Cryptographic algorithms consume bytes or integers, not interchangeable display strings. Encoding changes representation; it does not encrypt data.

## 3. Common Symptoms

- `Non-hexadecimal digit`
- `incorrect padding`
- `UnicodeDecodeError`
- `invalid key length`

## 4. Why It Happens

Start by separating environment problems, invalid inputs, mathematical constraints and implementation defects. Cryptographic algorithms consume bytes or integers, not interchangeable display strings. Encoding changes representation; it does not encrypt data.

## 5. Diagnostic Commands

Run commands individually from the repository root unless noted. Lines marked for another operating system are alternatives, not additional steps.

```text
python -c "print(bytes.fromhex('4142'))"
python -c "import base64; print(base64.b64decode('QUI=', validate=True))"
python -c "print(int.from_bytes(b'AB', 'big'))"
```

## 6. Step-by-Step Resolution

1. Identify the expected format from the tool prompt.
2. Convert using encoding/converter.py or standard Python.
3. Check byte length after decoding.
4. Use UTF-8 only when the data is intended as UTF-8 text.
5. Preserve original bytes and byte order.

## 7. Worked Example

AB is text; 4142 is its hexadecimal representation; QUI= is its Base64 representation; 16706 is its unsigned big-endian integer. AES keys of 16, 24 or 32 bytes have 32, 48 or 64 hex characters respectively.

## 8. Platform Considerations

Use the interpreter belonging to your environment. On macOS/Linux use `source .venv/bin/activate`; on Windows PowerShell use `.\.venv\Scripts\Activate.ps1`. Commands and paths may differ; do not copy shell prompts.

## 9. Common Mistakes

Do not treat a hex string as raw bytes without decoding. Integer conversion loses leading zero bytes unless length is preserved. Do not add Base64 padding blindly or execute decoded suspicious content.

## 10. Preventing Future Problems

Record the interpreter version, repository revision, input format and exact command before changing configuration. Make one change at a time and verify its effect.

## 11. Verification Checklist

- [ ] Reproduce the original symptom with non-sensitive data.
- [ ] Identify the relevant environment or mathematical assumption.
- [ ] Apply the smallest appropriate correction.
- [ ] Verify: `python -c "assert bytes.fromhex('4142') == b'AB'"`
- [ ] Record the result and any remaining limitations.

## 12. Related Resources

- [Official reference](https://docs.python.org/3/library/base64.html)
- [Python Virtual Environments](./Python_Virtual_Environments.md)
- [Troubleshooting index](./README.md)

---

© 2026 GhostParticle404
