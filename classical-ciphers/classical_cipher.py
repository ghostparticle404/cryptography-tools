"""Caesar, ROT13, Atbash and Vigenere on ASCII letters | GhostParticle404. Educational use."""
def transform(text,mode,key='',decrypt=False):
    if mode not in ('caesar','rot13','atbash','vigenere'): raise ValueError('Unknown cipher')
    if mode=='vigenere' and (not key or not key.isascii() or not key.isalpha()): raise ValueError('ASCII letters required for key')
    out=[]; j=0
    for c in text:
        if not c.isascii() or not c.isalpha(): out.append(c); continue
        base=65 if c.isupper() else 97; x=ord(c)-base
        if mode=='atbash': y=25-x
        else:
            shift=13 if mode=='rot13' else int(key) if mode=='caesar' else ord(key[j%len(key)].lower())-97
            y=(x+(-shift if decrypt else shift))%26
        out.append(chr(base+y)); j+=1
    return ''.join(out)

def main():
    mode=input('caesar/rot13/atbash/vigenere: ').lower(); text=input('Text: ')
    key=input('Key (shift or letters): ') if mode in ('caesar','vigenere') else ''
    print(transform(text,mode,key,input('Decrypt? y/n: ').lower()=='y'))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
