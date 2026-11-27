"""Bounded Pollard rho factor search | GhostParticle404. Educational use."""
from math import gcd
from random import Random

def factor(n,limit=100000):
    if n<4: return None
    if n%2==0: return 2,n//2
    rng=Random(42)
    for _ in range(8):
        x=y=rng.randrange(2,n); c=rng.randrange(1,n)
        for _ in range(limit):
            x=(x*x+c)%n; y=(y*y+c)%n; y=(y*y+c)%n
            d=gcd(abs(x-y),n)
            if 1<d<n: return d,n//d
            if d==n: break
    return None

def main():
    print('Factors or None:',factor(int(input('n: '))))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
