"""Toy Diffie-Hellman exchange with supplied private exponents | GhostParticle404. Educational use."""
from sympy import isprime

def main():
    p,g,a,b=[int(input(s+': ')) for s in ('Prime p','Base g','Alice secret','Bob secret')]
    if not isprime(p) or not 1<g<p or min(a,b)<1: raise ValueError('Invalid toy parameters')
    A,B=pow(g,a,p),pow(g,b,p)
    print('Public values:',A,B)
    print('Shared values:',pow(B,a,p),pow(A,b,p))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
