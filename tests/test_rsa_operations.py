import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_rsa_key_generator_1(self):
        result = run_tool('RSA/rsa-operations/rsa_key_generator.py', *[53, 61, 17])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('d: 2753', result.stdout)

    def test_rsa_encrypt_2(self):
        result = run_tool('RSA/rsa-operations/rsa_encrypt.py', *[65, 17, 3233])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Ciphertext: 2790', result.stdout)

    def test_rsa_decrypt_3(self):
        result = run_tool('RSA/rsa-operations/rsa_decrypt.py', *[2790, 2753, 3233])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Plaintext integer: 65', result.stdout)

