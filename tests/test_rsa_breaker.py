import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_rsa_breaker_1(self):
        result = run_tool('RSA/rsa-breaker/rsa_breaker.py', *[1, 31243, 0])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Euler's totient: 30888", result.stdout)

    def test_rsa_breaker_2(self):
        result = run_tool('RSA/rsa-breaker/rsa_breaker.py', *[2, 157, 199, 0])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Carmichael's function: 5148", result.stdout)

    def test_rsa_breaker_3(self):
        result = run_tool('RSA/rsa-breaker/rsa_breaker.py', *[2, 21, 29, 0])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('21 is not prime', result.stdout)

    def test_rsa_breaker_4(self):
        result = run_tool('RSA/rsa-breaker/rsa_breaker.py', *[2, 53, 53, 0])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('prime factors must be distinct', result.stdout)

    def test_rsa_breaker_5(self):
        result = run_tool('RSA/rsa-breaker/rsa_breaker.py', *[1, 60, 0])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Could not recover two distinct primes', result.stdout)

