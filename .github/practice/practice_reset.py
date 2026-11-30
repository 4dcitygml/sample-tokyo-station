# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""The practice reset's reading of the city (manual-reset.yml; practice cities only).

    python3 .github/practice/practice_reset.py dirs    the data directories, one per line
    python3 .github/practice/practice_reset.py close   after the reset is merged: close the open
                                                       pull requests that change nothing but them;
                                                       for a proposal's, say so on its issue

Runs from a checkout of main. PR code is neither checked out nor executed.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import github_api as gh  # noqa: E402
import texts  # noqa: E402


# The branch of a pull request made for a proposal: intake/<issue>-<first ten characters of the
# commit>, in this repository (handover_pull_request.branch of the tools; a tools test holds the two together).
PROPOSAL = re.compile(r"intake/(\d+)-[0-9a-f]{10}")
# The line by which such a pull request is tied to its issue (handover_pull_request.closes_line; the same test).
CLOSES = re.compile(r"^Closes #(\d+)\s*$", re.M)


def data_dirs():
    """data_dirs in 4dcitygml.json, plus provenance/ (the repository scope gate counts both as
    data); none when the city declares no data_dirs."""
    config = json.loads(Path("4dcitygml.json").read_text(encoding="utf-8"))
    dirs = [d.strip("/") for d in config.get("data_dirs") or [] if isinstance(d, str) and d.strip("/")]
    return list(dict.fromkeys(dirs + ["provenance"])) if dirs else []


def close(repo, dirs):
    """Close every open PR whose files (old names of renames included) all lie in `dirs`: the
    merged reset replaced exactly those files. A pull request made for a proposal (its branch and
    its closing line name the same issue) first has its issue noted in the city's language and
    closed as not planned, then is closed itself: the proposer reads there, and the proposal is
    over in that form. A failed note stops the run with the pull request still open. A pull request's own
    conversation is locked to the city's people; nothing is written there."""
    note = texts.language(gh.city_language(repo))["reset_closed"]
    for pr in gh.pages(f"/repos/{repo}/pulls?state=open"):
        number = pr["number"]
        paths = [p for f in gh.pages(f"/repos/{repo}/pulls/{number}/files")
                 for p in (f["filename"], f.get("previous_filename")) if p]
        if not all(any(p.startswith(d + "/") for d in dirs) for p in paths):
            print(f"kept PR #{number}: it changes files outside the data directories")
            continue
        made = PROPOSAL.fullmatch(pr["head"]["ref"]) if (pr["head"].get("repo") or {}).get("full_name") == repo else None
        issue = int(made.group(1)) if made and made.group(1) in CLOSES.findall(pr.get("body") or "") else None   # the branch and the closing line name one issue
        if issue:
            # the proposer reads on the issue: it is told before the pull request is closed, so that a
            # failure here leaves the pull request open and a re-run finds it again
            try:
                gh.checked(f"/repos/{repo}/issues/{issue}/comments", "POST", {"body": note})
                gh.checked(f"/repos/{repo}/issues/{issue}", "PATCH", {"state": "closed", "state_reason": "not_planned"})
            except RuntimeError as error:
                print(f"::error::PR #{number} is kept open: its issue #{issue} could not be noted and closed ({error})")
                raise
            print(f"noted and closed issue #{issue}")
        gh.checked(f"/repos/{repo}/pulls/{number}", "PATCH", {"state": "closed"})
        print(f"closed PR #{number}")


def run():
    dirs = data_dirs()
    if sys.argv[1] == "dirs":
        sys.stdout.write("".join(d + "\n" for d in dirs))
    elif dirs:
        close(os.environ["GITHUB_REPOSITORY"], dirs)


if __name__ == "__main__":
    run()
