#!/usr/bin/env python3
"""Find common divisors and test coprimality. Educational use only. Author: GhostParticle404."""
from math import gcd

def main():
    print("GCD CALCULATOR | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        g = gcd(a,b)
        print("GCD:", g)
        print("Coprime:", g == 1)
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
