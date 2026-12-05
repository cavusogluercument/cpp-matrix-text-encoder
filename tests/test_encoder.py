
import math
import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

EXECUTABLE = ROOT / (
    "text_encoder.exe" if os.name == "nt"
    else "text_encoder"
)


class TestMatrixTextEncoder(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        if not EXECUTABLE.is_file():
            raise FileNotFoundError(
                "Executable not found. Build the project first."
            )

    def run_encoder(self, text):
        with tempfile.TemporaryDirectory() as directory:
            input_file = Path(directory) / "input.txt"
            input_file.write_text(text, encoding="utf-8")

            return subprocess.run(
                [str(EXECUTABLE), str(input_file)],
                capture_output=True,
                text=True,
                cwd=ROOT,
                timeout=10
            )

    def validate_matrix(self, text, expected):
        result = self.run_encoder(text)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            f"Processed text: {expected}\n",
            result.stdout
        )
        self.assertIn(
            f"Text length: {len(expected)}\n",
            result.stdout
        )

        if not expected:
            self.assertIn("Rows: 0\n", result.stdout)
            self.assertIn("Columns: 0\n", result.stdout)
            self.assertIn("Input text is empty.", result.stdout)
            return

        rows = math.isqrt(len(expected))
        columns = math.ceil(math.sqrt(len(expected)))

        if rows * columns < len(expected):
            rows += 1

        self.assertIn(f"Rows: {rows}\n", result.stdout)
        self.assertIn(f"Columns: {columns}\n", result.stdout)

        matrix = result.stdout.split(
            "Generated matrix:\n", 1
        )[1].splitlines()

        self.assertEqual(len(matrix), rows)

        for row in matrix:
            self.assertEqual(len(row), columns)

        reconstructed = "".join(matrix)

        self.assertEqual(
            reconstructed,
            expected.ljust(rows * columns)
        )

    def test_01_basic_text(self):
        self.validate_matrix("Hello World", "HelloWorld")

    def test_02_single_character(self):
        self.validate_matrix("A", "A")

    def test_03_two_characters(self):
        self.validate_matrix("AB", "AB")

    def test_04_perfect_square(self):
        self.validate_matrix("ABCDEFGHI", "ABCDEFGHI")

    def test_05_non_perfect_square(self):
        self.validate_matrix("ABCDEFG", "ABCDEFG")

    def test_06_capacity_adjustment(self):
        self.validate_matrix("ABCDEFGHIJKLM", "ABCDEFGHIJKLM")

    def test_07_empty_input(self):
        self.validate_matrix("", "")

    def test_08_whitespace_only(self):
        self.validate_matrix("   \t\n  ", "")

    def test_09_multiple_spaces(self):
        self.validate_matrix("A  B   C", "ABC")

    def test_10_multiline_input(self):
        self.validate_matrix("Hello\nWorld", "HelloWorld")

    def test_11_tab_characters(self):
        self.validate_matrix("A\tB\tC", "ABC")

    def test_12_numeric_input(self):
        self.validate_matrix("123 456 789", "123456789")

    def test_13_special_characters(self):
        self.validate_matrix("A! B? C#", "A!B?C#")

    def test_14_large_input(self):
        text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 100
        self.validate_matrix(text, text)

    def test_15_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            missing_file = Path(directory) / "missing.txt"

            result = subprocess.run(
                [str(EXECUTABLE), str(missing_file)],
                capture_output=True,
                text=True,
                cwd=ROOT,
                timeout=10
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn(
                "Unable to open input file",
                result.stderr
            )

    def test_16_invalid_arguments(self):
        result = subprocess.run(
            [str(EXECUTABLE), "first.txt", "second.txt"],
            capture_output=True,
            text=True,
            cwd=ROOT,
            timeout=10
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Usage:", result.stderr)

    def test_17_default_input_file(self):
        result = subprocess.run(
            [str(EXECUTABLE)],
            capture_output=True,
            text=True,
            cwd=ROOT,
            timeout=10
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "Processed text: HelloWorld",
            result.stdout
        )

    def test_18_character_preservation(self):
        for length in range(1, 101):
            with self.subTest(length=length):
                text = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 4)[:length]
                self.validate_matrix(text, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
