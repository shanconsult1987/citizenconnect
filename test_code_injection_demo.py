import subprocess
import sys
import unittest
from pathlib import Path


DEMO = Path(__file__).with_name("code_injection_demo.py")


class CodeInjectionDemoTests(unittest.TestCase):
    def run_demo(self, *args, source):
        return subprocess.run(
            [sys.executable, str(DEMO), *args],
            input=source,
            capture_output=True,
            text=True,
            timeout=5,
        )

    def test_requires_explicit_opt_in(self):
        result = self.run_demo(source='print("EXECUTED")\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("explicit opt-in is required", result.stderr)
        self.assertNotIn("EXECUTED", result.stdout)

    def test_opt_in_executes_python_statements(self):
        result = self.run_demo(
            "--unsafe-demo", source='value = 6 * 7; print(value)\n'
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("WARNING:", result.stdout)
        self.assertTrue(result.stdout.endswith("42\n"))

    def test_execution_errors_are_visible(self):
        result = self.run_demo(
            "--unsafe-demo", source='raise ValueError("training error")\n'
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ValueError: training error", result.stderr)


if __name__ == "__main__":
    unittest.main()
