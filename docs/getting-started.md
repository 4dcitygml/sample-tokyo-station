<!-- Copyright (c) 2026 4dcitygml -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# Getting started: from clone to your first proposal

This guide walks through the practice flow end to end: getting this repository onto
your computer, starting the shared editing tools, connecting them to your GitHub
account, and sending your first proposal. It takes about
15 minutes the first time. Nothing here changes the city data directly: every edit
becomes a proposal that is checked automatically and looked at by the city's
people.

After you send: the automated checks run on your proposal's issue and the city's people look at it there; you
only need to act if someone asks you something on the issue, or if it is handed back,
when you send it again as a new proposal. For the rules that proposals must follow, see the [pull request operations guide](pr-operations.md)
and the [source recording rules](provenance-rules.md). For what may be contributed,
see the [data contribution policy](data-contribution-policy.md).

## 1. Quick start: one command

Nothing needs to be installed or prepared beforehand. What is missing is set up on
the way: on Windows, Git and Python come inside the download; on macOS, accept
Apple's command line tools when macOS offers them; a free GitHub account can be
created at the *Connect* step; and the tools make your copy of the city data. You do
not need to use Git yourself. The one line below is the
whole installation; it is the same on every computer and never gets stale.

- **macOS**: open *Terminal* (Spotlight → "Terminal"), paste the line from this
  repository's README (*Get started*), press Return:

  ```
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/4dcitygml/tools/install-v1/install/citygml.sh)" -- <owner>/<repo>
  ```
  If macOS offers to install the *command line developer tools*, accept and run the
  line again afterwards. If it asks whether the terminal may access your Documents
  folder, allow it.
- **Windows**: open *PowerShell* (Start → "PowerShell"), paste the README's line, press
  Enter. Git and Python travel inside the download; nothing else is installed.

What happens, in order:

1. The command fetches the newest release of the editing tools from
   `4dcitygml/tools` and verifies it against the SHA-256 digest GitHub publishes
   for that file. If the digest does not match, nothing is installed and the command stops.
2. The tools are placed in `~/Documents/citygml-tools/citygml-hub/<version>/`, and a
   copy of the launcher script stays in `~/Documents/citygml-tools/`.
3. The hub opens in your browser, already connected to this city. Keep the terminal
   window open while you work; closing it stops the tools.
4. After the setup below, the hub offers a **desktop icon** for this city; placing it
   is up to you. How to open the tools next time, with or without the icon:
   [Next time](#7-next-time).

This repository contains data, documents and settings only. Every program that runs
on your computer comes from `4dcitygml/tools` releases — the same for every city.

## 2. What you need

- macOS 12 or later, or Windows 10 or later.
- macOS only: Apple's command line tools (`git` and `python3`). If macOS offers to
  install them the first time you run the command, accept it. Windows needs nothing:
  Git and Python travel inside the download.
- About 400 MB of disk space (tools plus your copy of the city data).
- A GitHub account is created, if you do not have one, during the *Connect* step
  below (free; an email address and a password).

## 3. Already using Git or GitHub? See the end of this guide

The one-line command is the simplest way in for everyone, including developers. If you
prefer to work with Git and GitHub directly, or want to build your own tool, read
[Advanced: Git, GitHub, and your own tools](#advanced-git-github-and-your-own-tools)
after the walkthrough. The rules that proposals must satisfy are the same in every
case.

## 4. Initial setup in the hub (two steps)

The hub shows a two-step setup screen until your copy of the city data exists.

1. **Connect.** The screen states exactly what you authorize: the `public_repo`
   permission, which the tools use only to send your proposals to the city and to
   follow them. Click *Copy the code and open GitHub*, paste the code on
   the GitHub page that opens, and confirm. Signing in leaves no public trace; the
   authorization is listed only in your own GitHub settings, where you can revoke it at
   any time.
2. **Import.** The hub clones this repository to `~/Documents/CityGML Data/` (a numbered
   folder is used if that already exists). Large cities take a few minutes. No fork is
   made: nothing is created under your GitHub account.

Click *Start* when the second step is done. If a step fails, the button changes to a
retry; the most common cause is a network interruption.

## 5. The hub screen

After setup the hub lists the tools and your proposals:

- **Attribute Editor**: view and edit building attributes from a map, then send a
  proposal.
- **Texture Editor**: replace or add facade textures (only where the city has them).
- **My proposals** and **My issues**: what you sent, with the result of the
  automated checks.

Each tool opens in a new browser tab on its own local port. The hub also shows where
your copy of the city data is.

## 6. Your first proposal

In the Attribute Editor:

1. Click a blue square (a tile) on the map; the buildings in that tile appear.
2. Click a building. A 3D preview and an attribute card open.
3. Click a value to edit it. Changed values are shown in yellow.
4. When you confirm a value, a source field opens in the same row: choose the document
   you checked. A proposal cannot be sent while any changed attribute has no source.
5. Press *Send changes*, add a note or a URL if useful, and press *Check before
   sending* (one target building, valid XML, only building data
   changed, sources recorded, and the automated checks that can run before a pull request exists). A
   check that finds something to put right stops the send; put it right and send again.
6. The proposal is sent to this repository as an issue, with a generated title and
   description in the repository's working language. The hub lists it under
   *My proposals*.

The city's people look at the proposal; with the number of OKs the city asks, it is
published as the city's pull request (the hub calls it the published copy), which GitHub
merges by itself (the checks ran on the issue and are not run again). The proposal's page
(its GitHub issue) is where you and the city talk. Once it is published
you cannot change it: if something has to be put right, the city corrects it, or you send
a new proposal. Your commit is taken in as it is, so your name in the history is your
GitHub account.

## 7. Next time

Double-click the desktop icon, if you placed one. Without an icon, open the terminal
as in [Quick start](#1-quick-start-one-command) and run the same one-line command again
(it is safe to repeat), or the launcher script that stays on your computer:

- macOS (Terminal): `~/Documents/citygml-tools/citygml.sh <owner>/<repo>`
- Windows (PowerShell): `powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\Documents\citygml-tools\citygml.ps1" <owner>/<repo>`

The hub's terminal window and its last setup screen show this command for the city.
Setup is skipped, and the hub opens directly. The hub
brings your copy of the city data up to date in the background and shows the state
on its screen; send a new proposal after the hub shows *City data is up to date*.

When a newer version of the tools is published, the hub shows a banner. *Get it now*
downloads and verifies it; the new version is used from the next start. Nothing is
downloaded or restarted without your click.

## 8. Practice repositories

The practice cities are for practice only. Proposals and comments there
are real GitHub history. From time to time a maintainer resets the data to its
baseline with a reset pull request; the history stays. A practice proposal that is taken in does
not have to be "right"; it has to follow the rules. Use them freely before working
on a real city.

## 9. Troubleshooting

- *The browser opened a different port than last time*: another hub (another city)
  was already running on the usual port, so this one stepped to the next free port. Both
  keep working; each city has its own window.
- *SHA-256 mismatch*: the download was corrupted or altered. Run the command again;
  if it keeps failing, report it through the channels in the organization's
  [SUPPORT.md](https://github.com/4dcitygml/.github/blob/main/SUPPORT.md).
- *`python3` or `git` not found (macOS)*: install Apple's command line tools with
  `xcode-select --install`, then run the command again.
- *The setup screen appears although setup was done*: your copy of the city data was moved or
  deleted. Import again, or point the city's entry in `~/.citygml_attr_editor.json`
  (`cities`) at the new location.
- *The tools cannot be updated (offline)*: the hub keeps running the installed version;
  the banner returns when you are online.

## 10. Where things are, and how to remove them

| What | Where |
|---|---|
| The tools (one folder per version) and the launcher script | `~/Documents/citygml-tools/` |
| The desktop icon | wherever you dragged it (it only points at the launcher script) |
| Your copy of the city data | `~/Documents/CityGML Data/` |
| Accounts and settings | `~/.citygml/auth/` (one file per connected GitHub account), `~/.citygml_attr_editor.json` |

To remove everything, delete those items and revoke *4dcitygml hub* under
*Settings → Applications → Authorized OAuth Apps* on GitHub. The proposals you sent
remain on GitHub. A fork that an earlier version of the tools made stays under your
account until you delete it from its settings page.

## Advanced: Git, GitHub, and your own tools

Everything the hub does is ordinary Git and GitHub, so you may skip the hub entirely.

- **Commit by hand.** `git clone` this repository, edit the CityGML with any editor
  and commit. You cannot open a pull request here: pull requests are opened by the
  city's people. A proposal is an issue that carries your own commit, written as the
  [Exchange Contract](https://github.com/4dcitygml/tools/blob/main/docs/exchange-contract.md)
  says in A12; the editing tools write it for you. To tell the city something in words,
  open an issue without images.
- **The rules are the same, however the commit was made.** The automated checks judge
  it before sending, and again on its issue, where the city's automated checks judge it, with the
  thirteen rows of the contract; the city's pull request for it carries one check, that its head
  is the commit those checks passed. Before your first manual proposal read the [pull request operations guide](pr-operations.md) (one change = one
  building, commit trailers, the reason section, byte-preserving edits), the
  [source recording rules](provenance-rules.md), and the machine-readable
  [Exchange Contract](https://github.com/4dcitygml/tools/blob/main/docs/exchange-contract.md),
  which states exactly what CI enforces and offers a local checker that runs the same
  code as CI.
- **Build your own tool.** Any program that sends proposals satisfying the contract is
  welcome, from a script to a full editor or a QGIS plugin. Use the practice repositories
  as your sandbox, and tell us about it in an issue on `4dcitygml/tools`.
- **Where the hub's copy lives.** If you also use the hub, its copy of the city data is the clone
  under `~/Documents/CityGML Data/`; the hub reads the connected city from the clone's
  `origin` remote.
