import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_shared_prime_detector_1(self):
        result = run_tool('RSA/factorization/shared_prime_detector.py', *[143, 187])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Shared factor and cofactors: 11 13 17', result.stdout)

    def test_factor_algorithms(self):
        import ast
        for name,n in [('fermat_factorization',10403),('pollard_rho',8051),('pollard_p_minus_1',299)]:
            with self.subTest(algorithm=name):
                result=run_tool('RSA/factorization/'+name+'.py',n)
                self.assertEqual(result.returncode,0,result.stderr)
                a,b=ast.literal_eval(result.stdout.split('Factors or None: ')[1].strip())
                self.assertGreater(min(a,b),1)
                self.assertEqual(a*b,n)
