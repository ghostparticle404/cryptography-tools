import unittest
from helpers import run_tool

class TestTools(unittest.TestCase):
    def test_converter_1(self):
        result = run_tool('encoding/converter.py', *['text', 'AB'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

    def test_converter_2(self):
        result = run_tool('encoding/converter.py', *['hex', '4142'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

    def test_converter_3(self):
        result = run_tool('encoding/converter.py', *['base64', 'QUI='])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

    def test_converter_4(self):
        result = run_tool('encoding/converter.py', *['binary', '01000001 01000010'])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

    def test_converter_5(self):
        result = run_tool('encoding/converter.py', *['integer', 16706])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Hex: 4142', result.stdout)

