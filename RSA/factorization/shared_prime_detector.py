"""Compare two moduli for a nontrivial common divisor | GhostParticle404. Educational use."""
from math import gcd

def main():
    a,b=int(input('First modulus: ')),int(input('Second modulus: '))
    if min(a,b)<2: raise ValueError('Moduli must exceed one')
    g=gcd(a,b)
    print('GCD:',g)
    if 1<g<min(a,b): print('Shared factor and cofactors:',g,a//g,b//g)
    else: print('No proper shared factor of both moduli established')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
