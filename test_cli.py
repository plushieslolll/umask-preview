import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('umask-preview.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_help(self):
        for flag in ("-h", "--help"):
            with self.subTest(flag=flag):
                result = subprocess.run(
                    [sys.executable, SCRIPT, flag], input="invalid input",
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(f"Usage: python3 {SCRIPT.name}", result.stdout)
                self.assertIn("Example:", result.stdout)
                self.assertEqual(result.stderr, "")

    def test_input_boundaries(self):
        self.check(['027', '0640'], '', 'custom 0640 rw-r-----')
        self.check(['077', '755'], '', 'custom 0700 rwx------')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['022', '999']], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '027', '0666']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'kind': 'custom',
          'requested': '0666',
          'mode': '0640',
          'permissions': 'rw-r-----'}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['0022'], '', 'file 0644 rw-r--r--\ndirectory 0755 rwxr-xr-x')
        self.check(['099'], '', None)

if __name__ == '__main__':
    unittest.main()
