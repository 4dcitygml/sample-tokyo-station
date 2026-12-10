# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""Which open pull requests an event has judged (.github/scripts/check_review_report.py named).
No network. Run: python3 -m unittest discover -s .github/tests"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_review_report  # noqa: E402

OPEN = [{"number": 1, "head": {"sha": "a" * 40}}, {"number": 2, "head": {"sha": "b" * 40}}]


class Named(unittest.TestCase):
    def numbers(self, event):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "event.json"
            path.write_text(json.dumps(event), encoding="utf-8")
            with patch.dict(os.environ, {"GITHUB_EVENT_PATH": str(path)}):
                return [pr["number"] for pr in check_review_report.named(OPEN)]

    def test_after_an_analysis_only_the_pull_request_at_its_head(self):
        self.assertEqual(self.numbers({"workflow_run": {"head_sha": "b" * 40}}), [2],
                         "an analysis must have the pull request at its own head judged, and no other")

    def test_after_an_analysis_of_a_head_that_is_gone_none(self):
        self.assertEqual(self.numbers({"workflow_run": {"head_sha": "c" * 40}}), [],
                         "a head no open pull request has must have nothing judged")

    def test_a_push_or_a_manual_run_has_every_open_pull_request_judged(self):
        self.assertEqual(self.numbers({"ref": "refs/heads/main"}), [1, 2],
                         "a push or a manual run must have every open pull request judged")


if __name__ == "__main__":
    unittest.main()
