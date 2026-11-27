"""Bounded Pollard p minus one stage-one search | GhostParticle404. Educational use."""
from math import gcd

def factor(n,bound=1000):
    if n<4: return None
    for base in (2,3,5,7):
        a=base%n
        for j in range(2,bound+1):
            a=pow(a,j,n); d=gcd(a-1,n)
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
