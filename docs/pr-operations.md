<!-- Copyright (c) 2026 4dcitygml -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Pull request operations after publication

- Status: adopted procedure for post-publication operation (PR types without
  dedicated CI remain gated until it exists). Third edition: the contract
  only; the seat-specific procedures moved to their own documents.
- Applies to: published city data repositories

This document is the **contract** every pull request follows after
publication: the principles, the seats, the PR types, and the conditions
under which nothing merges. How each seat does its work is in its own
document:

| You are | Read |
|---|---|
| A resident or staff member sending a proposal with the editing tools | [Getting started](getting-started.md) — the tools send it as an issue that satisfies this contract |
| One of the city's people (a member of the `maintainers` team) | [Guide for the city's people](approver-guide.md) — one page |
| A member of the `operators` team (a contractor, or 4dcitygml as operator) | [Operator handbook](operator-handbook.md) |
| The machine account submitting tool-generated changes | [Bulk submissions: provenance, verification, and merge policy](https://github.com/4dcitygml/tools/blob/main/docs/bulk-submission-provenance.md) |

## 1. Principles

1. **1 commit = 1 building ID** is the minimum unit of a normal update (the ID that `building_id` in `4dcitygml.json` names, e.g. `uro:buildingID`).
2. A normal correction PR covers **one building**. Reproducible bulk
   submissions have their own manifest-backed route (principle 7). A rebuild,
   split or merge uses the dedicated **one lifecycle event** route (principle 4).
   Do not bundle unrelated manual corrections into any of these routes.
3. Never split the same buildingID across multiple commits of one PR. It may
   appear again in another PR or another annual attribute family.
4. A building merge, split, or rebuild is one `lifecycle` event handling
   multiple IDs.
5. City-data PRs are merged with a **merge commit, never squashed**, keeping
   each building commit on main; a proposer's commit stays as it was looked at. The ruleset allows the `merge` method (plus
   `squash` for documentation); it is never squash-only.
6. Code, documentation, and tooling-update PRs are kept separate from city
   data and may be squash-merged.
7. Changes a script generated from a source or an external dataset are
   **bulk submissions**, regardless of count: a provenance manifest, accepted
   by reproduction. Changes checked and entered by hand are ordinary PRs, read
   in full.
8. **The city decides.** A proposal is looked at by the city's people, who give
   their OK or hand it back on the hub's screen; with the number of OKs the city
   asks, the tool publishes it as a locked pull request, the city's fair copy, and
   GitHub merges it by itself. Nobody approves or merges a pull request by hand.
   Operators check generated reports; they hold no authority to decide a proposal.
9. A PR where even one building or commit fails a blocking check is not
   partially merged. Blocking failures surface in CI before the city's people look at a proposal,
   so a building that "fails" at that time is a mis-scoped PR, not a case for a split.
10. main may contain work in progress. Regular users are pointed to the
    latest stable release. The official edition is *an output of merged
    content*; whether to adopt it as official is the city's decision.

Language of PR text: the editing tools generate the PR title and body in the
**repository's working language** (`lang` in `4dcitygml.json`); commit subjects,
`Building:` trailers, and branch prefixes stay English/literal (the history and
machine contracts are language-independent). Because city-data PRs merge with a
merge commit (rule 5), the PR title never becomes a history title line on main.
(The practice repos deviate: their pull requests are merged by squash, so the
repo-language PR title does appear in the practice history. A maintainer returns practice data to
its baseline with a manual reset pull request; the history stays.)

```text
Issue / official source / resident's proposal (an issue: the checks run there, the city's people give their OK on the hub's screen, the number the city asks, then the tool publishes it)
  → PR with changes and evidence; for a proposal it is the locked fair copy and has one check;
    a PR the city opens by hand (Draft is optional while work is in progress) is analysed
  → automated checks (13 rows) on a PR the city opened by hand
  → CI writes the shared report and what to put right into the PR's `ci-report` check, not into comments
  → GitHub merges it by itself with a merge commit once the required checks are green
  → Pages / history index update
  → stable release after the release gate passes → the city adopts it as official
```

## 2. Seats

Who gives the OK is configurable by the city. One of the city's people can be a city
employee, a contractor, or someone covering several responsibilities. There is no
required operator-only Comment confirmation or fixed order, and nobody approves on a
pull request.

| Role | Responsibility |
|---|---|
| Proposer | Sends the change and evidence as an issue; their OK never counts, and a published proposal is the city's to correct |
| The city's people | Look at a proposal on the hub's screen and give their OK or hand it back with the reasons the screen offers; the OK that completes the number the city asks publishes it |
| Repository administrator | Manages permissions, `proposal_reviewers` and other repository rules |
| Operations staff | Maintains tools, handles questions, prepares releases and the city's own pull requests; may also be one of the city's people |
| Tool provider | Publishes shared tools and proposes tooling updates |

The city may change the number of OKs it asks (`proposal_reviewers`) whenever its
arrangement changes. An authorized administrator records the date, before/after number
and reason. One account gives at most one OK to a proposal, and never to its own.
See [review settings](review-settings.md).

## 3. PR types

| PR type | Unit of one PR | Building commits | Required extra records | Seat · where specified |
|---|---|---|---|---|
| `correction` | One building | One commit, one buildingID | Issue, evidence, before/after | Proposer, operator · handbook §6.1 |
| `lifecycle` | One rebuild / split / merge | One dedicated commit, multiple IDs allowed | Old/new ID relations, reason, Lifecycle-Manifest, city judgment | Operator · handbook §6.2 |
| `layout` | One one-step subdivision of one parent mesh | One semantics-preserving commit | Re-aggregation check, ID / reference / size checks | Operator · handbook §6.3 |
| `texture-gc` | One collection of unreferenced images | No building change | Proof of non-reference for all imageURIs, deletion list | Operator · handbook §6.4 |
| `revert` | Undo of one building commit or one PR | Keeps the original unit | Target, reason, affected releases | Operator · handbook §6.5 |
| `tooling` | One update of `tools` in `4dcitygml.json` to a new `tools-v` release (CI verifies it against the tools tags) | No building change | Release notes, "no data change", `min_hub` if clients are affected | 4dcitygml proposes, operator verifies · handbook §6.6 |
| Docs / configuration | One documentation or configuration change (`docs/`, README, `4dcitygml.json`, theme, logo). Code is not accepted in a city repository (Exchange Contract A11) | No building change | Doc links, impact | Operator |
| `identity-correction` | One mis-connection / ID fix event | Per the dedicated gate | Before/after IDs, evidence, the city's decision | Bulk submitter · bulk-submission document |
| `source-update` | 1 source transition × 1 mesh × 1 attribute family | One buildingID each | Provenance manifest, allowed paths, counts, sample | Bulk submitter · bulk-submission document |
| `carry-forward` | 1 edition change × 1 mesh | One `Building:` commit per re-applied building after the new edition's `source-baseline` | Provenance manifest (reapplied / absorbed / conflicts / unmappable / carried) | Bulk submitter · bulk-submission document |
| `semantic-correction` | 1 supported recipe × 1 mesh | One `Building:` commit per target | Fixed input and rationale, exact transformation, reproduction; released tooling and pilot verification required | [Recipe scope](https://github.com/4dcitygml/tools/blob/main/docs/lod0-semantic-correction.md) |
| `schema-update` | One schema bundle | No GML change | Digests of XSD / code lists, profile | Operator · bulk-submission document |
| `schema-migration` | 1 edition change × 1 mesh when the repository is the master | One generated `source-baseline` | Provenance manifest; semantic equality per registry key — gate not yet implemented | Bulk submitter · bulk-submission document |

`source-baseline`, `scope-extract`, and `identity-baseline` are for the
initial construction of the published history only; they are not repeated as
daily PRs. Adding further themes later (transportation, flooding, terrain …)
as a per-theme `source-baseline` has no gate yet.

## 4. A pull request does not merge when

- GitHub reports a conflict with the latest main (Update branch is switched OFF: it would change the judged head)
- A required check failed, did not run, or targets an old head SHA
- Source, evidence, license, or publishability cannot be confirmed
- The PR type does not match the actual change
- Even one buildingID, path, or old/new value is outside the manifest
- An earlier PR on the same mesh is unmerged (a pull request the city opened by hand)
- BuildingID identity, lifecycle relations, or schema-conversion semantics are unresolved
- A required layout PR for a mesh reaching 50 MiB is not done
- Churn remains, making out-of-scope buildings or lines appear changed
- No successful `analyze` and current `ci-report` checks from GitHub Actions
- Another configured requirement is not met (the ruleset asks no approving review)
- A PR type without dedicated CI is being slipped through as a normal update

Implementation status of the gates (what CI checks today, what is still to be
built) is maintained with the tools:
[Implementation status](https://github.com/4dcitygml/tools/blob/main/docs/implementation-status.md).
