#!/usr/bin/env python3
"""Find least common multiple. Educational use only. Author: GhostParticle404."""
from math import lcm

def main():
    print("LCM CALCULATOR | GhostParticle404")
    try:
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        print("LCM:", lcm(a,b))
    except (ValueError, EOFError) as exc:
        print("Invalid input:", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 130
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
