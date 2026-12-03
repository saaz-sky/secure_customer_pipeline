
import unittest
import tempfile
from pathlib import Path

from pipeline_core.validation import validate_record, DataPipelineError
from pipeline_core.security import safe_output_path, sha256_file


class TestCustomerPipeline(unittest.TestCase):

    def test_valid_record(self):
        record = {
            "cid": "C101",
            "email": "user@example.com",
            "pin": "201310",
            "spend": "250.50"
        }
        result = validate_record(record)
        self.assertEqual(result["cid"], "C101")

    def test_invalid_cid(self):
        record = {
            "cid": "101",
            "email": "user@example.com",
            "pin": "201310",
            "spend": "250"
        }
        with self.assertRaises(DataPipelineError):
            validate_record(record)

    def test_invalid_email(self):
        record = {
            "cid": "C101",
            "email": "wrongemail",
            "pin": "201310",
            "spend": "250"
        }
        with self.assertRaises(DataPipelineError):
            validate_record(record)

    def test_invalid_pin(self):
        record = {
            "cid": "C101",
            "email": "user@example.com",
            "pin": "20A310",
            "spend": "250"
        }
        with self.assertRaises(DataPipelineError):
            validate_record(record)

    def test_negative_spend(self):
        record = {
            "cid": "C101",
            "email": "user@example.com",
            "pin": "201310",
            "spend": "-150"
        }
        with self.assertRaises(DataPipelineError):
            validate_record(record)

    def test_path_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                safe_output_path(temp, "../outside.txt")

    def test_streaming_hash(self):
        with tempfile.NamedTemporaryFile(delete=False) as temp:
            temp.write(b"customer data")
            filename = temp.name

        try:
            result = sha256_file(filename)
            self.assertEqual(len(result), 64)
        finally:
            Path(filename).unlink()

    def test_empty_file_hash(self):
        with tempfile.NamedTemporaryFile(delete=False) as temp:
            filename = temp.name

        try:
            result = sha256_file(filename)
            self.assertEqual(
                result,
                "e3b0c44298fc1c149afbf4c8996fb924"
                "27ae41e4649b934ca495991b7852b855"
            )
        finally:
            Path(filename).unlink()


if __name__ == "__main__":
    unittest.main()
