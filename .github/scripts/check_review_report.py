# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""Trusted default-branch job. Reads GitHub data only; never executes PR code."""
import os

import github_api as gh
import texts
from operator_explanation import check_result, currency, details_of, read_check

# A pull request that changes CI (anything under .github/, the tools pin included) runs its
# own analysis workflow, so a green analysis proves nothing about it. It needs the
# maintainer's `tooling` label, set after reading the change, before the report can count.
WORKFLOW_LABEL = "tooling"
# The ci-report title of a current report, by its state; workflow-change has its own; any
# other reason is "waiting".
TITLES = {"pass": "check_current", "fix": "check_fix", "system": "check_system"}


# GitHub lists at most this many files of a pull request, whatever its size.
FILES_LISTED_AT_MOST = 3000
# The branch of a pull request made for a proposal begins so (handover_pull_request.PREFIX of the
# tools; a tools test holds the two together).
PROPOSAL_PREFIX = "intake/"


def changes_workflows(repo, pr):
    """Whether the pull request changes anything under .github/ and no label vouches for it. The
    listing of its files is trusted only when it is whole: a pull request whose own count of changed
    files reaches the cap, or differs from what was listed, is taken to change workflows."""
    if WORKFLOW_LABEL in {label["name"] for label in pr.get("labels", [])}:
        return False
    files = gh.pages(f"/repos/{repo}/pulls/{pr['number']}/files")
    count = pr.get("changed_files")
    if not isinstance(count, int) or count >= FILES_LISTED_AT_MOST or count != len(files):
        return True
    return any(name.startswith(".github/")
               for f in files for name in (f.get("filename", ""), f.get("previous_filename") or ""))


def made_for_a_proposal(repo, pr):
    """Whether the pull request's branch is a proposal's: `intake/...` of this repository. The
    tools' kit, which reads such a pull request's check, is needed for no other."""
    head = pr["head"]
    return (head.get("repo") or {}).get("full_name") == repo and (head.get("ref") or "").startswith(PROPOSAL_PREFIX)


def named(prs):
    """The open PRs the triggering event names: those at the head an analysis ran on
    (workflow_run), every open PR for a push or a manual run. (After a report, the poster
    verifies its PR itself.)"""
    event = gh.event() if os.environ.get("GITHUB_EVENT_PATH") else {}
    if "workflow_run" in event:
        return [pr for pr in prs if pr["head"]["sha"] == event["workflow_run"]["head_sha"]]
    return prs


def title(repo, reason, report):
    """The check's title in the city's language."""
    key = (TITLES[report["state"]] if reason == "current"
           else "check_workflow_change" if reason == "workflow-change" else "check_waiting")
    return texts.language(gh.city_language(repo))[key]


def verify(repo, pr, report=None, details=""):
    """Write the PR head's ci-report: the one place that judges it, called by review-report.yml
    (report None: the head's own check carries it, and its per-check texts) and by the poster
    with the report it just built and the run's per-check texts. True when the verdict was written."""
    check = gh.open_check(repo, pr["head"]["sha"])
    try:
        if report is None:
            # review-report.yml's way in. A pull request made for a proposal has one check and no
            # report (proposal_copy.py, which reads the tools' kit that this workflow fetches; the
            # poster, which comes with a report in hand, does not have it).
            copy = None
            if made_for_a_proposal(repo, pr):
                import proposal_copy      # the tools' kit: a tools pin without it touches no other pull request
                copy = proposal_copy.verdict(repo, pr)
            if copy:
                gh.close_check(repo, check, copy, texts.language(gh.city_language(repo))[
                    "check_copy" if copy["conclusion"] == "success" else "check_not_copy"])
                return True
            report = read_check(check)[1]
            if report and (report.get("repo"), report.get("pr")) != (repo, pr["number"]):
                report = None
            details = details_of(check, report)
        live, reason = currency(gh.api, repo, pr, report)
        if reason not in ("head-changed", "duplicate-head") and changes_workflows(repo, live):
            reason = "workflow-change"
        result = check_result(reason, report, details)
        gh.close_check(repo, check, result, title(repo, result["reason"], report))
        return True
    except Exception:
        # Record the failure. If even that API call fails, the error propagates and the
        # check stays in progress: a missing result must never be promoted to success.
        gh.close_check(repo, check, check_result("unavailable", None), "Report verification unavailable")
        return False


def run():
    repo = os.environ["GITHUB_REPOSITORY"]
    errors = [pr["number"] for pr in named(gh.pages(f"/repos/{repo}/pulls?state=open")) if not verify(repo, pr)]
    if errors:
        raise RuntimeError(f"Report verification unavailable for PRs {errors}")


if __name__ == "__main__":
    run()
