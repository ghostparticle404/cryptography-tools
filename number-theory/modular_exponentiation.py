#!/usr/bin/env python3
"""Compute modular power. Educational use only. Author: GhostParticle404."""


def main():
    print("MODULAR EXPONENTIATION | GhostParticle404")
    try:
        base = int(input("Enter base: "))
        exponent = int(input("Enter exponent: "))
        modulus = int(input("Enter modulus: "))
        if modulus < 1 or exponent < 0: raise ValueError("Use positive modulus and nonnegative exponent")
        print("Result:", pow(base,exponent,modulus))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
