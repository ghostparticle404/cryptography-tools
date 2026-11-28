import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_prime_checker_1(self):
        result = run_tool('number-theory/prime_checker.py', *[157])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Prime: True', result.stdout)

    def test_prime_checker_2(self):
        result = run_tool('number-theory/prime_checker.py', *[21])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Prime: False', result.stdout)

    def test_prime_factorization_3(self):
        result = run_tool('number-theory/prime_factorization.py', *[60])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('{2: 2, 3: 1, 5: 1}', result.stdout)

    def test_gcd_calculator_4(self):
        result = run_tool('number-theory/gcd_calculator.py', *[21, 35])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('GCD: 7', result.stdout)

    def test_lcm_calculator_5(self):
        result = run_tool('number-theory/lcm_calculator.py', *[156, 198])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('LCM: 5148', result.stdout)

    def test_modulo_calculator_6(self):
        result = run_tool('number-theory/modulo_calculator.py', *[47, 6])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Remainder: 5', result.stdout)

    def test_totient_calculator_7(self):
        result = run_tool('number-theory/totient_calculator.py', *[143])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Totient: 120', result.stdout)

    def test_carmichael_calculator_8(self):
        result = run_tool('number-theory/carmichael_calculator.py', *[143])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Carmichael: 60', result.stdout)

    def test_modular_inverse_9(self):
        result = run_tool('number-theory/modular_inverse.py', *[7, 120])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Inverse: 103', result.stdout)

    def test_modular_exponentiation_10(self):
        result = run_tool('number-theory/modular_exponentiation.py', *[13, 163, 31243])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Result: 16341', result.stdout)

    def test_extended_euclidean_11(self):
        result = run_tool('number-theory/extended_euclidean.py', *[240, 46])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('verification=2', result.stdout)

    def test_chinese_remainder_12(self):
        result = run_tool('number-theory/chinese_remainder.py', *['2 3 2', '3 5 7'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('(23, 105)', result.stdout)

    def test_integer_root_13(self):
        result = run_tool('number-theory/integer_root.py', *[125, 3])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('(5, True)', result.stdout)

    def test_integer_root_14(self):
        result = run_tool('number-theory/integer_root.py', *[126, 3])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('(5, False)', result.stdout)

