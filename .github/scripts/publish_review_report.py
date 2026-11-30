# Copyright (c) 2026 4dcitygml
# SPDX-License-Identifier: Apache-2.0
"""Publish a deterministic explanation from CI evidence, never a human transcription."""
import json
import re
from pathlib import Path

import github_api as gh
import texts
from texts import STATUSES
from operator_explanation import context, encode_report

# Every gate this publisher knows. Each inspection row says itself whether the gates
# behind it reached a result (`ran`, written by the analyzer since tools v1.5.0; the
# trusted scripts and the tools pin move together, so there is no older analyzer to
# serve). A newer analyzer may add gates: this trusted side runs from main and is
# updated first, so it must accept both.
GATES = ('reason', 'commit-scope', 'scope-reproducibility', 'reproduction', 'file-scope', 'schema',
         'minimal-diff', 'texture', 'structure', 'code-list', 'plausibility', 'topology', 'model')
SHOWN = 1800   # characters of a field shown in the comment; the artifact keeps the rest


LINE = 300   # characters of one stranger text on one line; the same as tools scripts/md_report.py LINE


def inert(text, limit=LINE):
    """A stranger's text (a file name, the pull request's text, a lifecycle reason) as running text of the report: one
    line of at most `limit` characters with every ASCII punctuation mark backslash-escaped, so that it makes no
    mention, `#n` reference, link, image, tag, heading, list or table and cannot pass for the bot's own lines.
    A copy of tools scripts/md_report.py `inert` (this side runs without the tools): tests/test_operator_explanation.py
    holds the two equal."""
    line = " ".join(re.sub(r"[\x00-\x1f\x7f]", " ", str(text)).split()).replace("`", "'")
    return re.sub(r"([!-/:-@\[-`{-~])", r"\\\1", line if len(line) <= limit else line[:limit - 3] + "...")


def inert_text(text):
    """A stranger's text of several lines as a quotation, each line made inert (up to the room a field has): no line of
    it stands where a line of the report stands."""
    return "\n".join("> " + inert(line, SHOWN) for line in str(text).splitlines())


def encodable(value):
    """`value` read from JSON with every string made encodable: a lone surrogate (JSON allows the escape
    `\\ud800`) becomes a replacement mark here, where the analysis' answer comes in, and nowhere crashes later."""
    if isinstance(value, str):
        return value.encode('utf-8', 'replace').decode('utf-8')
    if isinstance(value, list):
        return [encodable(v) for v in value]
    if isinstance(value, dict):
        return {encodable(k): encodable(v) for k, v in value.items()}
    return value


def read_json(path):
    """The analysis' JSON (the artifact is data from a branch the proposer controls) with encodable strings."""
    return encodable(json.loads(Path(path).read_text()))


def validated_rows(pr, inspection):
    """The inspection rows of this PR, once complete (the poster judged its currency)."""
    if not isinstance(inspection, dict):
        raise ValueError('Incomplete inspection result')
    if inspection.get('pr') != pr['number']:
        raise ValueError('Inspection is of another PR')
    rows = inspection.get('checks')
    # a row is an object with a name and a label of text: nothing below may meet anything else
    if (not isinstance(rows, list) or not all(isinstance(r, dict) and isinstance(r.get('key'), str) and isinstance(r.get('label'), str) for r in rows)
            or not set(GATES) <= {r.get('key') for r in rows}):
        raise ValueError('Incomplete inspection result')
    if any(r.get('status') not in STATUSES for r in rows):
        raise ValueError('Unknown inspection state')
    return rows


def decide_state(rows, run):
    """pass / fix / system from the gate rows and the run that produced them."""
    # `warn` (advisory) never blocks; `error` is a system failure, not the proposer's data.
    state = 'fix' if any(r['status'] == 'fail' for r in rows) else 'pass'
    if any(r['status'] in ('pending', 'error') for r in rows) or (run['conclusion'] != 'success' and state == 'pass'):
        return 'system'
    # A failed gate that did not run to completion is an incomplete run, not a finding.
    if any(r['status'] == 'fail' and r.get('ran') is not True for r in rows):
        return 'system'
    return state


def describe_change(inspection, artifacts, names, text):
    """The change field and whether the artifact that backs it is present."""
    if inspection.get('bulk') or inspection.get('scopeExtract'):
        return (text['bulk'] + artifacts.get('reproduction.md', artifacts.get('commit-scope.md', '')),
                bool(artifacts.get('reproduction.md') or artifacts.get('commit-scope.md')))
    if inspection.get('hasGml'):
        return artifacts.get('summary.md') or text['missing'], bool(artifacts.get('summary.md'))
    return text['plain'] + names, True


def lifecycle_lines(events):
    for event in events:
        yield inert(f"{event['kind']} / {event['eventId']}: " + ', '.join(event['oldIds']) + ' → ' + ', '.join(event['newIds']), SHOWN)
        yield inert(event['reason'], SHOWN)
        yield inert('confirmedOn: ' + event['confirmedOn'], SHOWN)
        if event.get('occurredOn'):
            yield inert('occurredOn: ' + event['occurredOn'], SHOWN)
        yield from (inert(e['title'] + ': ' + e['url'], SHOWN) for e in event['evidence'])


def build_report(repo, pr, run, inspection, artifacts, files):
    rows = validated_rows(pr, inspection)
    text = texts.language(inspection.get('lang'))
    state = decide_state(rows, run)
    names = '\n'.join('- ' + inert(f['filename']) for f in files)
    change, backed = describe_change(inspection, artifacts, names, text)
    if state == 'pass' and not backed:
        state = 'system'
    lifecycle = inspection.get('lifecycle') or []
    if lifecycle:
        change = '\n'.join(lifecycle_lines(lifecycle)) + '\n\n' + change

    def shorten(value):
        return value if len(value) <= SHOWN else value[:SHOWN] + text['limited']
    fields = {'change': shorten(change), 'evidence': shorten(text['source'] + (inert_text(pr['body']) if pr.get('body') else '—')),
              'checks': '\n'.join(f"- {r['label']}: {text['statuses'][r['status']]}" for r in rows),
              'impact': shorten(text['impact'].format(n=len(files)) + names),
              'recommendation': text[state] + text['human'] + ('\n' + text['lifecycle'] if lifecycle else '')
                                + (text['advisory'] if state == 'pass' and any(r['status'] == 'warn' for r in rows) else '')}
    return encode_report({'version': 2, 'lang': inspection.get('lang', ''), 'repo': repo, 'pr': pr['number'], 'context': context(pr),
                          'runId': run['id'], 'runAttempt': gh.attempt(run),
                          'runUrl': f"https://github.com/{repo}/actions/runs/{run['id']}/attempts/{gh.attempt(run)}",
                          'toolsRef': inspection.get('toolsRef', ''), 'state': state, 'checks': rows, 'lifecycle': lifecycle,
                          'heading': text['heading'], 'labels': text['labels'], 'fields': fields})


def publish(repo, pr, analysis):
    """Build the report of `analysis` for `pr`. Nothing is written here: the report travels in
    the ci-report check run (check_review_report.verify), which the poster calls with it."""
    inspection = read_json('out/inspection.json')
    artifacts = {p.name: p.read_text(errors='replace') for p in Path('out').glob('*.md') if p.is_file() and not p.is_symlink()}
    files = gh.pages(f"/repos/{repo}/pulls/{pr['number']}/files")
    return build_report(repo, pr, analysis, inspection, artifacts, files)
