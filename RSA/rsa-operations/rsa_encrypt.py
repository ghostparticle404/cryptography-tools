#!/usr/bin/env python3
"""Encrypt an integer with textbook RSA. Educational use only. Author: GhostParticle404."""


def main():
    print("RSA ENCRYPT | GhostParticle404")
    try:
        m = int(input("Enter m: "))
        e = int(input("Enter e: "))
        n = int(input("Enter n: "))
        if n < 2 or e < 1 or not 0 <= m < n: raise ValueError("Invalid RSA inputs")
        print("Ciphertext:", pow(m,e,n))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
