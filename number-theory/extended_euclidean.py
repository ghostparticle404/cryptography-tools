"""Find gcd and Bezout coefficients | GhostParticle404. Educational use."""
def egcd(a,b):
    if b == 0: return abs(a), (1 if a >= 0 else -1), 0
    g,x,y = egcd(b,a%b)
    return g,y,x-(a//b)*y

def main():
    a,b = int(input('a: ')),int(input('b: '))
    g,x,y=egcd(a,b)
    print(f'gcd={g}, x={x}, y={y}; verification={a*x+b*y}')

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
