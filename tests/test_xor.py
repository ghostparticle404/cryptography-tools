import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_xor_bytes_1(self):
        result = run_tool('XOR/xor_bytes.py', *['4142', '01'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4043', result.stdout)

    def test_xor_bytes_2(self):
        result = run_tool('XOR/xor_bytes.py', *['4043', '01'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

    def test_single_byte_xor_3(self):
        result = run_tool('XOR/single_byte_xor.py', *['29242d2d2e'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("41 b'hello'", result.stdout)

