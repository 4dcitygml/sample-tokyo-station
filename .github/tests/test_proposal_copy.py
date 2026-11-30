# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""The copy check (.github/scripts/proposal_copy.py) with the tools' kit replaced by stand-ins:
no network, no checkout of the tools. Run: python3 -m unittest discover -s .github/tests"""
import os
import sys
import types
import unittest
from pathlib import Path

HEAD = "a" * 40


def _module(name, **attrs):
    mod = types.ModuleType(name)
    mod.__dict__.update(attrs)
    return mod


class Issue:
    """What issue_intake.load gives: the issue's state and the run's result on it."""
    got = {}

    @staticmethod
    def load(github, repo, number, decisions=True):
        return Issue.got


def _fair_copy(number, name, from_a_fork, head, passed):
    return None if passed == head else f"the run on issue #{number} has not judged this commit and passed it"


STUBS = {
    "interfaces": _module("interfaces"),
    "interfaces.handover_pull_request": _module(
        "interfaces.handover_pull_request", made_here=lambda ref, fork: True,
        issue_of=lambda ref, fork: 7, fair_copy=_fair_copy),
    "interfaces.handover_run": _module(
        "interfaces.handover_run", passed=lambda r: r["head"] if r and r["outcome"] == "success" else None),
    "issue_stage": _module("issue_stage"),
    "issue_stage.issue_intake": _module("issue_stage.issue_intake", load=Issue.load),
    "shared": _module("shared"),
    "shared.gh_client": _module("shared.gh_client", GitHub=lambda *a, **k: None),
}
STUBS["interfaces"].handover_pull_request = STUBS["interfaces.handover_pull_request"]
STUBS["interfaces"].handover_run = STUBS["interfaces.handover_run"]
STUBS["issue_stage"].issue_intake = STUBS["issue_stage.issue_intake"]


class Verdict(unittest.TestCase):
    def setUp(self):
        self.saved = {k: sys.modules.get(k) for k in STUBS}
        sys.modules.update(STUBS)
        os.environ["GITHUB_TOKEN"] = "unused"
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
        sys.modules.pop("proposal_copy", None)
        import proposal_copy
        self.verdict = proposal_copy.verdict

    def tearDown(self):
        sys.path.pop(0)
        sys.modules.pop("proposal_copy", None)
        for k, v in self.saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v

    def check(self, closed):
        Issue.got = {"closed": closed, "result": {"head": HEAD, "outcome": "success"}}
        pr = {"head": {"ref": "x", "sha": HEAD, "repo": {"full_name": "o/r"}}}
        return self.verdict("o/r", pr)["conclusion"]

    def test_an_open_issue_whose_run_passed_this_head_passes(self):
        self.assertEqual(self.check(closed=False), "success")

    def test_a_closed_issue_does_not_pass_even_with_a_passed_run(self):
        self.assertEqual(self.check(closed=True), "failure",
                         "a withdrawn (closed) proposal's copy must not pass the check")


if __name__ == "__main__":
    unittest.main()
