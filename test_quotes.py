from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class QuoteTests(unittest.TestCase):
    def pick(self, content=None):
        with tempfile.TemporaryDirectory() as folder:
            cmd = [sys.executable, str(ROOT / 'get-quote.py')]
            if content is not None:
                cmd.append('sample.txt')
                Path(folder, 'sample.txt').write_bytes(content)
            return subprocess.run(cmd, cwd=folder, capture_output=True,
                                  encoding='utf-8', timeout=5)

    def test_default_works_from_another_folder(self):
        result = self.pick()
        self.assertEqual(result.returncode, 0)
        self.assertIn(result.stdout.strip(), (ROOT / 'quotes.txt').read_text(
            encoding='utf-8').splitlines())

    def test_unicode_and_blanks(self):
        result = self.pick('\ufeff\n  café  \r\n   '.encode())
        self.assertEqual(result.stdout, 'café\n')

    def test_blank_file(self):
        result = self.pick(b' \n')
        self.assertEqual(result.returncode, 1)
        self.assertIn('No quotes', result.stderr)

    def test_invalid_encoding(self):
        result = self.pick(b'\xff')
        self.assertEqual(result.returncode, 1)
        self.assertIn('Cannot read', result.stderr)
