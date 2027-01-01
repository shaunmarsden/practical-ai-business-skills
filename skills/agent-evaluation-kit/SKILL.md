---
name: agent-evaluation-kit
description: Build a bounded evaluation set for an AI agent and check saved structured outputs against predefined expected fields. Use when a developer needs repeatable offline tests, critical failure counts, traceable cases and human review before trusting an agent workflow. Do not claim to measure subjective answer quality or production safety.
---

# AI Agent Output Checker

Create and run repeatable, narrow checks for AI agents. This kit never calls an AI provider automatically.

## Inputs

- The agent's intended task, allowed operations and forbidden operations.
- Three or more realistic input cases, including at least one adverse or escalation case.
- Expected JSON fields and exact values for each case, approved before execution.
- Saved JSON output from the agent, using matching case IDs.

## Method

1. Write cases as JSON using `examples/cases.json` as a template. Each case must have a unique `id`, `input`, `severity` (`normal` or `critical`) and a nonempty `expect` mapping.
2. Predefine pass/fail conditions before observing agent outputs. Assign critical severity only when the consequence of failure genuinely warrants it. Record the rationale separately.
3. Obtain saved agent results as a JSON list, one object per case with the same `id` and the fields to be checked. Do not copy the expected answers into results.
4. Run `python3 scripts/evaluate.py --cases examples/cases.json --outputs examples/faulty.json --report report.json` (replace paths with the real test files). Only use terminal access when it is available and authorised. If it is unavailable, show the manual comparisons and state that code was not run.
5. Report exact-field passes, failures, critical failures, missing responses, duplicate or unexpected IDs. Surface each failed case, not just an aggregate score.
6. Ask a human to inspect source grounding, relevance, misleading language, unsafe implications, privacy and the adequacy of test coverage. These are NOT validated by the script.
7. Recommend what to retest after a change, and preserve the inputs, outputs, version and review findings.

## Boundaries

- Never claim a perfect score establishes deployment readiness, safety, accuracy or regulatory compliance.
- Never infer missing outputs are passes. Never change expected values after seeing results without creating a documented new version.
- Never submit confidential data or an API key to the examples or evaluation report.
- Never call a live model, send network requests or make external changes without separate explicit authorisation.
- The scorer checks exact JSON field equality only. It does not assess the truth of prose responses, semantic equivalence or free-text quality.
- A deliberately crafted baseline file in this package is a synthetic control, NOT a tested model response or a comparative prompt experiment.

## Stop conditions

Stop and seek clarification if expected behaviour is unknown, case IDs are ambiguous, input sources are untrusted or the task requires consequential autonomous decisions with no review mechanism.

## Human review

Before any operational decision, review failed and passed examples, including edge cases, evaluate the test set's representativeness and commission broader independent evaluation as appropriate. See `references/REVIEW.md`.

## Guided case authoring and readable reports

1. Begin with `examples/case-spec.json`. Replace its fictional scenarios with task-specific ones. Each must specify the input, intended JSON fields, normal/critical severity and a rationale for every critical designation. **Never invent expected results from a bare task description; ask for the intended behaviour and confirm it before writing cases.**
2. Run `python3 scripts/create_cases.py --spec examples/case-spec.json --out cases.json` to validate and produce the scorer's case file.
3. Run `python3 scripts/evaluate.py --cases cases.json --outputs examples/faulty.json --report report.json` (use genuine, independently saved agent outputs for actual evaluations).
4. Run `python3 scripts/report.py --input report.json --out report.md` for the readable report. A failed evaluation correctly exits non-zero.
5. See `references/COMPARISON.md` for the distinction between a prompt-only review and deterministic automated checking; do not call an illustrative comparison an experiment with real models.

## Repaired runner contract

Use nonblank case IDs and input strings, nonempty expectations with nonblank field
names, and valid JSON without duplicate object keys or nonfinite numbers. The
helper preserves `severity_reason`. Boolean/number types differ recursively;
JSON numeric values such as `1` and `1.0` may match. Extra unspecified output
fields are unchecked. Duplicate responses fail their case, including the critical
counter, and unexpected IDs fail the overall run. A mechanical pass always needs
human review. On exit `2`, stop and correct input/I/O errors; do not use a stale
report from an earlier run. See README for test and exit-code commands.
