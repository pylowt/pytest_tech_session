"""Exercise 4: replace manual isolation and capture with pytest fixtures."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from workshop import announce_total, save_receipt


class TestReceipt(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary_directory.cleanup)
        self.output_dir = Path(self.temporary_directory.name) / "reports"

    def test_configured_currency(self):
        with patch.dict("os.environ", {"CURRENCY": "EUR"}):
            path = save_receipt(self.output_dir, 550)

        self.assertTrue(path.is_file())
        self.assertEqual(path.parent, self.output_dir)
        self.assertEqual(
            path.read_text(encoding="utf-8"), "EUR 550p\n"
        )

    def test_default_currency(self):
        with patch.dict("os.environ", {}, clear=True):
            path = save_receipt(self.output_dir, 550)

        self.assertEqual(
            path.read_text(encoding="utf-8"), "GBP 550p\n"
        )

    def test_logs_receipt_creation(self):
        with self.assertLogs("workshop", level="INFO") as captured:
            save_receipt(self.output_dir, 550)

        self.assertEqual(
            captured.output, ["INFO:workshop:Receipt saved"]
        )

    def test_announces_total(self):
        output = io.StringIO()
        with redirect_stdout(output):
            announce_total(550)

        self.assertEqual(output.getvalue(), "Total: 550p\n")
