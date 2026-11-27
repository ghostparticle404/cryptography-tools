#!/usr/bin/env python3

"""
RSA Breaker
Author: GhostParticle404

Attempts to recover the prime factors of an RSA modulus.
Designed for educational purposes and CTF challenges.
"""

from sympy import factorint, isprime
from math import lcm
from time import perf_counter


def main():
    print("=" * 60)
    print("RSA BREAKER | GhostParticle404")
    print("=" * 60)

    try:
        n = int(input("\nEnter RSA modulus (n): "))

        if n < 2:
            print("[-] Invalid modulus.")
            return

        print(f"[+] Decimal digits: {len(str(n))}")
        print(f"[+] Bit length: {n.bit_length()}")
        print("\n[*] Attempting factorization...")

        start = perf_counter()
        factors = factorint(n, limit=1000000)
        elapsed = perf_counter() - start

        print(f"\n[+] Factors: {factors}")
        print(f"[+] Elapsed time: {elapsed:.6f} seconds")

        if (
            len(factors) != 2
            or any(v != 1 for v in factors.values())
            or not all(isprime(k) for k in factors)
        ):
            print("[-] Could not recover two distinct primes.")
            return

        p, q = sorted(int(k) for k in factors)

        print("\n" + "=" * 60)
        print("RESULTS")
        print("=" * 60)

        print(f"[+] n = {n}")
        print(f"[+] p = {p}")
        print(f"[+] q = {q}")
        print(f"[+] p * q == n: {p * q == n}")
        print(f"[+] Euler's totient: {(p - 1) * (q - 1)}")
        print(f"[+] Carmichael's function: {lcm(p - 1, q - 1)}")

        print("\n[+] Factorization complete.")

    except ValueError:
        print("[-] Please enter a valid integer.")

    except KeyboardInterrupt:
        print("\n[-] Factorization cancelled.")


if __name__ == "__main__":
    main()
