import unittest
import re
from helpers import run_tool

class TestAES(unittest.TestCase):
    def test_round_trip_and_tampering(self):
        path='symmetric-cryptography/aes_gcm.py'
        result=run_tool(path,'encrypt','','hello')
        self.assertEqual(result.returncode,0,result.stderr)
        key=re.search(r'Key hex \(keep secret\): ([0-9a-f]+)',result.stdout).group(1)
        nonce=re.search(r'Nonce hex: ([0-9a-f]+)',result.stdout).group(1)
        ct=re.search(r'Ciphertext \+ tag hex: ([0-9a-f]+)',result.stdout).group(1)
        recovered=run_tool(path,'decrypt',key,nonce,ct)
        self.assertEqual(recovered.returncode,0,recovered.stderr)
        self.assertIn("Plaintext bytes: b'hello'",recovered.stdout)
        modified=bytearray.fromhex(ct)
        modified[0]^=1
        rejected=run_tool(path,'decrypt',key,nonce,modified.hex())
        self.assertEqual(rejected.returncode,0,rejected.stderr)
        self.assertIn('Authentication failed',rejected.stdout)
        self.assertNotIn('Plaintext bytes:',rejected.stdout)
