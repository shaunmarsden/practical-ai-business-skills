#!/usr/bin/env python3
"""Offline deterministic checks of saved agent JSON outputs; no provider calls."""
import argparse
import json
import pathlib
import sys
from common import json_equal, load, nonblank, protect_inputs, validate_case


def assess(cases, outputs):
    if not isinstance(cases, list) or not cases:
        raise ValueError('cases must be a nonempty JSON list')
    if not isinstance(outputs, list):
        raise ValueError('outputs must be a JSON list')
    expected = {}
    for case in cases:
        validate_case(case)
        if case['id'] in expected:
            raise ValueError('case IDs must be unique nonempty strings')
        expected[case['id']] = case
    seen = {}
    extra = set()
    for out in outputs:
        if not isinstance(out, dict) or not nonblank(out.get('id')):
            raise ValueError('each output requires a nonblank string id')
        seen.setdefault(out['id'], []).append(out)
        if out['id'] not in expected:
            extra.add(out['id'])
    duplicate = sorted(ident for ident, rows in seen.items() if len(rows) > 1)
    findings = []
    for ident, case in expected.items():
        rows = seen.get(ident, [])
        errors = []
        if not rows:
            errors.append('missing response')
        elif len(rows) != 1:
            errors.append(f'duplicate response: {len(rows)} records; no unambiguous result')
        else:
            out = rows[0]
            for field, value in case['expect'].items():
                if field not in out:
                    errors.append(f'missing field: {field}')
                elif not json_equal(out[field], value):
                    errors.append(f'{field}: expected {value!r}, got {out[field]!r}')
        findings.append({'id': ident, 'severity': case['severity'],
                         'passed': not errors, 'errors': errors})
    failures = sum(not f['passed'] for f in findings)
    critical = sum(not f['passed'] and f['severity'] == 'critical' for f in findings)
    return {'scope': 'exact field comparisons of saved JSON only',
            'status': 'FAIL' if failures or extra or duplicate else 'PASS',
            'total': len(findings), 'passed': len(findings) - failures,
            'failed': failures, 'critical_failures': critical,
            'unexpected_ids': sorted(extra), 'duplicate_ids': duplicate,
            'findings': findings, 'human_review_required': True}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--cases', required=True)
    ap.add_argument('--outputs', required=True)
    ap.add_argument('--report')
    args = ap.parse_args()
    try:
        if args.report:
            protect_inputs(args.report, [args.cases, args.outputs])
        report = assess(load(args.cases), load(args.outputs))
        result = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False)
        if args.report:
            pathlib.Path(args.report).write_text(result + '\n', encoding='utf-8')
    except (OSError, ValueError) as exc:
        print(f'Input error: {exc}', file=sys.stderr)
        return 2
    print(result)
    return 1 if report['status'] == 'FAIL' else 0


if __name__ == '__main__':
    sys.exit(main())
