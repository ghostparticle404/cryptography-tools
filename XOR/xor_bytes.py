"""Repeating-key XOR on hexadecimal bytes | GhostParticle404. Educational use."""
def main():
    data=bytes.fromhex(input('Data hex: ')); key=bytes.fromhex(input('Key hex: '))
    if not key: raise ValueError('Empty key')
    out=bytes(x^key[i%len(key)] for i,x in enumerate(data))
    print('Hex:',out.hex()); print('Bytes:',repr(out))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
