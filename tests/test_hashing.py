import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_hash_calculator_1(self):
        result = run_tool('hashing/hash_calculator.py', *['sha256', 'text', 'abc', ''])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad', result.stdout)

    def test_hash_calculator_2(self):
        result = run_tool('hashing/hash_calculator.py', *['sha256', 'text', 'abc', '0000000000000000000000000000000000000000000000000000000000000000'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Match: False', result.stdout)

