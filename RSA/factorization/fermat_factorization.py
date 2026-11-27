"""Bounded Fermat factor search for close factors | GhostParticle404. Educational use."""
from math import isqrt

def factor(n,limit=100000):
    if n<4: return None
    if n%2==0: return 2,n//2
    a=isqrt(n)
    if a*a<n: a+=1
    for _ in range(limit):
        b=isqrt(a*a-n)
        if b*b==a*a-n:
            p,q=a-b,a+b
            return (p,q) if p>1 else None
        a+=1
    return None

def main():
    print('Factors or None:',factor(int(input('n: '))))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
