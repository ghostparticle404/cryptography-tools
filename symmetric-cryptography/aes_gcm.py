"""AES-GCM authenticated encryption and decryption | GhostParticle404. Educational use."""
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def main():
    mode=input('encrypt/decrypt: ').strip().lower()
    if mode=='encrypt':
        raw=input('Key hex (blank generates 256-bit key): ').strip(); key=bytes.fromhex(raw) if raw else AESGCM.generate_key(bit_length=256)
        nonce=os.urandom(12); data=input('Plaintext: ').encode(); ct=AESGCM(key).encrypt(nonce,data,None)
        print('Key hex (keep secret):',key.hex()); print('Nonce hex:',nonce.hex()); print('Ciphertext + tag hex:',ct.hex())
    elif mode=='decrypt':
        key=bytes.fromhex(input('Key hex: ')); nonce=bytes.fromhex(input('Nonce hex: ')); ct=bytes.fromhex(input('Ciphertext + tag hex: '))
        try: print('Plaintext bytes:',repr(AESGCM(key).decrypt(nonce,ct,None)))
        except InvalidTag: print('Authentication failed; no plaintext released')
    else: raise ValueError('Unknown mode')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
