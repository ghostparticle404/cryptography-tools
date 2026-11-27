"""Find floor integer root and exactness | GhostParticle404. Educational use."""
from sympy import integer_nthroot

def main():
    n,k=int(input('Nonnegative integer: ')),int(input('Root degree: '))
    if n<0 or k<1: raise ValueError('Require n >= 0 and degree >= 1')
    print('Root, exact:',integer_nthroot(n,k))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, ArithmeticError, KeyboardInterrupt, EOFError) as exc:
        print("Stopped:", exc)
