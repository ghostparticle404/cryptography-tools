#!/usr/bin/env python3
"""Find remainder. Educational use only. Author: GhostParticle404."""


def main():
    print("MODULO CALCULATOR | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        n = int(input("Enter n: "))
        if n < 1: raise ValueError("Modulus must be positive")
        print("Remainder:", a % n)
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
