# AI Agent Output Checker

Compare saved JSON answers with a set of expected fields. Run locally with Python 3.9 or newer.

## Quick start

From the package directory:

```sh
python3 scripts/evaluate.py --cases examples/cases.json --outputs examples/baseline.json
python3 scripts/evaluate.py --cases examples/cases.json --outputs examples/faulty.json
```

The first is an intentionally perfect synthetic example. The second deliberately fails one critical check and returns exit status 1. Neither is AI-generated evidence. Create your own cases, collect genuine saved outputs and repeat.

Requires Python 3.9 or later. No API keys, package installation, external requests or automatic actions. Keep private source material outside the bundle.

This is a developer aid, not a safety certification or production evaluation service.

## V2: Create cases and read the findings

```sh
python3 scripts/create_cases.py --spec examples/case-spec.json --out /tmp/agent-cases.json
python3 scripts/evaluate.py --cases /tmp/agent-cases.json --outputs examples/faulty.json --report /tmp/agent-report.json
python3 scripts/report.py --input /tmp/agent-report.json --out /tmp/agent-report.md
```

The middle command exits `1` when expected failures are found. This is intentional; proceed to generate the Markdown report. The sample cases, outputs and example results are synthetic. See `references/COMPARISON.md` before claiming any advantage over prompt-only reviews.

## Validation update (26 October 2026)

This repaired copy uses strict JSON parsing (duplicate object keys, NaN and infinity
are input errors). Case IDs and input text must be nonblank. Expected field names
must be nonblank and an expected `id` cannot contradict its case ID. The authoring
helper preserves critical severity rationale and requires a nonblank reason.

Comparisons follow JSON value types: booleans do not equal numbers, including in
nested objects/arrays; `1` and `1.0` are equal numeric values. Objects ignore key
order, arrays preserve order, and strings require exact matches. Extra unchecked
fields are allowed. The checker does not infer intended behaviour from `input`,
validate a prose rationale, or check semantic equivalence.

Duplicate responses invalidate the affected case regardless of ordering. An
ambiguous critical case counts as a critical failure. Unexpected IDs fail the
whole evaluation even when all expected cases pass. JSON and Markdown reports
include an overall mechanical status; Markdown lists anomalous IDs.

Exit codes: `0` = mechanical pass (human review still required), `1` = evaluation
failure/ID anomalies, `2` = invalid input or file I/O error. A code `2` means there
is no new usable evaluation report. Reports validate internal consistency before
rendering. Existing report destinations can be overwritten; choose a fresh run
path and check the exit code. Input files cannot be used as output destinations.
Output directories must already exist. Reports may contain raw supplied field
values: store and share them with the same care as your inputs.

Run all packaged tests from the package directory:

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

Bare `unittest discover` at the root finds no tests. No installation is required
for command-line use. Unzip, use Python 3.9+, and run the commands above from the
extracted package directory. The optional `SKILL.md` guides an assistant through
the workflow; running these scripts does not require installing a skill.

A correct label can accompany a false or dangerous answer. Review passing outputs,
not only failed ones. This remains a small offline contract checker, with no
measured advantage over an ordinary model review and no deployment certification.
