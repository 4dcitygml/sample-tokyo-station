<!-- Copyright (c) 2026 4dcitygml -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Operator handbook

- For: members of the city's `operators` team — a contractor, or 4dcitygml
  while it acts as operator
- Contract: [Pull request operations](pr-operations.md) · The city's side:
  [Guide for the city's people](approver-guide.md) · Bulk submissions:
  [provenance, verification, and merge policy](https://github.com/4dcitygml/tools/blob/main/docs/bulk-submission-provenance.md)

The documents of this repository are maintained in English only; residents meet their own language in the editing tools and in the texts CI posts. The one exception is the data contribution policy, the consent text the pull request templates link: it has Japanese and German translations, and the English text governs.

This handbook covers taking in proposals (§11), preparing the city's own pull requests,
handling questions, releases and tool maintenance. These operational responsibilities do
not define a separate approval stage. A person who is one of the city's people may also
give the OK on proposals (§11); the OK is given on the proposal's issue, not on a pull
request. One person may combine operational and city responsibilities in one account.

## 1. Making a PR by hand

A contributor's proposal arrives as an issue and is published by the intake
(§11), whose commit already satisfies the rules below. Use this section for a
pull request the city's people make by hand (the city's own changes).

### 1.1 Before starting

```text
[ ] Decided the starting point: an issue, an official source, a resident's proposal, or scheduled maintenance
[ ] Identified the target city, building ID, mesh, and change type
[ ] The evidence can be published, with no license / personal-information / privacy problems
[ ] No earlier open PR changes the same mesh GML
[ ] The boundary between this PR and other PRs is decided
```

PRs that change the same mesh GML are serialized: create the next PR from
main after the earlier one merges. Different meshes may proceed in parallel
only when shared schema migrations are done and no shared textures or XLinks
are touched.

### 1.2 Branch and commits

```text
[ ] Created the working branch from the latest main at start time
[ ] The PR history is linear, with no merge commits inside the branch
[ ] Each normal-update commit changes exactly one buildingID
[ ] The same buildingID is not split across commits within the PR
[ ] Building commits are ordered by ascending building ID
[ ] Building:, Building-Added:, Building-Deleted: trailers match the actual change
[ ] Formatting-only diffs outside the target are removed with the minimal-diff version
```

Use GitHub Draft while the pull request is still being prepared; CI also runs on
Drafts. Mark it Ready when the work is done. No operator confirmation
automatically changes the PR stage. Nobody approves a pull request: it merges when its
required checks are green.

### 1.3 PR body

```text
[ ] Picked exactly one PR type
[ ] Wrote what changes, why, and on what evidence
[ ] Listed every target buildingID, or the manifest
[ ] Stated the allowed paths and what must not change
[ ] Linked related issues with Fixes #<number> or Refs #<number>
[ ] Added evidence URLs, document names, retrieval dates, editions, hashes
[ ] If shape, LOD, attributes, IDs, and lifecycle are mixed, explained why they cannot be separated
```

### 1.4 Before marking Ready

```text
[ ] All required checks are green on the head SHA of the final push
[ ] GitHub shows no conflict with main (do not use Update branch: it is switched OFF, because the merge commit would change the judged head)
[ ] Warnings and notices were read; where one is left as is, the reason is written in the PR
[ ] After a churn notice, the minimal-diff version was applied and rechecked
[ ] The current CI report is in the `ci-report` check (§3)
```

Churn handling currently stops at notification and generating the minimal-diff
version; apply it yourself until automatic application exists.

## 2. When one issue touches several buildings

The typical case: an issue arrives with one document (a survey, a published
list, a corrected register) that affects several buildings. There are exactly
two routes for ordinary corrections, and the count decides nothing:

- **One building, one PR.** Reproduce the finding for a building and send it
  (the editing tools do this in a few clicks; the intake publishes it as its PR). Ten buildings are ten PRs;
  each carries the same evidence link. The city gives its OK to each on the hub's screen.
- **Reproducible, one bulk submission.** When the correction is a mapping
  ("value X in the document → attribute Y"), express it as data: the
  document as a material with its hash, a mapping table, and the command that
  applies it. That is a bulk submission — provenance manifest, accepted by
  reproduction, sampled by the city — whether it touches three buildings or
  three thousand (see the bulk-submission document; the kind that takes an
  arbitrary external dataset as material is pending in the tools).

A rebuild, split or merge instead follows the dedicated one-event route (§6.2).
It is judged as one real-world event involving old and new buildings.

A hand-made PR with unrelated building commits and no manifest is neither: it
cannot be judged by reproduction and is too large to be read as one change.
Do not open one; if you inherit one, split it per building.

Examples: 12 buildings from the city's shelter list, verified one by one → 12
PRs; the same list joined by script → one bulk submission; storeys of 5
buildings from a different document each → 5 PRs; one document correcting
storeys and the footprint of one building → one attribute PR and one geometry PR.

## 3. The shared CI report

For a pull request the city opened by hand, CI generates the change, the evidence written
in the pull request, the check results, the impact and a recommendation, and lists what
has to be put right. There is no separate human transcription, operator confirmation
button, or operator-explanation required check, and nobody approves a pull request on
GitHub.

The machine report must match the current PR and CI run. Its generation or
delivery failure cannot be replaced by a handwritten result. The report travels in
the `ci-report` check run itself (the Checks tab): its summary holds the report, the rows
and the run's per-check texts, each shortened with a line that says so when the check's
room (65,535 characters) is not enough; the full texts stay in the analysis run's artifact
(kept for three days). CI writes no comment on a pull request: the conversation is locked
and the bot cannot write there. `ci-report` is judged in one place
(`check_review_report.verify`): the poster calls it right after it published a report,
and `review-report.yml` on every PR update, push to `main` and manual run. Its title
says the verdict in the city's language and its summary ends with the reason:
`current` (the report is the current one; the check is green when its state is pass,
red for fix or system), `report-pending` (no report for the latest analysis yet),
`report-stale` (the PR changed after the report), `workflow-change` (a `.github/`
change without the `tooling` label), `duplicate-head`, `head-changed`,
`unavailable` (the report could not be read or written). `analyze` and
`ci-report` remain the required checks; the ruleset asks no approving review.

**How you notice that the checks do not run.** A check that could not reach a result is a
row marked `error` ("System error"), not a finding about the data; the report's state is then
`system` and `ci-report` is red with "System failure". One such row can be a passing fault
(a fetch that failed). When several pull
requests, or several proposals on the city's screen, show `error` rows within a short time,
the cause lies in the city's checks (the pinned tools in `4dcitygml.json`, a workflow, the
runner's toolchain), not in the data: read the log of the first failed run, check the tools
pin (§6.6), and ask on `4dcitygml/tools` if it stays. A proposal whose checks ended in an
`error` is not run again by anyone: its proposer sends it again as a new proposal.

A pull request made for a proposal (branch `intake/<issue>-<commit>`) is not analysed a
second time and gets no report and no comment: the checks ran on the proposal's issue
(§11.4), and its `ci-report` check says only whether the pull request's head is the commit
the run on the issue judged and passed (green), or not (red, with the reason in the check's
summary). `analyze` is skipped for it, which a required check counts as passed.

How many of the city's people give their OK to a proposal is the city's own number
(`proposal_reviewers` in `4dcitygml.json`); [review settings](review-settings.md)
describe it.

## 4. Merge

The ruleset requires `analyze` and `ci-report` from GitHub Actions, resolved conversations,
and any additional conditions set by the city; it asks no approving review.

A proposal's pull request is merged by GitHub by itself (auto-merge) with a merge
commit, as soon as its check is green, so the commit the city's people looked at stands
in main unchanged, with the proposer as its author; a squash or a rebase would give it a
new id. Nobody presses merge.

A pull request the city opened by hand is held by its checks alone. Its person
chooses the merge method:

```text
[ ] "Create a merge commit" for city-data PRs (documentation and tooling PRs may squash)
[ ] The current machine report is available and GitHub reports the configured requirements as satisfied
```

An emergency admin bypass is reserved for the city's owner, with the reason recorded in an
issue.

## 5. After merge

```text
[ ] Checks and the Pages history index on main succeeded
[ ] For annual updates, the release-plan state was updated
[ ] On anomalies, a revert PR was opened — history is never rewritten
```

No follow-up commits that write merged PR numbers or SHAs into a manifest;
the Pages index is regenerated from git history and GitHub.

## 6. PR types you handle day to day

The full table of types is in the contract (§3). The types below are yours;
`identity-correction`, `source-update`, `carry-forward`, `schema-update` and
`schema-migration` are bulk submissions made by the machine account and are
specified in the bulk-submission document.

### 6.1 `correction`

```text
[ ] There is a data-issue or publishable evidence
[ ] The PR has exactly one building commit with one Building: <building ID>
[ ] Texture replacement was done by adding new images + updating imageURI
[ ] After geometry changes, derived attributes (height, area, …) were checked for consistency
```

Overwriting an existing texture under the same name is forbidden in
principle. Only for legitimate exceptions (shared atlases etc.), after
checking every affected building, apply the `texture-override` label and say why in the
pull request.

### 6.2 `lifecycle`

One rebuild, split or merge is one PR with one dedicated commit. Multiple IDs
are expected: old A + B → new C can be one rebuilding event.

```text
[ ] The old/new relationship is supported by evidence; unresolved candidates stay in an issue
[ ] A single provenance/lifecycle/<event>.json records kind, oldIds, newIds, reason, confirmedOn and evidence
[ ] Change-Type: lifecycle and its SHA-256 Lifecycle-Manifest reference are recorded
[ ] Building-Deleted:, Building-Added: and Building: each match their actual change category
[ ] No unrelated building changes, other event records or other commits are included
[ ] CI's report describes the old/new relation and evidence; the city judges the actual relationship
```

CI validates the event record and its relationship to the data. It does not prove
that the declared buildings really belong to one event. A `lifecycle` label alone
is not evidence or approval. The normal applicable data checks still run.

See [event format, example and validation command](https://github.com/4dcitygml/tools/blob/main/docs/lifecycle-events.md).
This route needs the new tools release and a pilot test. The editing screens do
not yet create these events. If the relationship is unclear, retain an issue or
`lifecycle-review`; do not guess that a building was demolished or rebuilt.

### 6.3 `layout`

```text
[ ] Confirmed before the update that a stored GML would reach 50 MiB or more
[ ] Subdivided only the current mesh on pre-update main, by exactly one level
[ ] Recorded Change-Type: layout, with no building-ID trailer
[ ] Building count, ID set, semantic hash, Appearance, and XLink are unchanged
[ ] Envelope, XSD, and temporary re-aggregation checks pass
[ ] All files after subdivision are under 50 MiB, with no tracked file at 100 MiB or more
```

A once-subdivided mesh is never merged back to a coarser mesh. The current
tool supports one subdivision step.

### 6.4 `texture-gc`

```text
[ ] Every deletion candidate is unreferenced by all imageURIs on main
[ ] Zero new dangling references
[ ] The deletion list, count, and byte size are recorded in the PR body
[ ] No building GML, attributes, or geometry change in the same PR
```

### 6.5 `revert` and urgent fixes

Published mistakes are never hidden by force-push or tag replacement — they
are undone by a new PR.

```text
[ ] Decided whether to revert one building commit or the whole PR
[ ] Recorded the target commit or merge commit SHA
[ ] Wrote the reason, how it was found, and the affected buildings and releases
[ ] Ran the full normal checks on the reverted CityGML
[ ] Decided whether a patch release is needed if a published release is affected
```

Even under urgency, the required checks are never skipped. Respond by narrowing the scope and raising the priority.

### 6.6 `tooling` (updating the shared tools)

A `tooling` PR changes `tools` in `4dcitygml.json` to the commit a published
`tools-v` release tag points to. That is the only tools version a city pins:
the editing tools on residents' computers (the `hub-v` client) are not pinned
by the city — their version comes from `4dcitygml/tools` releases, and the hub
offers each newer version to its user. CI verifies the new value against the
`tools-v` tags and names the tag in its file-scope row (Exchange Contract A11);
the PR itself is analysed by the tools its base pins. Any change under
`.github/` needs the maintainer label `tooling`. Nothing changes until the PR
is merged.

```text
[ ] The change touches only `tools` (and, if needed, `min_hub`) in 4dcitygml.json — no data, no documentation
[ ] CI's file-scope row passed (the new commit is a tools-v release; the tags API confirmed it)
[ ] The explanation summarizes the release notes and starts with "no data change"
[ ] If the release changes what CI expects from clients, min_hub in 4dcitygml.json was raised in the same PR
[ ] Squash-merged once its checks are green
```

### 6.7 Changing the CI workflows themselves: two PRs, trusted side first

The city's CI has two sides. The **analysis side** (`pr-analysis.yml`) runs
from the PR's own branch. The **trusted side** (`pr-comment.yml`,
`review-report.yml`, `intake.yml`, `proposal-checks.yml`, everything under
`.github/scripts/`) runs from `main` regardless of what the PR contains — that is what keeps an
untrusted PR from changing how its own report is posted and checked. So a PR
cannot update both sides at once: while it is open, its analysis output is
handled by the trusted side of `main`.

The routine that follows from this:

1. **Trusted side first.** Merge the change to the trusted workflows and
   `.github/scripts/` in its own PR. Written so that it
   accepts both the current and the coming analysis output.
2. **Analysis side second.** Then merge the change to `pr-analysis.yml` or the
   `tools` pin in `4dcitygml.json` that changes what the analyzer
   produces (new artifact files, new inspection rows).

If both sides go in one PR anyway, the trusted-side run of that PR fails once
("Unexpected artifact file", "Incomplete inspection result"); `analyze` is not
affected, the PR can be merged, and the next PR is clean. Do this knowingly or
not at all — a red check on a maintainer's PR is where residents learn to ignore
red checks.

Two more things every `.github/` PR needs, or `analyze` fails before it looks at
the content:

- the maintainer label **`tooling`** (Exchange Contract A9/A11) — apply it right
  after opening the PR; labeling re-runs the analysis. The label is also what
  lets the report count: a PR that changes anything under `.github/` runs its
  own analysis workflow, so without the label `ci-report` fails with the reason
  `workflow-change`, however green its analysis looks;
- a PR body in this repository's template: PR type "documentation / configuration only",
  the scope line, and a filled **Summary of changes** section (the
  `<!--sec:reason-->` anchor) — the reason check reads that section.

```text
[ ] Trusted-side change (pr-comment / review-report / .github/scripts) merged in its own PR before the analysis-side change
[ ] Trusted side accepts the current and the coming analysis output
[ ] Label `tooling` applied; PR body in the template structure with the Summary of changes section filled
[ ] After the analysis-side merge: the next data PR shows a green trusted-side run
```

This is GitHub's own model, not a local rule: `workflow_run` workflows run only
from the default branch and `pull_request_target` runs in the base repository's
default-branch context ([events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)),
the two-workflow split with artifacts treated as untrusted input is the pattern
GitHub Security Lab recommends for pull requests from forks
([preventing pwn requests](https://securitylab.github.com/resources/github-actions-preventing-pwn-requests/)),
and the [secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
asks `workflow_run` workflows to treat artifacts from other workflows with caution.

### 6.8 CI switch

A copy of this repository used for rehearsing CI changes can stop its automatic
workflow runs with one repository variable, `CITYGML_CI`:

| Value | Effect |
|---|---|
| unset (every city repository) | every workflow runs as written |
| `off` | automatic runs are skipped; `analyze` fails at its first step instead |
| any value, manual dispatch | a workflow that offers `workflow_dispatch` runs: `pr-comment.yml` (publish a given analysis run again), `review-report.yml` (check every open PR) |

`analyze` fails rather than skips because it is a required check and GitHub counts
a skipped job as passed; with the switch off no pull request can pass the gate
unanalyzed. Never set the variable on a city repository that takes contributions.
`intake.yml` has no switch: it keeps image data out of sight and locks pull
requests, in a copy as well. `proposal-checks.yml` has none either: a copy that switched it
off would leave its proposals unjudged.

## 7. Annual updates: the order

You plan the annual update; the bulk parts are submitted by the machine
account and specified in the bulk-submission document.

1. `schema-update` — the new edition's artifacts (code lists under `codelists/<edition>/`, schema profile), no GML change
2. when the edition changes — either the new official edition as a fresh `source-baseline` followed by `carry-forward`, or, when the repository is the master and no official new-edition file exists, `schema-migration`
3. a single-building pilot per attribute family
4. multi-building PRs per attribute family (`source-update`)
5. dedicated PRs for geometry, LOD, and source `gml:id`
6. `lifecycle` for confirmed events
7. completion checks per mesh and across the city
8. the annual release tag

Never overwrite a whole new-year source in one PR. Adding further themes later
(transportation, flooding, terrain …) has no gate yet; do not add them until
it exists.

## 8. Releases

Release work is yours; **whether to adopt the result as the official edition
is the city's decision** (the repository is the master copy; the official
edition is an output of merged content).

### 8.1 Ordinary fixes

- Merging a PR alone never moves an existing stable release; fixes are
  included in the next scheduled patch or annual release.
- A patch release is made for serious errors, legal / personal-information
  problems, or usage hazards. Tag naming and cadence are fixed in a separate
  ADR before operation starts.

### 8.2 Annual release

```text
[ ] All attribute-family PRs for all target meshes are complete
[ ] Geometry, LOD, source gml:id, and confirmed lifecycle groups are complete
[ ] Schema profile check and, for an edition change, the carry-forward manifest review are complete
[ ] Full buildingID set, duplicates, references, Appearance, and XSD pass
[ ] The final path signature semantically matches the official new-year edition
[ ] Unresolved groups are left untouched, with a hold list and impact stated
[ ] Release notes cover source, hashes, processing, ID unification, holds, and check results
[ ] Tag, Pages, downloads, and check results point at the same commit
[ ] Carried old-codeSpace values (codelists/<edition>/) are counted with carried_codespace_report.py; those a pull request leaves unchanged stay plausibility warnings, resolved or accepted by the official channel (a value a pull request changes into a coded attribute outside its code list fails the blocking code-list check)
[ ] The city's decision to adopt the release as official (date, publication channel) is recorded
```

While any condition is missing, main is never presented as "the stable
new-year edition".

## 9. Periodic checks

### Weekly

```text
[ ] Open proposals looked at (`intake list`, §11): OK, return or deletion; none left without an answer
[ ] The city's own PRs sorted into waiting-for-explanation / failed checks / waiting-for-latest-main
[ ] CI breakage handled separately from data failures
[ ] Next action or a close reason written on long-stalled PRs
[ ] No conflicting PRs on the same mesh
[ ] A digest of the open proposals sent to the city's people, if it prefers digests
```

### Monthly / before scheduled releases

```text
[ ] Candidates for unreferenced textures checked
[ ] New official sources / annual editions and the check date recorded
[ ] Pin of the shared CI tools inspected (`tools` in 4dcitygml.json) and min_hub reviewed; tooling PR decided
[ ] Organization settings reviewed: 2FA required, at least two maintainers, bypass list owners only, audit log read
[ ] Sources, rights, and open questions for the release-target commit confirmed
```

## 10. Changing seats

A new operator (a contractor, or a successor) is invited to the organization
and added to `operators`; the predecessor is removed; the machine account's
token is re-issued; the README's description of the arrangement is updated.
CODEOWNERS and rulesets are not touched. The same steps apply when 4dcitygml
withdraws.

## 11. Proposals sent as issues: the intake

A contributor does not open a pull request here. The editing tools send a proposal as an
issue that carries the proposer's own commit ([Exchange Contract A12](https://github.com/4dcitygml/tools/blob/main/docs/exchange-contract.md)).
A workflow run judges it on the issue and writes its result there (§11.4); the city's people
look at it on the hub's screen and give their OK or hand it back there, and with the number
of OKs the city asks the tool publishes it as a pull request from the city's own branch
`intake/<issue>-<commit>`, the fair copy of what was settled on the issue. Nobody approves
that pull request and nobody presses merge: its one check is that its head is the commit the
run passed, and GitHub merges it by itself (§4). If its checks did not finish, or it was
handed back, it is not run again: the proposer sends it again as a new proposal.

**The city's people work through the tools.** What the intake, the hub and the other tools of
the city's people do is what this handbook describes, and what can go wrong by mistake
inside them is what it guards against. Daily work (looking at proposals, giving the OK,
returning, deleting, the city's own pull requests) belongs to the tools, not to
GitHub's pages by hand: a comment, an edit or a re-run made by hand there is not part of the
flow, and the flow does not answer for it. Only setting a repository up (§11.6, the README's
steps, the rulesets) stays with this handbook. History is never rewritten: a proposal that
should not have been taken in is taken out of today's data by a commit of the city's own.

### 11.1 Contributors and the city's people

- A **contributor** is someone whose commit the city has taken in. It needs no permission
  and no fork; GitHub shows such an account as `CONTRIBUTOR`.
- The **city's people** are the collaborators and members who may write to this repository
  (`COLLABORATOR`, `MEMBER`, `OWNER`). Only they give an OK, hand back and open pull
  requests. The city says how many OKs a proposal needs (`proposal_reviewers` in
  `4dcitygml.json`: 1 in the example). The proposer's OK never counts, so a city whose own
  people propose needs at least two of them.

### 11.2 Starting the intake

On your computer: git, python3, and

1. a clone of this repository whose `origin` you may push to (publishing pushes the
   `intake/...` branch);
2. the tools at the commit `tools` in `4dcitygml.json` pins:
   `git clone https://github.com/4dcitygml/tools` and `git -C tools checkout <that commit>`;
3. a token that may write to this repository in `GH_TOKEN` (scope `public_repo` for a
   public repository, `repo` for a private one; deleting an issue needs an admin's), and
   `REPO=<owner>/<name>`.

From the tools folder:

```text
python3 -m scripts intake list                                              the open proposals
python3 -m scripts intake show    <issue> --clone <your clone>              what it holds; the checks judge its commit
python3 -m scripts intake publish <issue> --reviewed <commit> --clone <your clone>
                                                                            your OK for that commit; the OK that
                                                                            completes the count publishes it
python3 -m scripts intake return  <issue> --reason <reason>                 not taken up; it can be sent again
python3 -m scripts intake delete  <issue> [--reason <reason>]               the issue is deleted for good
```

### 11.3 What the machine refuses

The intake refuses a proposal, whatever people say, on four grounds: it could not be taken
back after publication (an image that carries more than its picture, a commit not by its
sender), the publication itself would do harm (a file that is not data), what is published
would not be what people looked at, or it could not be put right after publication (the
city's checks found something to put right, and a proposer cannot change a published
proposal). The rows and their words are in A12, "What the city does". A
refused proposal is returned, so that the proposer can send it again.

### 11.4 Where to talk, the checks, and the lock

The city and the proposer talk on the proposal's issue; `intake.yml` takes image data out of
sight there. When the last part of a proposal's data is in, `proposal-checks.yml` judges the
proposer's commit beside the city's main with the checks of the pinned tools and writes the
result on the issue as one comment. A proposal with a defect is closed as not planned and the
proposer proposes again; a run that could not finish judging closes nothing. A toolchain step
that fails for a moment is tried again inside the step, at most three times; when the tries
are used up the run says so and the proposal waits.

When a pull request is opened, whoever opened it, `intake.yml` locks its conversation to the
city's people: the pull request is the city's fair copy and nothing is written in it. A
proposer cannot change a published proposal, for its branch is the city's, and neither can
the city's people on that branch: a commit added to it is no longer the commit the run
judged, and the pull request's check turns red. A proposal that needs a change is proposed
again; a change the city wants after the merge is the city's own change.
A pull request the city opens by hand keeps the analysis of §3 and is held by its checks alone.

### 11.5 A malicious proposal

Delete the issue (`intake delete`), block the account in the organisation (no issues,
comments, pull requests or forks there, for a time or for good), report it to GitHub, and
when it goes on, limit interactions in the repository for a while.

Forking a public repository cannot be stopped, and a commit pushed to a fork can be read
through this repository by its id; the intake keeps such commits out of the city's own
branches and tags, not out of GitHub.

### 11.6 Settings made by hand

```text
[ ] Pull requests: only collaborators may create them (Settings → General → Pull Requests)
[ ] Issues on: proposals arrive there
[ ] Organisation: repository administrators may delete issues (Member privileges)
[ ] The ruleset and settings as README step 10 describes them: approvals 0, Code Owner review off, merge commits allowed, auto-merge on, update branch off, delete head branches on
[ ] At least two people who may write
```
