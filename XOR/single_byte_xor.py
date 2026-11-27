"""Rank all single-byte XOR candidates by printable English heuristic | GhostParticle404. Educational use."""
def main():
    data=bytes.fromhex(input('Ciphertext hex: '))
    def score(b): return sum(3 if x in b' etaoinETAOIN' else 1 if 32<=x<127 else -8 for x in b)
    candidates=[(k,bytes(x^k for x in data)) for k in range(256)]
    for k,b in sorted(candidates,key=lambda t:score(t[1]),reverse=True)[:10]: print(f'{k:02x}',repr(b))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
