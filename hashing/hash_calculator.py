"""Generate or compare text and file digests | GhostParticle404. Educational use."""
import hashlib,hmac

def main():
    alg=input('sha256/sha512/sha1/md5: ').lower()
    if alg not in ('sha256','sha512','sha1','md5'): raise ValueError('Unsupported algorithm')
    h=hashlib.new(alg); mode=input('text/file: ').lower()
    if mode=='text': h.update(input('Text: ').encode())
    elif mode=='file':
        try:
            with open(input('File path: '),'rb') as f:
                for chunk in iter(lambda:f.read(65536),b''): h.update(chunk)
        except OSError as exc: print(exc); return
    else: raise ValueError('Unknown mode')
    digest=h.hexdigest(); print('Digest:',digest)
    expected=input('Expected digest (optional): ').strip().lower()
    if expected: print('Match:',hmac.compare_digest(digest,expected))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
