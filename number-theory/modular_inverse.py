#!/usr/bin/env python3
"""Find modular multiplicative inverse. Educational use only. Author: GhostParticle404."""
from math import gcd

def main():
    print("MODULAR INVERSE | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        n = int(input("Enter n: "))
        if n < 2 or gcd(a,n) != 1: raise ValueError("No inverse for these inputs")
        x = pow(a,-1,n)
        print("Inverse:", x)
        print("Verification:", a*x % n)
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
