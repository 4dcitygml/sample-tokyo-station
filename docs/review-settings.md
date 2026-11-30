<!-- Copyright (c) 2026 4dcitygml -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Review settings

The city's OK on a proposal is given on the proposal's issue, with the hub's screen, not
as an approving review on a pull request. The city chooses how many of its people must
give it: `proposal_reviewers` in `4dcitygml.json` (the example asks 1; at least 1). An
authorized administrator records the date, old and new number and reason in an issue or
the operations record. The proposer's own OK never counts and one account gives one OK, so
a city whose own people propose needs at least two people who may write.

## What GitHub is set to ask

The ruleset of the default branch asks the checks `analyze` and `ci-report` and no
approving review: required approvals 0, review from Code Owners off, no requirement that a
branch be up to date. Merge commits and auto-merge are allowed so that GitHub merges a
proposal's pull request by itself; "Always suggest updating pull request branches" is OFF.
The full list is in [README step 10](../README.md). A pull request the city opens by hand
is held by its checks alone.

## In the hub

The hub shows a proposal's state and the decision panel on the city's screen. It does not
change GitHub's repository settings on anyone's behalf.
