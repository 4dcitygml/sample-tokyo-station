# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""The one check of a pull request made for a proposal (v3.0.0): its head is the commit the
run on the proposal's issue judged and passed. The pull request is the city's fair copy of
what was settled there; nothing is analysed a second time and nothing is written into its
conversation.

Trusted default-branch job (review-report.yml). Reads GitHub data only. The rule and the
reading of the run's result are the tools' (kit/), at the commit the declaration pins, which
the workflow fetches into .citygml-ci (CITYGML_TOOLS_DIR names another place, for tests).
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(os.environ.get("CITYGML_TOOLS_DIR", ".citygml-ci")) / "kit"))
from interfaces import handover_pull_request as proposal  # noqa: E402
from interfaces import handover_run  # noqa: E402
from issue_stage import issue_intake  # noqa: E402
from shared.gh_client import GitHub  # noqa: E402

PASSED = "The head is the commit the issue's run judged and passed."
NO_ISSUE = "the branch does not name an issue and a commit, as the city's tools name a proposal's branch"


def verdict(repo, pr):
    """None for a pull request that is not made for a proposal (the city's own, opened by
    hand). Otherwise the ci-report's verdict of the contract's check_result form: success
    when the head is the commit the issue's run judged and passed, else failure with why."""
    head = pr["head"]
    fork = (head.get("repo") or {}).get("full_name") != repo
    if not proposal.made_here(head["ref"], fork):
        return None
    number = proposal.issue_of(head["ref"], fork)
    if number is None:
        why = NO_ISSUE
    else:
        # the run's result only: the people's lines would ask who is of the city, which this token need not do
        got = issue_intake.load(GitHub(os.environ["GITHUB_TOKEN"], pause=0), repo, number, decisions=False)
        # an issue that is closed is a proposal that is over: nothing on it passes
        passed = None if got["closed"] else handover_run.passed(got["result"])
        why = proposal.fair_copy(number, head["ref"], fork, head["sha"], passed)
    reason = "current" if why is None else "not-the-fair-copy"
    return {"reason": reason, "conclusion": "success" if why is None else "failure", "external_id": "fair-copy",
            "summary": f"{why or PASSED}\n\nResult: `{reason}`",
            "text": json.dumps({"version": 2, "reason": reason, "report": None}, separators=(",", ":"))}
