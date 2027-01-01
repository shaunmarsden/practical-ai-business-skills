#!/usr/bin/env python3
"""Validate explicit case expectations; never infer intended behaviour."""
import argparse
import json
import pathlib
import sys
from common import load, nonblank, protect_inputs, validate_case


def build(spec):
    if not isinstance(spec, dict) or not nonblank(spec.get('task')):
        raise ValueError('task must be a nonempty string')
    rows = spec.get('scenarios')
    if not isinstance(rows, list) or not rows:
        raise ValueError('scenarios must be a nonempty list')
    cases, ids = [], set()
    for i, item in enumerate(rows, 1):
        if not isinstance(item, dict):
            raise ValueError('each scenario must be an object')
        case = {k: item[k] for k in ('id', 'input', 'severity', 'expect', 'severity_reason') if k in item}
        case.setdefault('id', f'C{i:03d}')
        validate_case(case)
        ident = case['id']
        if ident in ids:
            raise ValueError('case ids must be unique strings')
        ids.add(ident)
        if case['severity'] == 'critical' and not nonblank(case.get('severity_reason')):
            raise ValueError(f'{ident}: critical severity needs a nonempty reason')
        cases.append(case)
    return cases


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--spec', required=True)
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    try:
        protect_inputs(args.out, [args.spec])
        rows = build(load(args.spec))
        pathlib.Path(args.out).write_text(json.dumps(rows, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')
        print(f'Wrote {len(rows)} explicitly specified cases to {args.out}')
        return 0
    except (OSError, ValueError) as exc:
        print(f'Input error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
