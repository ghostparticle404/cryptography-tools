# Symmetric Cryptography — Tools

**Author:** GhostParticle404

Run from the repository root with an activated Python virtual environment. See [environment guide](../troubleshooting/Python_Virtual_Environments.md).

Install dependencies with `python -m pip install sympy cryptography` if needed.

## Aes Gcm
AES-GCM authenticated encryption and decryption

`python symmetric-cryptography/aes_gcm.py`

Example: encrypt, blank key, hello → random key/nonce and authenticated ciphertext

## Limitations
Educational tools; use only authorized data. Factor searches are bounded attempts, not proof of security; returned factors may be composite. Classical ciphers and XOR are not secure encryption. Toy Diffie–Hellman does not authenticate peers or validate subgroup order. MD5 and SHA-1 are legacy only; hashes are not password storage. AES-GCM requires secret keys and unique nonces per key; the demo prints keys and is not a key-management system. Encoding is not encryption; integer conversion loses leading zero bytes.
