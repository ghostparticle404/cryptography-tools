"""Convert between text, hex, Base64, binary and nonnegative integers | GhostParticle404. Educational use."""
import base64,binascii

def main():
    mode=input('Input format text/hex/base64/binary/integer: ').lower(); s=input('Value: ')
    if mode=='text': b=s.encode()
    elif mode=='hex': b=bytes.fromhex(s)
    elif mode=='base64': b=base64.b64decode(s,validate=True)
    elif mode=='binary':
        s=''.join(s.split())
        if len(s)%8 or any(c not in '01' for c in s): raise ValueError('Use full 8-bit bytes')
        b=bytes(int(s[i:i+8],2) for i in range(0,len(s),8))
    elif mode=='integer':
        n=int(s)
        if n<0: raise ValueError('Nonnegative integers only')
        b=n.to_bytes(max(1,(n.bit_length()+7)//8),'big')
    else: raise ValueError('Unknown format')
    print('Bytes:',repr(b)); print('Hex:',b.hex()); print('Base64:',base64.b64encode(b).decode()); print('Binary:',' '.join(f'{x:08b}' for x in b)); print('Integer:',int.from_bytes(b,'big'))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
