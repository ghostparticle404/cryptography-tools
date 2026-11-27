"""Solve congruences with pairwise coprime moduli | GhostParticle404. Educational use."""
from math import gcd,prod

def crt(residues, moduli):
    if not moduli or len(residues)!=len(moduli) or any(m<2 for m in moduli): raise ValueError('Invalid inputs')
    if any(gcd(a,b)!=1 for i,a in enumerate(moduli) for b in moduli[i+1:]): raise ValueError('Moduli must be pairwise coprime')
    M=prod(moduli)
    return sum(a*(M//m)*pow(M//m,-1,m) for a,m in zip(residues,moduli))%M,M

def main():
    a=list(map(int,input('Remainders, space separated: ').split()))
    m=list(map(int,input('Moduli, space separated: ').split()))
    print('Solution, combined modulus:',crt(a,m))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
