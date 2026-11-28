import unittest
from helpers import run_tool


class TestDiffieHellman(unittest.TestCase):
    def check(self, inputs, expected):
        result = run_tool('Diffie-Hellman/dh_exchange.py', *inputs)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(expected, result.stdout)

    def test_alice_public(self):
        self.check([1, 29, 5, 12], '[+] A = 7')

    def test_bob_public(self):
        self.check([2, 29, 5, 17], '[+] B = 9')

    def test_alice_shared(self):
        self.check([3, 29, 9, 12], '[+] Alice shared key = 24')

    def test_bob_shared(self):
        self.check([4, 29, 7, 17], '[+] Bob shared key = 24')

    def test_complete(self):
        self.check([5, 29, 5, 12, 17], 'Shared keys match: True')

    def test_original_example(self):
        self.check([5, 23, 5, 6, 15], '[+] Bob shared key = 2')

    def test_invalid_parameters(self):
        for inputs in ([1, 28, 5, 12], [1, 29, 1, 12], [3, 29, 0, 12], [2, 29, 5, 0]):
            with self.subTest(inputs=inputs):
                result = run_tool('Diffie-Hellman/dh_exchange.py', *inputs)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('Stopped:', result.stdout)

    def test_exit(self):
        self.check([6], 'Select an option:')
