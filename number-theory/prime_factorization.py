#!/usr/bin/env python3
"""Find prime factors. Educational use only. Author: GhostParticle404."""
from sympy import factorint, isprime

def main():
    print("PRIME FACTORIZATION | GhostParticle404")
    try:
        n = int(input("Enter n: "))
        if n < 2: raise ValueError("Enter n >= 2")
        f = factorint(n, limit=1000000)
        print("Factors:", f)
        print("Complete (primality tests):", all(isprime(p) for p in f))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
