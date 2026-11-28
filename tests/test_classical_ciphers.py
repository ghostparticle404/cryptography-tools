import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_classical_cipher_1(self):
        result = run_tool('classical-ciphers/classical_cipher.py', *['caesar', 'ABC', 3, 'n'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('DEF', result.stdout)

    def test_classical_cipher_2(self):
        result = run_tool('classical-ciphers/classical_cipher.py', *['rot13', 'HELLO', 'n'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('URYYB', result.stdout)

    def test_classical_cipher_3(self):
        result = run_tool('classical-ciphers/classical_cipher.py', *['atbash', 'HELLO', 'n'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('SVOOL', result.stdout)

    def test_classical_cipher_4(self):
        result = run_tool('classical-ciphers/classical_cipher.py', *['vigenere', 'ATTACKATDAWN', 'LEMON', 'n'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('LXFOPVEFRNHR', result.stdout)

    def test_classical_cipher_5(self):
        result = run_tool('classical-ciphers/classical_cipher.py', *['vigenere', 'LXFOPVEFRNHR', 'LEMON', 'y'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('ATTACKATDAWN', result.stdout)

