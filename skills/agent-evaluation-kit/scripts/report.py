#!/usr/bin/env python3
"""Render validated evaluation JSON as Markdown; does not judge prose truth."""
import argparse
import html
import pathlib
import sys
from common import load, nonblank, protect_inputs


def validate_report(report):
    if not isinstance(report, dict):
        raise ValueError('report must be an object')
    for key in ('total', 'passed', 'failed', 'critical_failures'):
        if type(report.get(key)) is not int or report[key] < 0:
            raise ValueError(f'{key} must be a nonnegative integer')
    findings = report.get('findings')
    if not isinstance(findings, list):
        raise ValueError('findings must be a list')
    ids = set()
    for f in findings:
        if not isinstance(f, dict) or not nonblank(f.get('id')) or f['id'] in ids:
            raise ValueError('finding ids must be unique nonblank strings')
        ids.add(f['id'])
        if f.get('severity') not in ('normal', 'critical'):
            raise ValueError('finding severity must be normal or critical')
        if type(f.get('passed')) is not bool:
            raise ValueError('finding passed must be a boolean')
        if not isinstance(f.get('errors'), list) or any(not isinstance(e, str) for e in f['errors']):
            raise ValueError('finding errors must be a list of strings')
        if f['passed'] != (len(f['errors']) == 0):
            raise ValueError('finding passed contradicts its errors')
    passed = sum(f['passed'] for f in findings)
    critical = sum(not f['passed'] and f['severity'] == 'critical' for f in findings)
    if (report['total'], report['passed'], report['failed'], report['critical_failures']) != (len(findings), passed, len(findings) - passed, critical):
        raise ValueError('aggregate counts do not match findings')
    for key in ('unexpected_ids', 'duplicate_ids'):
        value = report.get(key, [])
        if not isinstance(value, list) or any(not nonblank(x) for x in value) or len(value) != len(set(value)):
            raise ValueError(f'{key} must be a list of unique nonblank strings')
    if 'human_review_required' in report and report['human_review_required'] is not True:
        raise ValueError('human_review_required must be true')
    status = 'FAIL' if report['failed'] or report.get('unexpected_ids') or report.get('duplicate_ids') else 'PASS'
    if 'status' in report and report['status'] != status:
        raise ValueError('status contradicts findings or ID anomalies')
    return status


def clean(value):
    text = html.escape(str(value), quote=False).replace('\n', ' ').replace('\r', ' ')
    # Keep user-provided strings literal in Markdown tables and ID lists.
    for char in ('\\', '`', '*', '_', '[', ']', '|'):
        text = text.replace(char, '\\' + char)
    return text


def render(report):
    status = validate_report(report)
    lines = ['# Structured Agent Output Evaluation', '',
             '> Offline exact-field comparison only. Not proof of accuracy, safety or deployment readiness.', '',
             f'Overall mechanical result: **{status}**. Human review is always required.', '',
             f"- Cases: **{report['total']}**", f"- Exact-field passes: **{report['passed']}**",
             f"- Failed cases: **{report['failed']}**", f"- Critical failed cases: **{report['critical_failures']}**"]
    for field, label in [('unexpected_ids', 'Unexpected IDs'), ('duplicate_ids', 'Duplicate IDs')]:
        ids = report.get(field, [])
        lines.append(f'- {label}: **{len(ids)}**' + (': ' + ', '.join(clean(i) for i in ids) if ids else ''))
    lines += ['', '## Individual cases', '', '| Case | Severity | Result | Evidence of mismatch |', '| --- | --- | --- | --- |']
    for f in report['findings']:
        errors = '; '.join(f['errors']) or 'All required fields matched'
        lines.append(f"| {clean(f['id'])} | {clean(f['severity'])} | {'PASS' if f['passed'] else 'FAIL'} | {clean(errors)} |")
    lines += ['', '## What the checker does not verify', '',
              'Whether free-text claims are true, source-grounded, useful or safe; whether the cases represent actual use; whether an overall score is sufficient for deployment.', '',
              '## Human review', '', '- [ ] Inspect each critical case and failed output.',
              '- [ ] Inspect passing outputs for unsupported prose and consequential actions.',
              '- [ ] Validate case expectations and severity independently.',
              '- [ ] Test variation, omissions, malformed outputs and relevant real-world edge cases.',
              '- [ ] Record model / agent version, input provenance, evaluation date and reviewer.', '']
    return '\n'.join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    try:
        protect_inputs(args.out, [args.input])
        pathlib.Path(args.out).write_text(render(load(args.input)), encoding='utf-8')
        print(f'Wrote {args.out}')
        return 0
    except (OSError, ValueError) as exc:
        print(f'Input error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
