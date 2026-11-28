"""Educational Diffie-Hellman calculator v1.1 | GhostParticle404."""
from sympy import isprime


def validate(p, base, exponent, public=False):
    if p < 3 or not isprime(p):
        raise ValueError('p must be an odd prime')
    if not (1 <= base < p if public else 1 < base < p):
        raise ValueError('Public value must be in [1, p-1]' if public else 'g must be in [2, p-1]')
    if exponent < 1:
        raise ValueError('Private exponent must be positive')


def public_key(p, g, secret):
    validate(p, g, secret)
    return pow(g, secret, p)


def shared_key(p, peer, secret):
    validate(p, peer, secret, public=True)
    return pow(peer, secret, p)


def exchange(p, g, a, b):
    A, B = public_key(p, g, a), public_key(p, g, b)
    return A, B, shared_key(p, B, a), shared_key(p, A, b)


def show(label, formula, base, exponent, p, result):
    print(f'Formula: {formula}')
    print(f'Calculation: {base}^{exponent} mod {p}')
    print(f'[+] {label} = {result}')


def read(label):
    return int(input(label + ': '))


def main():
    print('DIFFIE-HELLMAN KEY EXCHANGE v1.1')
    print('1. Calculate Alice\'s public key (A)\n2. Calculate Bob\'s public key (B)\n3. Calculate Alice\'s shared secret\n4. Calculate Bob\'s shared secret\n5. Complete exchange\n6. Exit')
    mode = input('Select an option: ').strip()
    if mode == '6':
        return
    if mode not in ('1', '2', '3', '4', '5'):
        raise ValueError('Choose an option from 1 to 6')
    p = read('Public prime modulus (p)')
    if mode in ('1', '2', '5'):
        g = read('Public base (g)')
        if mode == '5':
            a = read("Alice's private exponent (a)")
            b = read("Bob's private exponent (b)")
            A, B, ka, kb = exchange(p, g, a, b)
            show('A', 'A = g^a mod p', g, a, p, A)
            show('B', 'B = g^b mod p', g, b, p, B)
            show('Alice shared key', 'K = B^a mod p', B, a, p, ka)
            show('Bob shared key', 'K = A^b mod p', A, b, p, kb)
            print(f'Shared keys match: {ka == kb}')
        else:
            label, exponent = ('A', 'a') if mode == '1' else ('B', 'b')
            secret = read(f'Private exponent ({exponent})')
            show(label, f'{label} = g^{exponent} mod p', g, secret, p, public_key(p, g, secret))
    else:
        label, exponent, peer = ('Alice', 'a', 'B') if mode == '3' else ('Bob', 'b', 'A')
        value = read(f'Peer public key ({peer})')
        secret = read(f'Private exponent ({exponent})')
        show(f'{label} shared key', f'K = {peer}^{exponent} mod p', value, secret, p, shared_key(p, value, secret))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print('Stopped:', exc)
        raise SystemExit(1)
