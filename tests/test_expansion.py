import unittest,sys,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for folder in ('number-theory','RSA/factorization','classical-ciphers'):
    sys.path.insert(0,str(root/folder))
from extended_euclidean import egcd
from chinese_remainder import crt
from classical_cipher import transform
import fermat_factorization,pollard_rho,pollard_p_minus_1
class TestTools(unittest.TestCase):
    def test_egcd(self):
        for a,b in [(240,46),(-7,12),(0,0)]:
            g,x,y=egcd(a,b); self.assertEqual(g,math.gcd(a,b)); self.assertEqual(a*x+b*y,g)
    def test_crt(self): self.assertEqual(crt([2,3,2],[3,5,7]),(23,105))
    def test_crt_invalid(self):
        with self.assertRaises(ValueError): crt([1,2],[4,6])
    def test_factors(self):
        for module,n in [(fermat_factorization,10403),(pollard_rho,8051),(pollard_p_minus_1,299)]:
            p,q=module.factor(n); self.assertEqual(p*q,n); self.assertGreater(min(p,q),1)
    def test_cipher(self):
        for mode,key in [('caesar','3'),('rot13',''),('atbash',''),('vigenere','KEY')]:
            self.assertEqual(transform(transform('Hello, world!',mode,key),mode,key,True),'Hello, world!')
if __name__=='__main__': unittest.main()
