import os
import tempfile
import unittest
from unittest import mock

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts")))
import audit_secrets  # noqa: E402


class TestAuditSecrets(unittest.TestCase):
    def test_clean_skills_directory_passes(self):
        self.assertEqual(audit_secrets.scan(), 0)

    def test_detects_leaked_mongo_uri(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = os.path.join(tmpdir, "SKILL.md")
            with open(sample, "w", encoding="utf-8") as handle:
                prefix = "mongodb://"
                creds = "testuser:testpass@"
                handle.write(f"CONN={prefix}{creds}example.org:27017/app\n")
            with mock.patch.object(audit_secrets, "SKILLS_DIR", tmpdir):
                self.assertEqual(audit_secrets.scan(), 1)

    def test_detects_aws_key_pattern(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = os.path.join(tmpdir, "config.py")
            with open(sample, "w", encoding="utf-8") as handle:
                key_prefix = "AKIA"
                key_body = "0123456789ABCDEF"
                handle.write(f"AWS_KEY = '{key_prefix}{key_body}'\n")
            with mock.patch.object(audit_secrets, "SKILLS_DIR", tmpdir):
                self.assertEqual(audit_secrets.scan(), 1)


if __name__ == "__main__":
    unittest.main()
