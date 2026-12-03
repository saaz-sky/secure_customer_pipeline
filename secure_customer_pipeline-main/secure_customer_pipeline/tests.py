import tempfile
import unittest
from pathlib import Path

from pipeline_core import (
    DataPipelineError, validate_record, safe_output_path, sha256_file
)


class PipelineTests(unittest.TestCase):
    def test_valid_record(self):
        result = validate_record({
            "cid": " c101 ", "email": "USER@Example.com",
            "pin": "201310", "spend": "250.50"
        })
        self.assertEqual(result["cid"], "C101")
        self.assertEqual(result["email"], "user@example.com")
        self.assertEqual(result["spend"], 250.50)

    def test_invalid_cid(self):
        with self.assertRaises(DataPipelineError):
            validate_record({"cid": "101", "email": "a@b.com", "pin": "123456", "spend": 0})

    def test_invalid_email(self):
        with self.assertRaises(DataPipelineError):
            validate_record({"cid": "C101", "email": "bad-email", "pin": "123456", "spend": 0})

    def test_invalid_pin(self):
        with self.assertRaises(DataPipelineError):
            validate_record({"cid": "C101", "email": "a@b.com", "pin": "12A456", "spend": 0})

    def test_negative_spend(self):
        with self.assertRaises(DataPipelineError):
            validate_record({"cid": "C101", "email": "a@b.com", "pin": "123456", "spend": -1})

    def test_path_traversal_blocked(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp) / "output"
            base.mkdir()
            with self.assertRaises(ValueError):
                safe_output_path("../outside.txt", base)

    def test_sha256_streaming(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.bin"
            path.write_bytes(b"sample data")
            self.assertEqual(len(sha256_file(path, chunk_size=3)), 64)

    def test_empty_file_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "empty.bin"
            path.write_bytes(b"")
            self.assertEqual(len(sha256_file(path)), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)
