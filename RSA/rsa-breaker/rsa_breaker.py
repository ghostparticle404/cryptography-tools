
#!/usr/bin/env python3

"""
RSA Breaker
Author: GhostParticle404
Version: 1.1

An educational RSA modulus factorization and analysis tool.

Mode 1: Recover prime factors from a known modulus.
Mode 2: Calculate RSA parameters from known prime factors.

Designed for mathematical experimentation, cybersecurity
education, authorized security research, and CTF challenges.
"""

from sympy import factorint, isprime
from math import lcm
from time import perf_counter


def display_banner():
    """Display the program title and version."""

    print("=" * 60)
    print("RSA BREAKER | GhostParticle404")
    print("Version 1.1")
    print("=" * 60)


def display_results(n, p, q):
    """Calculate and display RSA mathematical parameters."""

    phi = (p - 1) * (q - 1)
    lam = lcm(p - 1, q - 1)

    print("\n" + "=" * 60)
    print("RSA ANALYSIS RESULTS")
    print("=" * 60)

    print("\nMODULUS INFORMATION")
    print(f"[+] n = {n}")
    print(f"[+] Decimal digits: {len(str(n))}")
    print(f"[+] Bit length: {n.bit_length()} bits")

    print("\nPRIME FACTORS")
    print(f"[+] p = {p}")
    print(f"[+] q = {q}")

    print("\nVERIFICATION")
    print(f"[+] p is prime: {isprime(p)}")
    print(f"[+] q is prime: {isprime(q)}")
    print(f"[+] Distinct primes: {p != q}")
    print(f"[+] p * q == n: {p * q == n}")

    print("\nMATHEMATICAL PARAMETERS")
    print(f"[+] Euler's totient: {phi}")
    print(f"[+] Carmichael's function: {lam}")

    print("\n" + "=" * 60)
    print("RSA ANALYSIS COMPLETE")
    print("=" * 60)


def analyze_modulus():
    """Attempt to recover p and q from a known modulus."""

    n = int(input("\nEnter RSA modulus (n): "))

    if n < 2:
        print("[-] Modulus must be greater than 1.")
        return

    print(f"\n[+] Decimal digits: {len(str(n))}")
    print(f"[+] Bit length: {n.bit_length()} bits")

    print("\n[*] Attempting integer factorization...")
    print("[*] Large moduli may take considerable time.")
    print("[*] Press Ctrl+C to cancel.")

    start = perf_counter()

    factors = factorint(n, limit=1000000)

    elapsed = perf_counter() - start

    print(f"\n[+] Factors returned: {factors}")
    print(f"[+] Elapsed time: {elapsed:.6f} seconds")

    if (
        len(factors) != 2
        or any(v != 1 for v in factors.values())
        or not all(isprime(k) for k in factors)
    ):
        print("\n[-] Could not recover two distinct primes.")
        print("[*] The modulus may not be a two-prime")
        print("    RSA modulus, or factorization may")
        print("    be incomplete.")
        return

    p, q = sorted(int(k) for k in factors)

    if p * q != n:
        print("[-] Factorization verification failed.")
        return

    display_results(n, p, q)


def analyze_known_primes():
    """Calculate RSA parameters from known prime factors."""

    p = int(input("\nEnter first prime (p): "))
    q = int(input("Enter second prime (q): "))

    if p < 2 or q < 2:
        print("[-] Both numbers must be greater than 1.")
        return

    if not isprime(p):
        print(f"[-] {p} is not prime.")
        return

    if not isprime(q):
        print(f"[-] {q} is not prime.")
        return

    if p == q:
        print("[-] The prime factors must be distinct.")
        return

    p, q = sorted((p, q))

    print("\n[+] Both prime factors validated.")
    print("[*] Calculating RSA parameters...")

    n = p * q

    display_results(n, p, q)


def main():
    """Display the interactive program menu."""

    display_banner()

    try:
        while True:

            print("\nWhat information do you have?")
            print()
            print("[1] RSA modulus (n)")
            print("[2] Prime factors (p and q)")
            print("[0] Exit")

            choice = input("\nSelect an option: ").strip()

            if choice == "1":
                analyze_modulus()

            elif choice == "2":
                analyze_known_primes()

            elif choice == "0":
                print("\nExiting RSA Breaker.")
                break

            else:
                print("[-] Please select 1, 2, or 0.")

    except ValueError:
        print("\n[-] Please enter valid integers.")

    except (KeyboardInterrupt, EOFError):
        print("\n[-] Operation cancelled.")


if __name__ == "__main__":
    main()
