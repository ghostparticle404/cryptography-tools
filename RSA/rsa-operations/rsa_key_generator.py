#!/usr/bin/env python3
"""Construct textbook RSA parameters from supplied primes. Educational use only. Author: GhostParticle404."""
from sympy import isprime
from math import gcd,lcm

def main():
    print("RSA KEY GENERATOR | GhostParticle404")
    try:
        p = int(input("Enter p: "))
        q = int(input("Enter q: "))
        e = int(input("Enter e: "))
        if p == q or min(p,q) <= 2 or not all(isprime(x) for x in (p,q)): raise ValueError("Use distinct odd primes")
        n = p*q
        phi = (p-1)*(q-1)
        if not 1 < e < phi or gcd(e,phi) != 1: raise ValueError("Invalid public exponent")
        print("n:", n)
        print("Totient:", phi)
        print("Carmichael:", lcm(p-1,q-1))
        print("d:", pow(e,-1,phi))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
