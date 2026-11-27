#!/usr/bin/env python3
"""Decrypt an integer with textbook RSA. Educational use only. Author: GhostParticle404."""


def main():
    print("RSA DECRYPT | GhostParticle404")
    try:
        c = int(input("Enter c: "))
        d = int(input("Enter d: "))
        n = int(input("Enter n: "))
        if n < 2 or d < 1 or not 0 <= c < n: raise ValueError("Invalid RSA inputs")
        print("Plaintext integer:", pow(c,d,n))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
