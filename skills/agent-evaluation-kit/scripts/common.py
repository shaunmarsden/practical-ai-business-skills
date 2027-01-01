"""Shared strict JSON and case validation. Python standard library only."""
import json
import math
import pathlib


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON object key: {key!r}')
        result[key] = value
    return result


def _constant(value):
    raise ValueError(f'invalid JSON constant: {value}')


def _float(value):
    parsed = float(value)
    if not math.isfinite(parsed):
        raise ValueError(f'non-finite JSON number: {value}')
    return parsed


def load(path):
    return json.loads(pathlib.Path(path).read_text(encoding='utf-8'),
                      object_pairs_hook=_object, parse_constant=_constant,
                      parse_float=_float)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate_case(case):
    if not isinstance(case, dict) or not nonblank(case.get('id')):
        raise ValueError('case id must be a nonempty, nonblank string')
    ident = case['id']
    if not nonblank(case.get('input')):
        raise ValueError(f'{ident}: input must be a nonempty string')
    if case.get('severity') not in ('normal', 'critical'):
        raise ValueError(f'{ident}: severity must be normal or critical')
    expect = case.get('expect')
    if not isinstance(expect, dict) or not expect:
        raise ValueError(f'{ident}: expect must be a nonempty mapping')
    if any(not nonblank(k) for k in expect):
        raise ValueError(f'{ident}: expected field names must be nonblank strings')
    if 'id' in expect and expect['id'] != ident:
        raise ValueError(f'{ident}: expected id contradicts case id')


def json_equal(left, right):
    """JSON value equality: numeric values may match, booleans are separate."""
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right) and left == right
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return left == right
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(json_equal(left[k], right[k]) for k in left)
    if isinstance(left, list):
        return len(left) == len(right) and all(json_equal(a, b) for a, b in zip(left, right))
    return left == right


def protect_inputs(destination, sources):
    target = pathlib.Path(destination)
    for source in sources:
        source = pathlib.Path(source)
        if target.resolve() == source.resolve() or (target.exists() and target.samefile(source)):
            raise ValueError('output destination must not overwrite an input file')
