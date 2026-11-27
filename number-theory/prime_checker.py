#!/usr/bin/env python3
"""Test primality. Educational use only. Author: GhostParticle404."""
from sympy import isprime

def main():
    print("PRIME CHECKER | GhostParticle404")
    try:
        n = int(input("Enter n: "))
        if n < 2: raise ValueError("Enter n >= 2")
        print("Prime:", isprime(n))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
