#!/usr/bin/env python3
"""Compute Carmichael function. Educational use only. Author: GhostParticle404."""
from sympy import factorint, isprime
from math import lcm

def main():
    print("CARMICHAEL CALCULATOR | GhostParticle404")
    try:
        n = int(input("Enter n: "))
        if n < 2: raise ValueError("Enter n >= 2")
        f = factorint(n, limit=1000000)
        if not all(isprime(p) for p in f): raise ValueError("Incomplete factorization")
        values = [2**(k-2) if p == 2 and k >= 3 else (p-1)*p**(k-1) for p,k in f.items()]
        print("Carmichael:", lcm(*map(int,values)))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
