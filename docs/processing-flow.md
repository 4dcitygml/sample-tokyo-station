<!-- Copyright (c) 2026 4dcitygml -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Processing flow for city staff: from proposal to the official release

**The city's people look at a proposal on the hub's screen, with the shared CI report and the
comparison views, and give their OK or hand it back there.** Contractors, city staff and their
superiors use the same mechanism. There is no operator-only confirmation button, no approval on
GitHub's pages and no fixed two-stage procedure.

A proposal is checked once, on its issue, by the pinned tools; the pull request the city opens
for it is the fair copy of what was settled there and has one check. A pull request the city opens
by hand (a reset, a template update, a bulk update) is analysed: CI generates the data checks,
what has to be put right, and a report with change / evidence / checks / impact / recommendation,
and writes them into the pull request's `ci-report` check, not into comments. Nobody has to take
over a check or rewrite the report by hand.

> The city requires hub-v3.0.0 or newer (`min_hub` in `4dcitygml.json`), which sends a proposal as
> an issue; an older hub can view the city but cannot send proposals. The report of a pull request the
> city opened by hand is read in its `ci-report` check on GitHub (Checks tab).

## 1. Who decides what

| Role | Responsibility |
|---|---|
| Proposer | Sends the change and its evidence as a proposal (an issue) and talks with the city there. Their own OK never counts, and they cannot change a published proposal |
| The city's people | Those who may write to the repository. They look at a proposal on the hub's screen and give their OK or hand it back; with the number of OKs the city asks (`proposal_reviewers`) the tool publishes it as a pull request. The proposer's own OK never counts, so a city whose own people propose needs at least two |
| CI | Runs the machine checks and generates the shared report |
| Repository administrator | Manages permissions, `proposal_reviewers` and the protection settings |
| Operator | Maintains the tools, answers questions, prepares releases and the city's own pull requests. May also be one of the city's people |

One account may both operate and give OKs. One account counts as one OK. Machines do not
guarantee that the evidence is sufficient or that the data matches the real building; people
judge that.

## 2. Before operation starts: agreement, setup, handover

Decide the target data, the source, the terms of use, the name under which it is published, the
contact point, the city's people, the number of OKs a proposal needs and the handover
conditions. Record the initial data and its provenance, and set up the settings of README
step 10: required pull requests, required CI checks, auto-merge and so on.

At setup, check not only the normal path but also that a failed check or a missing report blocks
the merge. Use different people as proposer and as the one who gives the OK for the first test,
and do not take invalid test data in.

## 3. Everyday flow: from submission to merge

```mermaid
flowchart TD
    P[Proposer: sends the change and evidence as an issue] --> Q[CI on the issue: the checks. City's people: the OKs the city asks, on the hub's screen]
    Q --> A[The tool publishes it as a locked PR from intake/...]
    A --> B[CI: one check, the head is the commit the issue's run passed]
    B --> D[GitHub: checks the required checks and other conditions]
    D --> E[GitHub merges it by itself]
    E --> F[History and viewing pages are updated]
    F --> G[Release conditions checked, a stable release created]
    G --> H[City: decides whether to adopt it as the official release]
```

When a check fails on a proposal's issue, the proposal is closed there and the proposer sends a new
one; so too when its checks did not finish or the city handed it back. Nothing is run again on
request. A published proposal is not corrected: a commit added to its branch is no longer the commit
the checks judged, and its check turns red; a proposal that needs a change is closed on its issue
and proposed again, and a change the city wants after the merge is the city's own change. The
city talks with the proposer on the proposal's issue; the pull request's conversation is locked to
the city's people ([operator handbook](operator-handbook.md), section 11). On a pull request the
city opened by hand, a failed check is put right with a commit on its branch, and the checks and
the report run again by themselves; it is held by its checks alone.

A PR that changes `.github/` needs the maintainer's `tooling` label after the change was read
before it can move on ([operator handbook](operator-handbook.md), section 6.7).

Draft marks that work on a pull request is still going on. CI runs on drafts too. When the work is
ready, its author marks it Ready. The intake opens ordinary pull requests. There is no automatic
Draft / Ready switching based on the report.

## 4. The number of OKs

**The city can change the number of OKs a proposal needs at any time to match its organisation.**
It is `proposal_reviewers` in `4dcitygml.json` (the example asks 1). An administrator with the
permission changes it and records the date, the number before and after, and the reason.

The proposer's own OK never counts. Review the number when someone is away or a contract changes.
The ruleset itself asks no approving review and no Code Owner review.

## 5. CI and the merge

| Condition | What it checks |
|---|---|
| `analyze` | Machine checks of data format, scope, references, geometry and so on. In operation, `CITYGML_STRICT_GATE=1` is required. Advisory rows (plausibility, minimal diff, topology, 3D view) are shown as warnings and do not block; the city's people read them and judge. For a proposal's pull request it is skipped, which a required check counts as passed |
| `ci-report` | Green: for a proposal's pull request, its head is the commit the issue's run judged and passed; for a pull request the city opened by hand, a report exists for the latest analysis and it passes. Red, with the reason in the check's title: a fix is needed, a system failure, a workflow change waiting for the maintainer's review, or the report is not current yet |

GitHub also checks resolved conversations and other conditions the city has set; the pull request
page shows which are still open. When they are met, GitHub merges a proposal's pull request by
itself. Automatic processing is asynchronous, so check the latest results.

## 6. After the merge: history, stable release, official release

**The OK, the merge, the stable release and the city's adoption of an official release are separate
stages.**

| Stage | What changes | What to check |
|---|---|---|
| OK | The city's people's decision is recorded on the proposal's issue; the number the city asks publishes it | The data is not taken in yet |
| Merge | GitHub merges the pull request by itself; the change enters `main` and stays in the per-building history | The required checks are complete |
| Viewing and history update | The merge starts the update of the history index and the viewing pages | The operator checks that it succeeded; it does not necessarily finish with the merge |
| Stable release (Release) | The data of a chosen commit is released as a version for users | The operator checks the scope, sources, open items, check results and that the release matches the commit |
| Adoption as the official release | The city adopts that output as its official release | Record the adopted version, the date and where it was published |

A merge does not replace a stable release already published. Seeing an update on the public
repository's `main` or on the viewing pages is different from an updated stable or official
release. Ordinary users are pointed to the adopted stable release.

The release frequency, the version naming and the conditions for the first stable release are
fixed separately before operation starts. The annual release checks are the operator's checklist
([operator handbook](operator-handbook.md), section 8.2); CI does not run them.

If an error is found after a merge, the operator creates a PR that reverts or corrects it, and
checks the effect on releases already published and whether a corrected release is needed. The
history is normally not rewritten; the reason and course of the correction are kept. In an
emergency, an exception to the protection rules is decided by the city's administrator, with the
reason recorded.

## 7. Continued operation and handover

The hub distinguishes waiting for the proposer's fix, automatic processing, processing failure,
waiting for the latest version to be merged in, and waiting for the city's OK. The operator decides the next step for what
has been stuck for long. When one of the city's people is away, the work passes to another. A successful check never
replaces the city's OK.

The city's administrator updates team membership and permissions when people change posts or a
contract ends. When the contractor changes, the city still decides who gives the OK and how many,
and everyone still reads the same report.

For the detailed contract, see [PR operations](pr-operations.md); for the staff's actions, the
[guide for the city's people](approver-guide.md); for checking the automatic report, the city's own pull requests and releasing, the
[operator handbook](operator-handbook.md).

## Proposals for rebuilds, splits and merges

A rebuild, split or merge is "one event = one PR", handling the IDs of the old and new buildings
together. For example, a proposal that deletes old A and B and rebuilds them as new C is not split
into three unrelated corrections. Ordinary attribute corrections stay one building at a time.

The proposer puts the event ID, kind, old / new IDs, reason, date the evidence was confirmed and the
evidence into one event record. CI checks the record's hash, the classification into
added / deleted / changed, that it matches the actual change, changes to buildings outside the
event, duplicate IDs, and mixed records or commits. The confirmation date is separate from the
date of the city's OK.

The automatic report also carries the old-to-new mapping and the evidence. CI guarantees that the
record and the data are consistent. Whether this is really one rebuild, split or merge, and whether
the evidence is sufficient, the city's people judge from the same report and the comparison views. A
mapping without clear evidence is not settled by the number of IDs alone.

CI runs these checks with the tools release the city pins. The editing tools have no input for
rebuilds yet, so such a PR is prepared by hand ([operator handbook](operator-handbook.md), section
6.2). For the details, see the [event record specification and examples](https://github.com/4dcitygml/tools/blob/main/docs/lifecycle-events.md).

## Improving the shared processing, and asking for help

Problems in processing or checks that a city cannot solve alone can be raised through the
[4dcitygml consultation form](https://github.com/4dcitygml/tools/issues/new?template=tooling_consultation.yml).
Link existing issues or PRs if there are any; there is no need to write a separate report for the
shared work.

The semantic correction of an LOD0 FootPrint into a RoofEdge is in a trial stage for limited
editions and conditions. The meaning changes even without changing coordinates, so the source's
evidence and the conditions of application must be checked. Use it only after the matching tools
release and the city CI version are aligned and the trial is complete. Posting the consultation
form does not yet run the processing or create a PR automatically.

See the [processing specification](https://github.com/4dcitygml/tools/blob/main/docs/lod0-semantic-correction.md)
and the [principles](https://github.com/4dcitygml/tools/blob/main/docs/principles.md).
