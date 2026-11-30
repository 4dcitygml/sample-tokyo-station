# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""Trusted posting side of the two-workflow scheme: the report of a pull request the city
opened by hand, written into its ci-report check run and nowhere else.

Runs on the default branch after pr-analysis.yml (untrusted, read-only) uploaded its artifact.
The artifact is data: Markdown and JSON are read, never executed, and every name and size is
fixed here. Nothing is written to the pull request's conversation (it is locked for the city's
own pull requests too, and the bot cannot write there): the report, the rows and the run's
per-check texts are the check's output.
"""
import os
import sys
from pathlib import Path

import check_review_report
import github_api as gh
import publish_review_report
import texts
from operator_explanation import currency, details_room, join_details

OUT = Path("out")
ANALYSIS_WORKFLOW = ".github/workflows/pr-analysis.yml"
# The per-check texts of the analysis, in the order the check shows them. Files not listed here
# are dropped with a warning: a newer analysis workflow (from a PR branch) may upload files this
# trusted side (from main) does not know yet, and a CI change must land trusted side first
# without a red run in between (operator handbook 6.7).
DETAIL_FILES = ("inspection.md", "resubmission.md", "commit-scope.md", "summary.md", "lint.md", "citygml_lint.md",
                "plausibility_lint.md", "val3dity.md", "reproduction.md", "commit.md", "preview.md")
DATA_FILES = ("inspection.json", "pr.txt")      # read by this side and by the report publisher
ARTIFACT_LIMIT = 4194304                        # bytes; larger files are never posted


def fail(message):
    print(f"::error::{message}")
    sys.exit(1)


def analysis_run(repo, run_id):
    """The completed PR analysis run whose artifact is being posted; refused otherwise."""
    if not run_id.isdigit() or run_id.startswith("0"):
        fail("Invalid analysis run id.")
    run = gh.checked(f"/repos/{repo}/actions/runs/{run_id}")
    # A cancelled run (superseded by a newer one, or stopped by a person) has no result to publish.
    if (run.get("event") != "pull_request" or run.get("path", "").split("@")[0] != ANALYSIS_WORKFLOW
            or run.get("status") != "completed" or run.get("conclusion") == "cancelled"):
        fail("Not a completed PR analysis run")
    return run


def pr_number():
    if not (OUT / "pr.txt").is_file():
        fail("The analysis artifact carries no pr.txt.")
    number = (OUT / "pr.txt").read_text().strip()
    if not number.isdigit() or number.startswith("0"):
        fail("Invalid PR number in the analysis artifact.")
    return int(number)


def matching_pr(repo, number, run):
    """The PR number carried by the artifact is accepted only after its head SHA and head
    repository match the analysis run and the current GitHub API record."""
    pr = gh.checked(f"/repos/{repo}/pulls/{number}")
    if (pr.get("state") != "open" or pr["head"]["sha"] != run["head_sha"]
            or (pr["head"].get("repo") or {}).get("full_name") != run["head_repository"]["full_name"]):
        fail("Artifact metadata does not match the open PR that triggered this workflow run.")
    return pr


def accepted_files():
    """Artifact files this side knows, sized; the rest removed."""
    if any(p.is_symlink() for p in OUT.rglob("*")):
        fail("Symlinks are not accepted in the analysis artifact.")
    files = {}
    for path in sorted(p for p in OUT.rglob("*") if p.is_file()):
        name = path.relative_to(OUT).as_posix()
        if name not in DETAIL_FILES and name not in DATA_FILES:
            print(f"::warning::Ignoring an artifact file this poster does not know: {path}")
            path.unlink()
            continue
        size = path.stat().st_size
        if size == 0:
            # An empty text carries nothing (an analyzer step that could not write its report);
            # skip it so the other texts and the report are still published.
            print(f"::warning::Skipping an empty artifact file: {path}")
            path.unlink()
            continue
        if size > ARTIFACT_LIMIT:
            fail(f"Artifact file is too large to post safely: {path}")
        files[name] = path
    return files


def run():
    repo = os.environ["GITHUB_REPOSITORY"]
    analysis = analysis_run(repo, os.environ["ANALYSIS_RUN"])
    number = pr_number()
    pr = matching_pr(repo, number, analysis)
    files = accepted_files()
    inspection = publish_review_report.read_json(OUT / "inspection.json")
    # The one judgement of the contract (A10): is this run's inspection the current report of
    # the PR as GitHub holds it now?
    pr, reason = currency(gh.api, repo, pr, {"context": inspection.get("context") or {"head": None},
                                             "runId": analysis["id"], "runAttempt": gh.attempt(analysis)})
    if reason != "current":
        # report-stale: the inspection describes an older state of the PR than GitHub holds now (a PR reopened
        # after main moved); nothing is run again, the check says so and the next push is analysed.
        # report-pending: a newer analysis of the same head supersedes this one; writing would
        # replace its results with older ones. duplicate-head: checks attach to commits,
        # not PRs, so nothing is posted. head-changed: the PR moved on.
        fail({"report-pending": "Superseded run",
              "duplicate-head": "Multiple open PRs share this head; checks cannot distinguish them",
              "report-stale": "Inspection context is stale"}.get(reason, reason))
    report = publish_review_report.publish(repo, pr, analysis)
    # Each text is cut to its share of what the summary has room for; the full ones stay in the
    # run's artifact.
    parts = [files[name].read_text(errors="replace") for name in DETAIL_FILES if name in files]
    details = join_details(parts, details_room(report), texts.language(inspection.get("lang"))["limited"])
    # The PR's ci-report judges the report just built (the same check as review-report.yml).
    if not check_review_report.verify(repo, pr, report, details):
        fail("Report verification unavailable")


if __name__ == "__main__":
    run()
