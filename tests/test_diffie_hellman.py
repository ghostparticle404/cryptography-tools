import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_dh_exchange_1(self):
        result = run_tool('Diffie-Hellman/dh_exchange.py', *[23, 5, 6, 15])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Shared values: 2 2', result.stdout)

